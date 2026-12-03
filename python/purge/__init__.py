"""Async Telegram Bot API client."""
import inspect
from functools import wraps
from typing import Any, Awaitable, Callable, Dict, List, Optional, Union

from ._native import (
    ApiError, DecodeError, NetworkError, ParseMode, Request, TelegramError,
    Filter, filter, PyUser, PyChat, PyMessage, PyUpdate, TelegramObject,
)
from ._native import Bot as _Bot
from ._methods import Methods
from .files import InputFile
from .fsm import FSMContext, MemoryStorage, Storage
from .webhook import Webhook


class Bot(Methods):
    def __init__(self, token: str, *, api_url: str = 'https://api.telegram.org',
                 request_timeout: float = 30.0, storage: Optional[Storage] = None) -> None:
        self.storage = storage
        self._bot = _Bot(token, api_url=api_url, request_timeout=request_timeout)

    def request(self, request: Request) -> Awaitable[Any]:
        return self._bot.request(request)

    def send_message(self, chat_id: Union[int, str], text: str, *,
                     parse_mode: Optional[Union[str, ParseMode]] = None,
                     disable_notification: Optional[bool] = None,
                     protect_content: Optional[bool] = None,
                     reply_markup: Optional[Dict[str, Any]] = None) -> Awaitable[PyMessage]:
        return self._bot.send_message(chat_id, text, parse_mode=parse_mode,
                                      disable_notification=disable_notification,
                                      protect_content=protect_content, reply_markup=reply_markup)

    def get_me(self) -> Awaitable[PyUser]:
        return self._bot.get_me()

    def get_updates(self, *, offset: Optional[int] = None, limit: Optional[int] = None,
                    timeout: int = 30, allowed_updates: Optional[List[str]] = None) -> Awaitable[List[PyUpdate]]:
        return self._bot.get_updates(offset=offset, limit=limit, timeout=timeout, allowed_updates=allowed_updates)

    def feed_update(self, update: Dict[str, Any]) -> Awaitable[None]:
        return self._bot.feed_update(update)

    def new_message(self, event_filter: Optional[Filter] = None) -> Callable[..., Any]:
        return self._bot.new_message(event_filter)

    def on_update(self, event_filter: Optional[Filter] = None) -> Callable[..., Any]:
        return self._bot.on_update(event_filter)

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
                    result = callback(update, context)
                    if inspect.isawaitable(result):
                        await result

            self.on_update(event_filter)(dispatch)
            return callback
        return register

    def run_polling(self, *, timeout: int = 30, allowed_updates: Optional[List[str]] = None) -> Awaitable[None]:
        return self._bot.run_polling(timeout=timeout, allowed_updates=allowed_updates)

    def stop(self) -> None:
        self._bot.stop()
