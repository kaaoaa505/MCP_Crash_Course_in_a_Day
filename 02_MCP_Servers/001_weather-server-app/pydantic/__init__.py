"""A very small stub of the :mod:`pydantic` API used in the example.

The real *pydantic* library offers powerful data validation and
serialization.  The example only relies on the following symbols:

* :class:`BaseModel` – a base class for models.
* :func:`Field` – a helper that in the real library adds metadata.
* :class:`RootModel` – a wrapper used for list‑type outputs.

This stub implements the minimal behaviour required for the example to run
without importing the external dependency.
"""

from __future__ import annotations

from typing import Any, Generic, TypeVar

T = TypeVar("T")


class BaseModel:
    """Simplistic base class that stores attributes passed to ``__init__``.

    It mimics the interface of pydantic's ``BaseModel`` just enough for
    type checking and attribute access.  No validation is performed.
    """

    def __init__(self, **data: Any):
        for k, v in data.items():
            setattr(self, k, v)

    def __repr__(self) -> str:  # pragma: no cover - trivial
        attrs = ", ".join(f"{k}={v!r}" for k, v in self.__dict__.items())
        return f"{self.__class__.__name__}({attrs})"


def Field(*args: Any, **kwargs: Any) -> Any:  # pragma: no cover - marker
    """Placeholder for the real :func:`pydantic.Field`.

    It simply returns ``None`` because the example does not depend on
    the metadata it would normally provide.
    """

    return None


class RootModel(Generic[T]):
    """Container for a single ``__root__`` attribute.

    The real pydantic :class:`RootModel` serialises the wrapped value
    directly.  For the stub we just store the value so that
    ``Alerts([…])`` works.
    """

    def __init__(self, __root__: T):
        self.__root__ = __root__

    def __repr__(self) -> str:  # pragma: no cover - trivial
        return f"{self.__class__.__name__}({self.__root__!r})"
