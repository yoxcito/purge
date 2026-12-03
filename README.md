# purge

Purge all other Telegram wrappers.

An asynchronous Telegram Bot API client for Python, powered by Rust. Python 3.8 or newer is required.

```python
import asyncio
import os
from purge import Bot, filter

bot = Bot(os.environ['BOT_TOKEN'])

@bot.new_message(filter.command('start'))
async def start(update):
    await bot.send_message(update.message.chat.id, 'Ready!')

async def main():
    await bot.run_polling()

asyncio.run(main())
```

The `filter` factory supports `command`, `prefix`, `text_contains`, `new_message`, `edited_message`, `callback_query`, and `any`; combine filters with `&`, `|`, and `~`. Use `@bot.on_update(filter.callback_query())` to handle callbacks, or `@bot.on_update()` for all updates. Handlers may be synchronous or asynchronous. `bot.stop()` requests that polling stop after the current request finishes.

Generated Bot API methods are available on `Bot` using snake_case names. They return JSON values, with Telegram objects represented as dictionaries. Their signatures and the `TypedDict` models in `purge.types` are generated from the schema. All Bot API methods, including `send_message`, `get_me`, and `get_updates`, return dictionaries for Telegram objects. Updates passed to handlers retain attribute-based wrappers.

```python
await bot.delete_message(chat_id=123, message_id=456)
```

For a method not yet present in the schema, `await bot.request(Request('methodName', {'field': 'value'}))` sends a JSON request. Pass `InputFile(data, filename)` to upload bytes using multipart forms; file IDs and URLs are also supported.

```python
from pathlib import Path
from purge import InputFile

photo = InputFile(Path('photo.jpg').read_bytes(), 'photo.jpg')
await bot.send_photo(photo=photo, chat_id=123)
```

Uploads are buffered in memory. `InputFile` can also be used inside media dictionaries.

## Webhooks

Outgoing HTTPS requests use Rustls. To receive webhooks, run the ASGI application below with an ASGI server behind HTTPS (or configure TLS on the server). Purge does not terminate TLS itself. Configure the same secret with Telegram using `await bot.set_webhook(url=..., secret_token=...)`.

```python
import os
from purge import Bot, Webhook

bot = Bot(os.environ['BOT_TOKEN'])
app = Webhook(bot, secret_token=os.environ['WEBHOOK_SECRET'])
```

Use either polling or webhooks for a bot. The webhook validates the secret header, limits request size, and dispatches updates through the same handlers as polling. Handler failures propagate to the ASGI server so Telegram can retry. Pass an async `handler` to `Webhook` to handle validated updates yourself. ASGI lifespan shutdown waits for active requests; configure TLS, listening address, worker count, and shutdown timeout in your ASGI server.

## Dependencies and jobs

Declare dependencies directly in a handler with `Depends(factory)`. The zero-argument factory runs for each invocation and may be synchronous or asynchronous. The `bot` parameter is injected automatically.

```python
from purge import Depends

@bot.on_update()
async def handler(update, bot, *, service=Depends(make_service)):
    await service.process(update)
```

```python
from purge import JobScheduler

scheduler = JobScheduler()
job = scheduler.schedule(send_reminder, delay=10, interval=60)
job.cancel()
await scheduler.shutdown()
```

Jobs run in the current event loop and are kept in memory. Call `shutdown()` during application shutdown; it waits for active callbacks. Persistent jobs must be managed externally.

## State

`FSMContext` scopes state to a chat and user. `MemoryStorage` stores it in the current process; implement the `Storage` protocol to use external persistence.

```python
from purge import FSMContext, MemoryStorage

storage = MemoryStorage()
state = FSMContext(storage, chat_id=123, user_id=456)
await state.set_state('waiting_for_name')
await state.update_data(attempts=1)
await state.clear()
```

To inject state into a handler, construct `Bot(token, storage=storage)` and register a handler with `@bot.state_handler("waiting_for_name", event_filter=filter.new_message())`. The callback receives `(update, state)`. Pass `None` as the state to handle users with no current state. State handlers require updates with a chat and user; webhook updates for the same chat and user are serialized within a single `Bot` instance. Different users can run concurrently. Multiple processes or Bot instances need external coordination.

## Development

Use `maturin develop` in a virtual environment to build the extension. `cargo test --lib` runs Rust tests; `python -m unittest discover -s tests` runs Python tests against the installed package.

Regenerate Rust definitions, Python methods, and models with `python scripts/generate_bot_api.py path/to/api.min.json`. Pass `--check` to check for drift. The schema is an external input and is not included in this repository.
