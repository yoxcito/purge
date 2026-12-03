import asyncio
import unittest
from purge import Bot, Depends, FSMContext, MemoryStorage


class InjectionTests(unittest.TestCase):
    def test_declared_dependencies_and_defaults(self):
        async def run():
            bot = Bot('token', storage=MemoryStorage())
            service = object()
            calls = []
            async def make_service():
                calls.append(1)
                return service
            seen = []
            @bot.on_update()
            async def handler(update, bot, *, service=Depends(make_service), optional='default'):
                seen.append((update.update_id, bot, service, optional))
            await bot.feed_update({'update_id': 1})
            await bot.feed_update({'update_id': 2})
            self.assertEqual(seen, [(1, bot, service, 'default'), (2, bot, service, 'default')])
            self.assertEqual(len(calls), 2)
            with self.assertRaises(TypeError):
                Depends(None)
        asyncio.run(run())

    def test_state_handlers_receive_dependencies(self):
        async def run():
            storage = MemoryStorage()
            bot = Bot('token', storage=storage)
            seen = []
            @bot.state_handler('ready')
            async def handler(update, state, *, value=Depends(lambda: 42)):
                seen.append((await state.get_state(), value))
            await FSMContext(storage, chat_id=1, user_id=2).set_state('ready')
            await bot.feed_update({'update_id': 1, 'message': {'message_id': 1, 'date': 1,
                'chat': {'id': 1, 'type': 'private'}, 'from': {'id': 2, 'is_bot': False, 'first_name': 'A'}}})
            self.assertEqual(seen, [('ready', 42)])
        asyncio.run(run())
