"""In-memory files for Telegram multipart uploads."""
from __future__ import annotations

from typing import Any, Dict, List, Tuple
from ._native import Request


class InputFile:
    def __init__(self, data: bytes, filename: str) -> None:
        if not isinstance(data, bytes):
            raise TypeError('data must be bytes')
        if not filename:
            raise ValueError('filename must not be empty')
        self.data = data
        self.filename = filename


def make_request(method: str, payload: Dict[str, Any]) -> Request:
    files: List[Tuple[str, str, bytes]] = []

    def convert(value: Any) -> Any:
        if isinstance(value, InputFile):
            name = f'file{len(files)}'
            files.append((name, value.filename, value.data))
            return f'attach://{name}'
        if isinstance(value, dict):
            return {key: convert(item) for key, item in value.items()}
        if isinstance(value, (list, tuple)):
            return [convert(item) for item in value]
        return value

    converted = convert(payload)
    return Request(method, converted, files)
