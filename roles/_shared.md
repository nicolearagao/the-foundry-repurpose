# Shared role context

Read this preamble before executing any role evaluation.

## Context sources (all roles)

- `config/projects.yaml` — repo paths, tech tags, CI info.
- `config/team.yaml` — process settings, Jira projects, board filter, members, ceremonies.
- `config/guardrails.yaml` — automation boundaries, safety expectations.

## Dispatch

Use **Cursor sub-agents** (Task tool) with each role's `prompt-template.md` for bounded reviews. Parent agent owns integration across roles.

## Role enum

`developer`, `qa`, `devops`, `dx`, `product`, `engineering-manager`, `support`.
