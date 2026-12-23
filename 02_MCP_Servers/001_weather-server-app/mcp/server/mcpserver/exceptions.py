"""Stub for :mod:`mcp.server.mcpserver.exceptions`.

The real package exposes several exception classes.  The example only
needs :class:`ToolError`, so we provide that here.
"""

class ToolError(Exception):
    """Exception raised by MCP tools on failure."""
