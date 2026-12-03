import asyncio
import json
import unittest
from purge import Bot, Webhook, filter


class WebhookTests(unittest.TestCase):
    def test_authenticated_dispatch_and_rejections(self):
        async def run():
            bot = Bot('token')
            seen = []
            @bot.on_update(filter.callback_query())
            async def handler(update):
                seen.append(update.callback_query['id'])
            app = Webhook(bot, secret_token='secret', max_body_size=128)
            async def call(token, body, method='POST'):
                messages = [{'type': 'http.request', 'body': body}]
                sent = []
                async def receive():
                    return messages.pop(0)
                async def send(message):
                    sent.append(message)
                await app({'type': 'http', 'method': method,
                           'headers': [(b'x-telegram-bot-api-secret-token', token)]}, receive, send)
                return sent[0]['status']
            event = json.dumps({'update_id': 1, 'callback_query': {'id': 'ok'}}).encode()
            self.assertEqual(await call(b'secret', event), 200)
            self.assertEqual(seen, ['ok'])
            self.assertEqual(await call(b'wrong', event), 403)
            self.assertEqual(await call(b'secret', b'{'), 400)
            self.assertEqual(await call(b'secret', b'{}'), 400)
            self.assertEqual(await call(b'secret', b'{"update_id":1,"message":{}}'), 400)
            self.assertEqual(await call(b'secret', b'x' * 129), 413)
            self.assertEqual(await call(b'secret', event, 'GET'), 405)
            self.assertEqual(seen, ['ok'])
        asyncio.run(run())

    def test_handler_failure_propagates_for_retry(self):
        async def run():
            async def handler(update):
                raise RuntimeError('processing failed')
            app = Webhook(Bot('token'), secret_token='secret', handler=handler)
            async def receive():
                return {'type': 'http.request', 'body': b'{"update_id":1}'}
            async def send(message):
                self.fail('failed updates must not be acknowledged')
            with self.assertRaisesRegex(RuntimeError, 'processing failed'):
                await app({'type': 'http', 'method': 'POST', 'headers': [
                    (b'x-telegram-bot-api-secret-token', b'secret')]}, receive, send)
        asyncio.run(run())

    def test_requires_valid_secret(self):
        for token in ('', 'bad token', 'é', 'a' * 257):
            with self.subTest(token=token), self.assertRaises(ValueError):
                Webhook(Bot('token'), secret_token=token)


class WebhookStateConcurrencyTests(unittest.TestCase):
    def test_same_user_serialized_other_users_can_run(self):
        from purge import FSMContext, MemoryStorage

        async def run():
            storage = MemoryStorage()
            bot = Bot('token', storage=storage)
            app = Webhook(bot, secret_token='secret')
            entered = asyncio.Event()
            release = asyncio.Event()
            other_done = asyncio.Event()
            seen = []

            @bot.state_handler('waiting', event_filter=filter.new_message())
            async def handle(update, state):
                user = update.message.from_user.id
                seen.append(user)
                if user == 1:
                    entered.set()
                    await release.wait()
                else:
                    other_done.set()
                await state.set_state('done')

            async def send(user, update_id):
                body = json.dumps({'update_id': update_id, 'message': {
                    'message_id': update_id, 'date': 1, 'chat': {'id': 5, 'type': 'private'},
                    'from': {'id': user, 'is_bot': False, 'first_name': 'A'}}}).encode()
                async def receive():
                    return {'type': 'http.request', 'body': body}
                async def respond(message):
                    pass
                await app({'type': 'http', 'method': 'POST', 'headers': [
                    (b'x-telegram-bot-api-secret-token', b'secret')]}, receive, respond)

            await FSMContext(storage, chat_id=5, user_id=1).set_state('waiting')
            await FSMContext(storage, chat_id=5, user_id=2).set_state('waiting')
            first = asyncio.create_task(send(1, 1))
            await asyncio.wait_for(entered.wait(), 2)
            second = asyncio.create_task(send(1, 2))
            other = asyncio.create_task(send(2, 3))
            await asyncio.wait_for(other_done.wait(), 2)
            self.assertEqual(seen, [1, 2])
            release.set()
            await asyncio.gather(first, second, other)
            self.assertEqual(seen, [1, 2])
        asyncio.run(run())


class WebhookLifecycleTests(unittest.TestCase):
    def test_custom_handler_and_shutdown_waits_for_requests(self):
        async def run():
            entered, release = asyncio.Event(), asyncio.Event()
            seen = []
            async def handler(update):
                entered.set()
                await release.wait()
                seen.append(update['update_id'])
            app = Webhook(Bot('token'), secret_token='secret', handler=handler)
            responses = []
            async def receive_http():
                return {'type': 'http.request', 'body': b'{"update_id": 9}'}
            async def send_http(message):
                responses.append(message)
            scope = {'type': 'http', 'method': 'POST', 'headers': [
                (b'x-telegram-bot-api-secret-token', b'secret')]}
            request = asyncio.create_task(app(scope, receive_http, send_http))
            await asyncio.wait_for(entered.wait(), 1)
            lifecycle = asyncio.Queue()
            await lifecycle.put({'type': 'lifespan.shutdown'})
            events = []
            async def send_lifecycle(message):
                events.append(message)
            shutdown = asyncio.create_task(app({'type': 'lifespan'}, lifecycle.get, send_lifecycle))
            await asyncio.sleep(0)
            self.assertFalse(shutdown.done())
            await app(scope, receive_http, send_http)
            self.assertEqual(responses[0]['status'], 503)
            release.set()
            await asyncio.wait_for(asyncio.gather(request, shutdown), 1)
            self.assertEqual(seen, [9])
            self.assertEqual(events[-1]['type'], 'lifespan.shutdown.complete')
        asyncio.run(run())
