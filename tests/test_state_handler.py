import asyncio
import unittest
from purge import Bot, FSMContext, MemoryStorage, filter


class StateHandlerTests(unittest.TestCase):
    def test_state_and_user_isolation(self):
        async def run():
            storage = MemoryStorage()
            bot = Bot('token', storage=storage)
            seen = []
            @bot.state_handler('waiting', event_filter=filter.new_message())
            async def handle(update, state):
                seen.append(update.message.text)
                await state.clear()
            def update(user):
                return {'update_id': user, 'message': {'message_id': 1, 'date': 1,
                    'chat': {'id': 10, 'type': 'private'}, 'text': 'hello',
                    'from': {'id': user, 'is_bot': False, 'first_name': 'A'}}}
            await FSMContext(storage, chat_id=10, user_id=2).set_state('waiting')
            await bot.feed_update(update(3))
            await bot.feed_update(update(2))
            await bot.feed_update(update(2))
            self.assertEqual(seen, ['hello'])
        asyncio.run(run())

    def test_storage_is_required(self):
        with self.assertRaises(ValueError):
            Bot('token').state_handler('waiting')
