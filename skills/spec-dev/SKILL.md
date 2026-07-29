---
name: spec-dev
description: "Spec-first feature development: clarify requirements, plan, implement, and validate with traceable artifacts."
when_to_use: "spec and implement, spec-dev, design and build, feature from ticket, technical design"
---

# Spec Dev

Spec-first feature development: clarify requirements, plan, implement, and validate with traceable artifacts.

Read `skills/_shared.md` before executing.

## Triggers

- "spec and implement", "spec-dev", "design and build"
- Related: feature from ticket, technical design + code

## Prerequisites

- Jira MCP for epic/story scope and acceptance criteria
- Source-control MCP for branch, commits, MR/PR
- Writable `tmp/artifacts/spec-dev/<slug-or-ticket>/` per guardrails (ephemeral; not committed)

## Execution Flow

1. **Specify** — Capture goal, non-goals, acceptance criteria, and risks in `tmp/artifacts/spec-dev/.../spec.md`.
2. **Clarify** — List open questions; resolve against ticket/comments or user; update spec.
3. **Plan** — Add `plan.md`: tasks, file touch list, test strategy, rollback/feature flag notes.
4. **Implement** — Branch work; keep commits coherent; reference spec sections in MR description.
5. **Validate** — Run CI commands from `config/projects.yaml` / project docs; record results in `validation.md` or MR body.

Artifacts layout: `tmp/artifacts/spec-dev/<id>/spec.md`, `plan.md`, optional `diagrams/` (mermaid or links only).

## Escalation (L0–L4)

| Level | Scope | Action |
|-------|--------|--------|
| L0 | Draft spec/plan under tmp/ | Autonomous |
| L1 | Implement behind flag / incremental slices | Autonomous with checkpoints |
| L2 | User-visible behavior or schema change | User approves spec before code |
| L3 | Cross-service contracts, migrations | Approved design + rollout plan |
| L4 | Regulatory / PII / billing semantics | Human sign-off on spec |

## Communication Rules

- Point readers to artifact paths; do not paste full specs into chat unless short.
- After each phase, 3–5 bullet status to user (decisions, blockers, next).
- Delete or avoid committing `tmp/`; respect `.gitignore`.
