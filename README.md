# purge

Purge all other Telegram wrappers.

Async Telegram Bot API bindings implemented in Rust and exposed to Python with PyO3.

```python
import asyncio
from purge import Bot, filter

bot = Bot("123456:token")


@bot.new_message(filter.command("start") & filter.prefix(["!", "."]))
async def start(update):
    await bot.send_message(update.message.chat.id, "ready")


asyncio.run(bot.run_polling())
```

## Layout

Handwritten runtime lives as flat modules under `src/`:

- `client.rs` — async HTTP client + `Bot` PyO3 class
- `filters.rs` — decorator-style handler filters
- `objects.rs` — high-level Python wrapper types
- `requests.rs` / `responses.rs` / `errors.rs` / `serialization.rs`

Generated Telegram Bot API definitions (one file per item):

- `src/methods/<method>.rs` — e.g. `send_message.rs`
- `src/types/<type>.rs` — e.g. `update.rs`
- `src/enums/<enum>.rs`