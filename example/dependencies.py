"""Declare a per-update dependency directly on a handler."""
import asyncio
import os
from purge import Bot, Depends, filter

bot = Bot(os.environ['BOT_TOKEN'])


class Greeter:
    def greet(self, name):
        return f'Hello, {name}!'


def make_greeter():
    return Greeter()


@bot.new_message(filter.command('start'))
async def start(update, bot, *, greeter=Depends(make_greeter)):
    user = update.message.from_user
    await bot.send_message(update.message.chat.id, greeter.greet(user.first_name if user else 'there'))


if __name__ == '__main__':
    asyncio.run(bot.run_polling())
