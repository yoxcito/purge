import asyncio
import unittest
from purge import Bot


class MethodsTests(unittest.TestCase):
    def test_generated_method_sends_schema_names_and_omits_none(self):
        bot = Bot('token')
        async def request(value):
            return value.method, value.to_dict()
        bot.request = request
        async def run():
            result = await bot.delete_message(chat_id='@channel', message_id=42)
            self.assertEqual(result, ('deleteMessage', {'chat_id': '@channel', 'message_id': 42}))
            result = await bot.create_invoice_link('Title', 'Description', 'order-1', 'USD', [])
            self.assertEqual(result[1]['payload'], 'order-1')
        asyncio.run(run())
