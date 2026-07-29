---
name: bugfix
description: "Structured bug investigation from ticket to verified fix and merge request."
when_to_use: "fix bug, fix ticket, bugfix, debug issue, root cause, hotfix"
---

# Bugfix

Structured bug investigation from ticket to verified fix and merge request.

Read `skills/_shared.md` before executing.

## Triggers

- "fix bug", "fix ticket", "bugfix", "debug issue"
- Related: root cause, regression, hotfix path

## Prerequisites

- Jira MCP for ticket context, acceptance, reproduction steps
- Source-control MCP (GitLab/GitHub) for clone, branch, commit, MR/PR
- `config/projects.yaml` mapping components → repo paths and **local CI** hints (generic: lint, test, typecheck)

## Execution Flow

1. **Assess** — Confirm scope, severity, environment; link duplicates; note security sensitivity (escalate if L4).
2. **Diagnose** — Reproduce or narrow; gather logs/stack traces; form hypothesis; document in ticket comment (no secrets).
3. **Fix** — Minimal code change; match repo style; branch naming per `_shared.md`.
4. **Test** — Run project-local checks from `projects.yaml` / README (unit first, then integration if applicable).
5. **Review** — Self-review diff; update ticket with root cause + fix summary.
6. **MR/PR** — Open merge request with repro, verification steps, and CI result summary; link Jira issue.

## Escalation (L0–L4)

| Level | Scope | Action |
|-------|--------|--------|
| L0 | Read ticket/repo, local repro notes | Autonomous |
| L1 | Branch, small fix, local tests green | Autonomous |
| L2 | Push + open MR/PR, CI triggers | Autonomous; surface CI failures |
| L3 | API/contract change, multi-repo coordination | Plan + user approval |
| L4 | Data loss, security exploit, production hotfix policy | Human-led; agent assists read-only |

## Communication Rules

- One ticket ↔ one primary MR unless user expands scope.
- CI: report pass/fail and job name; attach log snippets only when short and scrubbed.
- Escalate ambiguity on expected behavior to ticket owner before coding.
