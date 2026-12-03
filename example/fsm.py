"""Ask for a name using process-local conversation state."""
import asyncio
import os
from purge import Bot, MemoryStorage, filter

bot = Bot(os.environ['BOT_TOKEN'], storage=MemoryStorage())


@bot.state_handler(None, event_filter=filter.command('start'))
async def start(update, state):
    await state.set_state('waiting_for_name')
    await bot.send_message(update.message.chat.id, 'What is your name?')


@bot.state_handler('waiting_for_name', event_filter=filter.new_message() & ~filter.command('start'))
async def receive_name(update, state):
    if not update.message.text:
        await bot.send_message(update.message.chat.id, 'Please send a text name.')
        return
    name = update.message.text
    await state.clear()
    await bot.send_message(update.message.chat.id, f'Nice to meet you, {name}!')


if __name__ == '__main__':
    asyncio.run(bot.run_polling())
