import asyncio
import unittest
from purge import FSMContext, MemoryStorage


class FSMTests(unittest.TestCase):
    def test_isolated_contexts_and_atomic_updates(self):
        async def run():
            storage = MemoryStorage()
            first = FSMContext(storage, chat_id=1, user_id=2)
            second = FSMContext(storage, chat_id=1, user_id=3)
            marker = object()
            await first.set_data({'marker': marker})
            self.assertIs((await first.get_data())['marker'], marker)
            await first.set_data({})
            await first.set_state('name')
            await asyncio.gather(*(first.update_data(**{str(i): i}) for i in range(20)))
            self.assertEqual(len(await first.get_data()), 20)
            self.assertIsNone(await second.get_state())
            self.assertEqual(await second.get_data(), {})
            data = await first.get_data()
            data.clear()
            self.assertEqual(len(await first.get_data()), 20)
            await first.clear()
            self.assertIsNone(await first.get_state())
            self.assertEqual(await first.get_data(), {})
        asyncio.run(run())
