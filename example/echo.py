import asyncio, os
from purge import Bot, filter

bot = Bot(os.environ["BOT_TOKEN"], request_timeout=90)


@bot.new_message(filter.new_message())
async def echo(update):
    msg = update.message

    if msg and msg.text:
        await bot.send_message(msg.chat.id, msg.text)


async def main():
    me = await bot.get_me()
    print(f"Started @{me.get('username', 'unknown')} (echo bot)")
    await bot.run_polling()


if __name__ == "__main__":
    asyncio.run(main())