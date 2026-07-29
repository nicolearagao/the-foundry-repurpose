"""Shared infrastructure for MCP tool modules.

Stripped down from the source harness's `discovery_tools/_shared.py`, which also carried
Jira/Confluence/GitLab/Drive/Calendar deps and a Jira-specific TTL cache. Only what
`github_tools.py` needs is kept here: the FastMCP app, a `deps` bag to hold configured
clients, and a `_wrap` helper for JSON-friendly tool return values.

Add fields to `Deps` and init them (e.g. from env vars, see `github_tools.py`'s
`GITHUB_PAT` pattern) as you plug in more tool modules.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Optional

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError  # noqa: F401  (re-exported for tool modules)

app = FastMCP("foundry-mcp")


@dataclass
class Deps:
    github: Optional[Any] = None


deps = Deps()


def _require(service: Any, name: str) -> Any:
    if service is None:
        raise ToolError(f"{name} is not configured")
    return service


def _wrap(func_name: str, result: Any, context: dict | None = None) -> str:
    if isinstance(result, (dict, list)):
        try:
            return json.dumps(result, separators=(",", ":"), ensure_ascii=False)
        except (TypeError, ValueError, OverflowError):
            return str(result)
    return str(result)
