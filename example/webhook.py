"""Run: uvicorn webhook:app --app-dir example --host 127.0.0.1 --port 8000.

Configure HTTPS in your proxy or ASGI server, then register the webhook URL
with the same WEBHOOK_SECRET using bot.set_webhook(..., secret_token=...).
"""
import os
from purge import Bot, Webhook, filter

bot = Bot(os.environ['BOT_TOKEN'])
app = Webhook(bot, secret_token=os.environ['WEBHOOK_SECRET'])


@bot.new_message(filter.command('start'))
async def start(update):
    await bot.send_message(update.message.chat.id, 'Webhook is working!')
