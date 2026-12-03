"""Async Telegram Bot API client."""
import asyncio
import inspect
from weakref import WeakValueDictionary
from functools import wraps
from typing import Any, Awaitable, Callable, Dict, List, Optional, Union

from ._native import (
    ApiError, DecodeError, NetworkError, ParseMode, Request, TelegramError,
    Filter, filter, PyUser, PyChat, PyMessage, PyUpdate, TelegramObject,
)
from ._native import Bot as _Bot
from ._methods import Methods
from . import types
from .files import InputFile
from .fsm import FSMContext, MemoryStorage, Storage
from .webhook import Webhook
from .jobs import Job, JobScheduler
from .dependencies import Depends, _Dependency


class Bot(Methods):
    def __init__(self, token: str, *, api_url: str = 'https://api.telegram.org',
                 request_timeout: float = 30.0, storage: Optional[Storage] = None) -> None:
        self.storage = storage
        self._state_locks: WeakValueDictionary = WeakValueDictionary()
        self._bot = _Bot(token, api_url=api_url, request_timeout=request_timeout)

    def request(self, request: Request) -> Awaitable[Any]:
        return self._bot.request(request)

    async def send_message(self, chat_id: Union[int, str], text: str, *,
                     parse_mode: Optional[Union[str, ParseMode]] = None,
                     disable_notification: Optional[bool] = None,
                     protect_content: Optional[bool] = None,
                     reply_markup: Optional[Dict[str, Any]] = None) -> types.Message:
        message = await self._bot.send_message(chat_id, text, parse_mode=parse_mode,
                                               disable_notification=disable_notification,
                                               protect_content=protect_content, reply_markup=reply_markup)
        return message.to_dict()

    async def get_me(self) -> types.BotFullInfo:
        user = await self._bot.get_me()
        return user.to_dict()

    async def get_updates(self, *, offset: Optional[int] = None, limit: Optional[int] = None,
                    timeout: int = 30, allowed_updates: Optional[List[str]] = None) -> List[types.Update]:
        updates = await self._bot.get_updates(offset=offset, limit=limit, timeout=timeout, allowed_updates=allowed_updates)
        return [update.to_dict() for update in updates]

    async def feed_update(self, update: Dict[str, Any]) -> None:
        key = _state_key(update) if self.storage is not None else None
        if key is None:
            await self._bot.feed_update(update)
            return
        lock = self._state_locks.get(key)
        if lock is None:
            lock = asyncio.Lock()
            self._state_locks[key] = lock
        async with lock:
            await self._bot.feed_update(update)

    async def _invoke(self, callback: Callable[..., Any], *args: Any) -> None:
        params = list(inspect.signature(callback).parameters.values())[len(args):]
        values: Dict[str, Any] = {}
        for param in params:
            if param.kind not in (inspect.Parameter.POSITIONAL_OR_KEYWORD, inspect.Parameter.KEYWORD_ONLY):
                continue
            if isinstance(param.default, _Dependency):
                value = param.default.factory()
                values[param.name] = await value if inspect.isawaitable(value) else value
            elif param.name == 'bot':
                values[param.name] = self
        result = callback(*args, **values)
        if inspect.isawaitable(result):
            await result

    def _register(self, decorator: Callable[..., Any]) -> Callable[..., Any]:
        def register(callback: Callable[..., Any]) -> Callable[..., Any]:
            @wraps(callback)
            async def dispatch(update: PyUpdate) -> None:
                await self._invoke(callback, update)

            decorator(dispatch)
            return callback
        return register

    def new_message(self, event_filter: Optional[Filter] = None) -> Callable[..., Any]:
        return self._register(self._bot.new_message(event_filter))

    def on_update(self, event_filter: Optional[Filter] = None) -> Callable[..., Any]:
        return self._register(self._bot.on_update(event_filter))

    def state_handler(self, state: Optional[str], *, event_filter: Optional[Filter] = None) -> Callable[..., Any]:
        if self.storage is None:
            raise ValueError('state_handler requires a storage backend')
        storage = self.storage

        def register(callback: Callable[..., Any]) -> Callable[..., Any]:
            @wraps(callback)
            async def dispatch(update: PyUpdate) -> None:
                message = update.message or update.edited_message
                query = update.callback_query
                if message is not None and message.from_user is not None:
                    chat_id, user_id = message.chat.id, message.from_user.id
                elif query and isinstance(query.get('message'), dict):
                    chat_id = query['message'].get('chat', {}).get('id')
                    user_id = query.get('from', {}).get('id')
                else:
                    return
                if not isinstance(chat_id, int) or not isinstance(user_id, int):
                    return
                context = FSMContext(storage, chat_id=chat_id, user_id=user_id)
                if await context.get_state() == state:
                    await self._invoke(callback, update, context)

            self._bot.on_update(event_filter)(dispatch)
            return callback
        return register

    def run_polling(self, *, timeout: int = 30, allowed_updates: Optional[List[str]] = None) -> Awaitable[None]:
        return self._bot.run_polling(timeout=timeout, allowed_updates=allowed_updates)

    def stop(self) -> None:
        self._bot.stop()


def _state_key(update: Dict[str, Any]) -> Optional[tuple]:
    message = update.get('message') or update.get('edited_message')
    query = update.get('callback_query')
    if isinstance(message, dict):
        chat, user = message.get('chat'), message.get('from')
    elif isinstance(query, dict):
        message = query.get('message')
        chat = message.get('chat') if isinstance(message, dict) else None
        user = query.get('from')
    else:
        return None
    if not isinstance(chat, dict) or not isinstance(user, dict):
        return None
    chat_id, user_id = chat.get('id'), user.get('id')
    if not isinstance(chat_id, int) or not isinstance(user_id, int):
        return None
    return chat_id, user_id
