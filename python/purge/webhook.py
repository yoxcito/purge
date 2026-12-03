"""ASGI webhook receiver; run behind HTTPS with a trusted ASGI server."""
from __future__ import annotations

import hmac
import json
import re
from typing import Any, Awaitable, Callable, Dict, Protocol


class UpdateReceiver(Protocol):
    def feed_update(self, update: Dict[str, Any]) -> Awaitable[None]: ...


class Webhook:
    def __init__(self, bot: UpdateReceiver, *, secret_token: str, max_body_size: int = 1024 * 1024) -> None:
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,256}', secret_token):
            raise ValueError('secret_token must contain 1-256 ASCII letters, digits, underscores or hyphens')
        if max_body_size < 1:
            raise ValueError('max_body_size must be positive')
        self.bot = bot
        self._secret = secret_token.encode('ascii')
        self.max_body_size = max_body_size

    async def __call__(self, scope: Dict[str, Any], receive: Callable[..., Awaitable[Any]],
                       send: Callable[..., Awaitable[Any]]) -> None:
        if scope['type'] != 'http':
            raise ValueError('Webhook handles HTTP requests only')
        status = 200
        tokens = [value for key, value in scope.get('headers', [])
                  if key.lower() == b'x-telegram-bot-api-secret-token']
        if scope.get('method') != 'POST':
            status = 405
        elif len(tokens) != 1 or not hmac.compare_digest(tokens[0], self._secret):
            status = 403
        else:
            body = bytearray()
            while True:
                message = await receive()
                if message['type'] == 'http.disconnect':
                    return
                body.extend(message.get('body', b''))
                if len(body) > self.max_body_size:
                    status = 413
                    break
                if not message.get('more_body', False):
                    try:
                        update = json.loads(body)
                        if not isinstance(update, dict):
                            raise ValueError('update must be an object')
                    except (ValueError, UnicodeDecodeError):
                        status = 400
                    else:
                        await self.bot.feed_update(update)
                    break
        await send({'type': 'http.response.start', 'status': status, 'headers': []})
        await send({'type': 'http.response.body', 'body': b''})
