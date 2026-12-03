"""Finite state storage interfaces and an in-memory implementation."""
from __future__ import annotations

import asyncio
from typing import Any, Dict, Optional, Protocol, Tuple

Key = Tuple[int, int]


class Storage(Protocol):
    async def get_state(self, key: Key) -> Optional[str]: ...
    async def set_state(self, key: Key, state: Optional[str]) -> None: ...
    async def get_data(self, key: Key) -> Dict[str, Any]: ...
    async def set_data(self, key: Key, data: Dict[str, Any]) -> None: ...
    async def update_data(self, key: Key, data: Dict[str, Any]) -> Dict[str, Any]: ...
    async def clear(self, key: Key) -> None: ...


class MemoryStorage:
    """Process-local storage. Supply your own Storage for persistent state."""
    def __init__(self) -> None:
        self._states: Dict[Key, str] = {}
        self._data: Dict[Key, Dict[str, Any]] = {}
        self._lock = asyncio.Lock()

    async def get_state(self, key: Key) -> Optional[str]:
        async with self._lock:
            return self._states.get(key)

    async def set_state(self, key: Key, state: Optional[str]) -> None:
        async with self._lock:
            if state is None:
                self._states.pop(key, None)
            else:
                self._states[key] = state

    async def get_data(self, key: Key) -> Dict[str, Any]:
        async with self._lock:
            return self._data.get(key, {}).copy()

    async def set_data(self, key: Key, data: Dict[str, Any]) -> None:
        async with self._lock:
            self._data[key] = data.copy()

    async def update_data(self, key: Key, data: Dict[str, Any]) -> Dict[str, Any]:
        async with self._lock:
            current = self._data.setdefault(key, {})
            current.update(data)
            return current.copy()

    async def clear(self, key: Key) -> None:
        async with self._lock:
            self._states.pop(key, None)
            self._data.pop(key, None)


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
