"""Dependencies declared on handler parameters."""
from typing import Any, Callable


class _Dependency:
    def __init__(self, factory: Callable[[], Any]) -> None:
        if not callable(factory):
            raise TypeError('dependency factory must be callable')
        self.factory = factory


def Depends(factory: Callable[[], Any]) -> Any:
    """Resolve a zero-argument factory for each handler invocation."""
    return _Dependency(factory)
