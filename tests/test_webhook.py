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
            self.assertEqual(await call(b'secret', b'x' * 129), 413)
            self.assertEqual(await call(b'secret', event, 'GET'), 405)
            self.assertEqual(seen, ['ok'])
        asyncio.run(run())

    def test_requires_valid_secret(self):
        for token in ('', 'bad token', 'é', 'a' * 257):
            with self.subTest(token=token), self.assertRaises(ValueError):
                Webhook(Bot('token'), secret_token=token)
