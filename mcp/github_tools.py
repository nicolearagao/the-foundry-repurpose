"""GitHub tools for the foundry MCP server.

Provides repository, PR, issue, and actions tools via the PyGithub library.

Requires: GITHUB_PAT environment variable (see server.py).
"""

from __future__ import annotations

from _shared import app, deps, _wrap
from mcp.server.fastmcp.exceptions import ToolError


def _require_github():
    if deps.github is None:
        raise ToolError("GitHub is not configured (set GITHUB_PAT)")
    return deps.github


@app.tool()
def github_list_repos(org: str = "", user: str = "") -> str:
    """List repositories for an organization or user.
    Args:
        org: GitHub organization name (optional).
        user: GitHub username (optional). If neither given, lists authenticated user's repos.
    """
    gh = _require_github()
    if org:
        repos = gh.get_organization(org).get_repos(sort="updated")
    elif user:
        repos = gh.get_user(user).get_repos(sort="updated")
    else:
        repos = gh.get_user().get_repos(sort="updated")
    items = [{"name": r.full_name, "url": r.html_url, "description": r.description or "", "language": r.language or ""} for r in repos[:50]]
    return _wrap("github_list_repos", items)


@app.tool()
def github_get_repo(repo: str) -> str:
    """Get details for a GitHub repository.
    Args:
        repo: Full repo name (e.g., 'org/repo').
    """
    gh = _require_github()
    r = gh.get_repo(repo)
    return _wrap("github_get_repo", {
        "name": r.full_name, "url": r.html_url, "description": r.description or "",
        "language": r.language or "", "default_branch": r.default_branch,
        "open_issues": r.open_issues_count, "stars": r.stargazers_count,
    })


@app.tool()
def github_list_prs(repo: str, state: str = "open") -> str:
    """List pull requests for a repository.
    Args:
        repo: Full repo name (e.g., 'org/repo').
        state: PR state — 'open', 'closed', or 'all'.
    """
    gh = _require_github()
    prs = gh.get_repo(repo).get_pulls(state=state, sort="updated", direction="desc")
    items = [{
        "number": p.number, "title": p.title, "state": p.state,
        "author": p.user.login, "url": p.html_url,
        "created": str(p.created_at), "updated": str(p.updated_at),
    } for p in prs[:30]]
    return _wrap("github_list_prs", items)


@app.tool()
def github_get_pr(repo: str, pr_number: int) -> str:
    """Get details for a specific pull request.
    Args:
        repo: Full repo name.
        pr_number: PR number.
    """
    gh = _require_github()
    p = gh.get_repo(repo).get_pull(pr_number)
    return _wrap("github_get_pr", {
        "number": p.number, "title": p.title, "state": p.state, "body": (p.body or "")[:2000],
        "author": p.user.login, "url": p.html_url, "merged": p.merged,
        "base": p.base.ref, "head": p.head.ref,
        "changed_files": p.changed_files, "additions": p.additions, "deletions": p.deletions,
    })


@app.tool()
def github_list_issues(repo: str, state: str = "open", labels: str = "") -> str:
    """List issues for a repository.
    Args:
        repo: Full repo name.
        state: Issue state — 'open', 'closed', or 'all'.
        labels: Comma-separated label filter (optional).
    """
    gh = _require_github()
    kwargs = {"state": state, "sort": "updated", "direction": "desc"}
    if labels:
        kwargs["labels"] = [lbl.strip() for lbl in labels.split(",")]
    issues = gh.get_repo(repo).get_issues(**kwargs)
    items = [{
        "number": i.number, "title": i.title, "state": i.state,
        "author": i.user.login, "url": i.html_url, "labels": [lbl.name for lbl in i.labels],
    } for i in issues[:30] if not i.pull_request]
    return _wrap("github_list_issues", items)


@app.tool()
def github_get_actions_runs(repo: str, branch: str = "", status: str = "") -> str:
    """List recent GitHub Actions workflow runs.
    Args:
        repo: Full repo name.
        branch: Filter by branch (optional).
        status: Filter by status — 'completed', 'in_progress', 'queued' (optional).
    """
    gh = _require_github()
    kwargs = {}
    if branch:
        kwargs["branch"] = branch
    if status:
        kwargs["status"] = status
    runs = gh.get_repo(repo).get_workflow_runs(**kwargs)
    items = [{
        "id": r.id, "name": r.name, "status": r.status, "conclusion": r.conclusion,
        "branch": r.head_branch, "url": r.html_url,
        "created": str(r.created_at),
    } for r in runs[:20]]
    return _wrap("github_get_actions_runs", items)
