# Shared skill context

Read this preamble before executing any skill in `skills/*/SKILL.md`. It supplies common context so per-skill files stay short.

> This file is genericized from the source harness's `skills/_shared.md`, which had a "Team context (Discovery)" section
> (Jira project keys, product naming, internal escalation channels) specific to that team. Replace the sections below
> with whatever's true for your own team/project before relying on this.

## Config sources

- `config/team.yaml` — board filter, process settings (Scrum/Kanban), members, ceremonies
- `config/projects.yaml` — repo paths, tech stacks, CI info
- `config/guardrails.yaml` — secrets handling, forbidden git staging commands, `tmp/` policy, commit rules (read for full policy; do not bypass)
- `config/user.yaml` — per-engineer `projects_root` and path overrides

## Process rules

Read `config/team.yaml` to determine Scrum vs Kanban behavior:
- **Kanban**: No sprint fields. Respect WIP limits. Columns flow left-to-right.
- **Scrum**: Sprint assignment required. Respect velocity targets.
- Story points and default values are in `config/team.yaml`.
- Issue-tracker project keys and board filter are in `config/team.yaml`.

## CI/CD

Read `config/projects.yaml` for each project's CI system and local_ci commands.
Do not assume a specific CI platform — check the config.

## Defaults (referenced by multiple skills)

Tune here instead of duplicating numbers in each `SKILL.md`.

- **Issue-tracker read volume:** Summarize at most **50** issues per response unless the user asks for more. Batch issue-key lookups in chunks of **25** keys.
- **Open MR/PR staleness:** Flag items idle **≥ 7 days**; call out **≥ 14 days** as high-attention stale (skills may refine if `team.yaml` later adds explicit thresholds).
- **Bugfix / feature branches:** `fix/<ISSUEKEY>-short-slug` or `feature/<ISSUEKEY>-short-slug` using the ticket key (e.g. `fix/PROJ-1234-segfault-on-scan`). Match the dominant convention in the target repo if it clearly differs.

## Issue-tracker write policy

- **Destructive or terminal transitions** (e.g. Closed, Rejected, Won't Do, duplicate): require **explicit user confirmation** per issue or batch; do not silently bulk-close.
- **After mutating an issue:** In the reply, include **issue key**, **issue URL** if known, **new status**, and a **one-line** summary of other material field changes.

## Verification

Run this project's documented check/test command before committing harness or application changes.

## Delegation

Use sub-agents (Task tool) for parallel work.
Artifacts go under `tmp/` (gitignored scratch). NEVER store credentials there.

## Escalation framework

All skills follow L0–L4 escalation levels defined in `docs/handoff-protocol.md`.
