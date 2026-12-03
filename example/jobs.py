"""Schedule a repeating asynchronous job while polling."""
import asyncio
import os
from purge import Bot, JobScheduler

bot = Bot(os.environ['BOT_TOKEN'])


async def main():
    scheduler = JobScheduler()

    async def report():
        print('Bot is running')

    scheduler.schedule(report, delay=0, interval=60)
    try:
        await bot.run_polling()
    finally:
        await scheduler.shutdown()


if __name__ == '__main__':
    asyncio.run(main())
