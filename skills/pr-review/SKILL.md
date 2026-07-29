---
name: pr-review
description: "Aggregate open merge requests or pull requests across configured repositories and summarize review load and CI health."
when_to_use: "pr status, open mrs, what needs review, mr status, review queue, stale PRs"
---

# PR Review

Aggregate open merge requests or pull requests across configured repositories and summarize review load and CI health.

Read `skills/_shared.md` before executing.

## Triggers

- "pr status", "open mrs", "what needs review", "mr status"
- Paraphrases: review queue, stale PRs, pipeline red on open changes

## Prerequisites

- **GitLab:** GitLab MCP (or API) + `config/projects.yaml` listing repo paths or URLs
- **GitHub:** GitHub MCP + same registry; ensure token scopes include `pull_requests` / `repo` as needed
- Optional: CI job naming patterns in config for clearer pipeline summaries

## Execution Flow

1. Load `config/projects.yaml` → enumerate all repos (respect path overrides / groups).
2. **Query** each host: open MRs/PRs authored by team or targeting default branch (use filters from config if present).
3. **Aggregate** into one table: repo, title, author, age, reviewers, approvals, pipeline state.
4. **Staleness:** flag items older than threshold (e.g. 3d / 7d) from `_shared.md` or defaults.
5. **Pipeline:** summarize latest pipeline/check suite per item; link failures without dumping full logs.
6. **Variant — GitLab:** use MR IID, `merge_status`, approval rules, and GitLab CI pipeline names.
7. **Variant — GitHub:** use PR number, mergeability, checks API, and Actions workflow conclusions.

## Escalation (L0–L4)

| Level | Scope | Action |
|-------|--------|--------|
| L0 | Read-only list + counts | Execute autonomously |
| L1 | Add labels / request review via API | Execute with user-visible summary |
| L2 | Comment nudges, re-run failed jobs | Preview message/command; confirm |
| L3 | Draft reviews, approve, merge | User approval required |
| L4 | Force-push, branch protection bypass, admin merge | Never without explicit human |

## Communication Rules

- Sort by risk: failing CI first, then stale, then rest.
- Cap raw rows (e.g. top 25) with "and N more" to stay scannable.
- Name the forge (GitLab vs GitHub) in the header when mixed.
