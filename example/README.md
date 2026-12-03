# Examples

Install purge and set `BOT_TOKEN` to a Telegram bot token. Run an example with `python example/<name>.py`:

- `echo.py`: polling and text messages.
- `fsm.py`: a small conversation with in-memory state.
- `dependencies.py`: handler dependencies and bot injection.
- `callbacks.py`: inline keyboard and callback query.
- `inline_query.py`: inline results (enable inline mode in BotFather).
- `jobs.py`: repeating jobs and shutdown.
- `webhook.py`: ASGI webhook app; install an ASGI server such as uvicorn, set `WEBHOOK_SECRET`, and configure HTTPS and Telegram's webhook URL.

Use separate bot tokens or stop one example before starting another. Polling and webhooks cannot be used simultaneously for the same bot.
