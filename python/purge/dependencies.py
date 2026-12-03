"""Dependencies declared on handler parameters."""
from typing import Any, Callable
from ._native import Dependency as _Dependency


def Depends(factory: Callable[[], Any]) -> Any:
    """Resolve a zero-argument factory for each handler invocation."""
    return _Dependency(factory)
