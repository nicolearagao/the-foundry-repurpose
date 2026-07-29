# foundry-reuse

The parts of this harness worth carrying into **The Foundry**, pulled out on their own so
they can be dropped into a new repo without the other ~15 skills, 7-service MCP server,
and Discovery-specific config that this harness also contains.

See `Reading The Foundry — What I Found` (Nicole → Mitch, July 2026) for the full writeup
this folder implements. Each subsection below corresponds to one "worth reusing" item there.

## Contents

| Doc's item | Here | Source in this repo |
|---|---|---|
| L0–L4 escalation framework | `docs/handoff-protocol.md` | `docs/handoff-protocol.md` |
| Skill file architecture (4 kept skills) | `skills/*/SKILL.md`, `skills/_shared.md` | `skills/{bugfix,ci-iteration,pr-review,spec-dev}/SKILL.md` |
| Multi-role review → diff gate | `skills/multi-role-review/SKILL.md`, `roles/` | `skills/multi-role-review/SKILL.md`, `roles/` |
| Report envelope schema | `roles/schemas/*.json` | `roles/schemas/report-envelope.schema.json`, `change-set-review.schema.json` |
| GitHub MCP server | `mcp/` | `mcp/discovery_tools/github_tools.py`, `_shared.py` |
| Phased workflows w/ artifact handoffs | *(pattern only, not a separate file)* | see `skills/ci-iteration/SKILL.md` steps 6 & 8 — the clearest worked example |

## What changed vs. the originals

Nothing here is a rewrite of behavior — these are the same files, trimmed of
Discovery/Red Hat-specific plumbing so they stand alone:

- **`skills/_shared.md`** — dropped the "Team context (Discovery)" section (Jira project
  keys, `quipucords` naming, `#forum-discovery`). The process/config/escalation sections
  that other skills actually depend on are unchanged, just genericized (e.g. "issue
  tracker" instead of "Jira").
- **`mcp/_shared.py`** — the original also carried Jira/Confluence/GitLab/Drive/Calendar
  deps and a Jira-specific TTL cache. This version keeps only `app`, `deps`, `_wrap` —
  what `github_tools.py` actually needs. `github_tools.py`'s only change is its import
  path (`discovery_tools._shared` → `_shared`, since this is now a flat two-file module
  instead of a package).
- **`mcp/server.py`** — new, minimal. The original `discovery_mcp.py` entry point wired up
  6 services from a shared `startup()`; this one just sets `deps.github` from `GITHUB_PAT`
  and runs the server.
- **`roles/support/ROLE.md`** — dropped a "Skills" subsection referencing
  `support-investigation`, a Slack/Jira-specific skill not included here.
- **The other 5 role files, `roles/_shared.md`, and the 4 kept `SKILL.md` files** — copied
  verbatim; they were already team-agnostic in the source repo.

## Using this

- **Skills**: point Claude Code / Cursor at `skills/` and `roles/` (adjust paths in
  `SKILL.md`/`ROLE.md` files if you don't keep the same top-level layout). Fill in
  `config/team.yaml`, `config/projects.yaml`, `config/guardrails.yaml` per `skills/_shared.md`
  — those configs aren't included here since they're inherently team-specific.
- **MCP server**: `cd mcp && GITHUB_PAT=... ./server.py` (uv-managed inline deps), or point
  your MCP client config at `server.py` directly.
- **Multi-role review**: needs at least the `roles/` tree here (ROLE.md + prompt-template.md
  per persona) and `roles/schemas/` for the sub-agents' JSON output to validate against.

## Not included (see the doc's open questions)

This folder is tooling that *implements* gates and context — it doesn't answer The
Foundry's open questions about test-freeze enforcement, DoD format, or where
cross-session project memory lives. Those are still open per the doc's Questions section.
