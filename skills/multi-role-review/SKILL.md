---
name: multi-role-review
description: "Run a structured, multi-perspective review of a change set and merge findings into one envelope."
when_to_use: "review changes, review this MR, review this PR, multi-role review, comprehensive review, parallel review"
---

# Multi-Role Review

Run a structured, multi-perspective review of a change set and merge findings into one envelope.

Read `skills/_shared.md` before executing.

## Triggers

- "review changes", "review this MR", "review this PR"
- "multi-role review", "perspective review"
- "comprehensive review", "parallel review"

## Prerequisites

- `roles/` directory with one `ROLE.md` per persona (scope, checklist, anti-patterns)
- `roles/schemas/report-envelope.schema.json` (or equivalent path) for validated outputs
- `roles/prompt-template.md` — shared instructions for sub-agents (add from harness template if missing)
- Diff or MR/PR identifier plus base branch context

## Execution Flow

1. **Select relevant roles** — Choose 3–5 `ROLE.md` files based on change type (e.g., security, UX, ops, data). Skip redundant personas.
2. **Dispatch parallel sub-agents** — Each agent receives: diff summary, role file excerpt, and the shared instructions from **`roles/prompt-template.md`** (or `prompt-template.md` next to roles if your layout differs). Ask each to emit JSON matching **`roles/schemas/report-envelope.schema.json`**.
3. **Collect reports** — Validate envelopes; if schema errors, one repair pass per role (quote invalid fragment only).
4. **Synthesize combined review** — Merge non-duplicative findings: **must-fix**, **should-fix**, **nit**, **questions**; note disagreements explicitly. Attach role attribution per finding.

## Escalation (L0-L4 table)

| Level | Scope | Action |
|-------|--------|--------|
| L0 | Read-only diff analysis, local role simulation | Execute autonomously |
| L1 | Post review comment draft (markdown) | User pastes or approves send |
| L2 | Request changes / block merge in tool UI | User executes in UI |
| L3 | Architectural hold or security exception | Human decision |
| L4 | Compliance, export, or safety-critical systems | Escalate; do not "LGTM" |

## Communication Rules

- Keep per-role sections short; **deduplicate** before the user reads.
- Never claim human sign-off; output is **advisory** unless a recorded approver says otherwise.
- If `report-envelope.schema.json` is missing, fall back to markdown sections but state schema gap in the synthesis header.
