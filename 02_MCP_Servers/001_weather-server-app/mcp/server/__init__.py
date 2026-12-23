"""Stub implementation of :class:`MCPServer`.

The real ``mcp.server`` module provides a sophisticated async RPC server.
For the purpose of the unit tests this stub only needs to expose the
``MCPServer`` class, a ``tool`` decorator that simply returns the wrapped
function, and a ``run`` method that accepts a ``transport`` argument but
does nothing.
"""

from __future__ import annotations

from typing import Any, Callable, Coroutine, Awaitable


class MCPServer:
    """Minimal stub mimicking the public API used in the example.

    The constructor accepts a ``name`` argument to match the real
    implementation.  The ``tool`` decorator registers a function as a
    tool; the stub simply returns the function unchanged.
    """

    def __init__(self, name: str):
        self.name = name
        self.tools = {}

    def tool(self):
        """Return a decorator that registers a tool.

        The example uses ``@mcp.tool()`` so this method must return a
        decorator that receives the function, stores it, and returns the
        function unchanged.
        """

        def decorator(func: Callable[..., Awaitable[Any]] | Callable[..., Any]):
            self.tools[func.__name__] = func
            return func

        return decorator

    def run(self, *, transport: str | None = None):  # pragma: no cover
        """Placeholder run method.

        In the real server this would start listening for requests.  For
        the example we simply print a message so that the script can be
        executed without raising ``NotImplementedError``.
        """
        print(f"[Stub MCPServer] Running '{self.name}' server over {transport}.")
