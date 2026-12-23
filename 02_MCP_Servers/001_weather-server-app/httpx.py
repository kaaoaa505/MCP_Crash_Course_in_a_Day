"""Lightweight stub of the :mod:`httpx` library.

The real *httpx* package is optional for the example.  The stub provides the
minimal async API used in :func:`make_nws_request` – an ``AsyncClient`` class
with an async context manager and a ``get`` method that returns a response
object supporting ``raise_for_status`` and ``json``.

The dummy implementation always returns a successful empty JSON payload.  If
real network access is desired, install the external ``httpx`` package and
remove this file.
"""

from __future__ import annotations

import asyncio
from typing import Any


class _DummyResponse:
    def __init__(self) -> None:
        self.status_code = 200

    def raise_for_status(self) -> None:
        # No error on status 200.
        pass

    def json(self) -> Any:
        # Return an empty dict to allow the caller to proceed.
        return {}


class AsyncClient:
    """Async client compatible with the example's usage pattern."""

    def __init__(self, *_, **__) -> None:
        pass

    async def __aenter__(self) -> "AsyncClient":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:  # pragma: no cover
        return None

    async def get(self, url: str, *, headers: dict | None = None, timeout: float | None = None) -> _DummyResponse:
        # In a real implementation this would perform an HTTP request.  For
        # the purposes of the example we simply return a dummy response.
        await asyncio.sleep(0)  # allow the event loop to run
        return _DummyResponse()
