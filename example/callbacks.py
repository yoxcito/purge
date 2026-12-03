"""Send an inline button and acknowledge its callback."""
import asyncio
import os
from purge import Bot, filter

bot = Bot(os.environ['BOT_TOKEN'])


@bot.new_message(filter.command('start'))
async def start(update):
    keyboard = {'inline_keyboard': [[{'text': 'Press me', 'callback_data': 'hello'}]]}
    await bot.send_message(update.message.chat.id, 'Choose:', reply_markup=keyboard)


@bot.on_update(filter.callback_query())
async def callback(update):
    query = update.callback_query
    if query.get('data') == 'hello':
        await bot.answer_callback_query(query['id'], text='Button received!')


if __name__ == '__main__':
    asyncio.run(bot.run_polling())
