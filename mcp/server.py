#!/usr/bin/env -S uv run -s
# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "mcp",
#     "pygithub",
# ]
# ///

"""Foundry MCP server entry point — GitHub tools only.

Set GITHUB_PAT in the environment, then run this file directly (uv handles
the inline dependencies above) or point your MCP client at it.
"""

import os

from github import Github

import github_tools  # noqa: F401  (registers @app.tool() functions)
from _shared import app, deps

if __name__ == "__main__":
    pat = os.environ.get("GITHUB_PAT")
    if pat:
        deps.github = Github(pat)
    app.run("stdio")
