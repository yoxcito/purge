import asyncio
import unittest
from purge import Bot


class InjectionTests(unittest.TestCase):
    def test_named_dependencies_and_defaults(self):
        async def run():
            bot = Bot('token')
            service = object()
            bot.provide('service', service)
            seen = []
            @bot.on_update()
            async def handler(update, bot, *, service, optional='default'):
                seen.append((update.update_id, bot, service, optional))
            await bot.feed_update({'update_id': 1})
            self.assertEqual(seen, [(1, bot, service, 'default')])
            with self.assertRaises(ValueError):
                bot.provide('bot', service)
        asyncio.run(run())
