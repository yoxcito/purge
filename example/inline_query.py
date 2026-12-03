"""Enable inline mode through BotFather, then type @your_bot something."""
import asyncio
import os
from purge import Bot

bot = Bot(os.environ['BOT_TOKEN'])


@bot.on_update()
async def inline_query(update):
    query = getattr(update, 'inline_query', None)
    if not query:
        return
    text = query.get('query') or 'Hello from purge!'
    results = [{'type': 'article', 'id': 'echo', 'title': 'Send this text',
                'input_message_content': {'message_text': text}}]
    await bot.answer_inline_query(query['id'], results, cache_time=0)


if __name__ == '__main__':
    asyncio.run(bot.run_polling(allowed_updates=['inline_query']))
