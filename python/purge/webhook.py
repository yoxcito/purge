"""ASGI webhook receiver; run behind HTTPS with a trusted ASGI server."""
from __future__ import annotations

import asyncio
import hmac
import json
import re
from typing import Any, Awaitable, Callable, Dict, Optional, Protocol, Set


class UpdateReceiver(Protocol):
    def feed_update(self, update: Dict[str, Any]) -> Awaitable[None]: ...


class Webhook:
    def __init__(self, bot: UpdateReceiver, *, secret_token: str, max_body_size: int = 1024 * 1024,
                 handler: Optional[Callable[[Dict[str, Any]], Awaitable[None]]] = None) -> None:
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,256}', secret_token):
            raise ValueError('secret_token must contain 1-256 ASCII letters, digits, underscores or hyphens')
        if max_body_size < 1:
            raise ValueError('max_body_size must be positive')
        self.bot = bot
        self._secret = secret_token.encode('ascii')
        self.max_body_size = max_body_size
        self.handler = handler
        self._closing = False
        self._active: Set[asyncio.Future] = set()

    async def __call__(self, scope: Dict[str, Any], receive: Callable[..., Awaitable[Any]],
                       send: Callable[..., Awaitable[Any]]) -> None:
        if scope['type'] == 'lifespan':
            await self._lifespan(receive, send)
            return
        if scope['type'] != 'http':
            raise ValueError('Webhook handles HTTP requests only')
        if self._closing:
            await self._respond(send, 503)
            return
        done = asyncio.get_running_loop().create_future()
        self._active.add(done)
        try:
            await self._handle(scope, receive, send)
        finally:
            self._active.discard(done)
            if not done.done():
                done.set_result(None)

    async def _lifespan(self, receive: Callable[..., Awaitable[Any]], send: Callable[..., Awaitable[Any]]) -> None:
        while True:
            message = await receive()
            if message['type'] == 'lifespan.startup':
                self._closing = False
                await send({'type': 'lifespan.startup.complete'})
            elif message['type'] == 'lifespan.shutdown':
                self._closing = True
                if self._active:
                    await asyncio.gather(*tuple(self._active))
                await send({'type': 'lifespan.shutdown.complete'})
                return

    @staticmethod
    async def _respond(send: Callable[..., Awaitable[Any]], status: int) -> None:
        await send({'type': 'http.response.start', 'status': status, 'headers': []})
        await send({'type': 'http.response.body', 'body': b''})

    async def _handle(self, scope: Dict[str, Any], receive: Callable[..., Awaitable[Any]],
                      send: Callable[..., Awaitable[Any]]) -> None:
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
                        if (not isinstance(update, dict) or isinstance(update.get('update_id'), bool)
                                or not isinstance(update.get('update_id'), int)):
                            raise ValueError('update must have an integer update_id')
                    except (ValueError, UnicodeDecodeError):
                        status = 400
                    else:
                        if self.handler is not None:
                            await self.handler(update)
                        else:
                            try:
                                await self.bot.feed_update(update)
                            except ValueError:
                                status = 400
                    break
        await self._respond(send, status)
