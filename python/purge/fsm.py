"""Finite state storage interfaces and an in-memory implementation."""
from __future__ import annotations

from typing import Any, Dict, Optional, Protocol, Tuple
from ._native import MemoryStorage

Key = Tuple[int, int]


class Storage(Protocol):
    async def get_state(self, key: Key) -> Optional[str]: ...
    async def set_state(self, key: Key, state: Optional[str]) -> None: ...
    async def get_data(self, key: Key) -> Dict[str, Any]: ...
    async def set_data(self, key: Key, data: Dict[str, Any]) -> None: ...
    async def update_data(self, key: Key, data: Dict[str, Any]) -> Dict[str, Any]: ...
    async def clear(self, key: Key) -> None: ...


class FSMContext:
    def __init__(self, storage: Storage, *, chat_id: int, user_id: int) -> None:
        self.storage = storage
        self.key = (chat_id, user_id)

    async def get_state(self) -> Optional[str]:
        return await self.storage.get_state(self.key)

    async def set_state(self, state: Optional[str]) -> None:
        await self.storage.set_state(self.key, state)

    async def get_data(self) -> Dict[str, Any]:
        return await self.storage.get_data(self.key)

    async def set_data(self, data: Dict[str, Any]) -> None:
        await self.storage.set_data(self.key, data)

    async def update_data(self, **data: Any) -> Dict[str, Any]:
        return await self.storage.update_data(self.key, data)

    async def clear(self) -> None:
        await self.storage.clear(self.key)
