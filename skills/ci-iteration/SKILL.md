---
name: ci-iteration
description: "Closed-loop CI iteration: trigger build, wait, cache logs/artifacts under tmp/, analyze, fix, self-review, push, rebuild. Works in any MCP-capable agent (Cursor, Claude Code, etc.). Optional remote QA agent only when the user requests it."
when_to_use: "iterate on build, run the QA loop, fix and rebuild, submit to QA, continue the iteration, ci iteration, dev-qa loop"
---

# CI Iteration

Run a **trigger → wait → download → analyze → fix → review → push → rebuild**
loop using MCP tools and local files under `tmp/`. The same skill runs in
Cursor, Claude Code, or any other frontend that exposes the needed MCP
servers.

Read `skills/_shared.md` for common config, scoping, artifact, and escalation context.

## Triggers

- "iterate on build", "run the QA loop", "fix and rebuild"
- "submit to QA", "get QA analysis for build N", "continue the iteration"
- "ci iteration", "dev-qa loop"

## Prerequisites

**Always:**

- `config/projects.yaml` — resolve which component, job path, CI system, and URLs apply
- Branch pushed or build parameters known
- MCP servers appropriate to your CI backend (see below)

**Team-specific CI (Jenkins, custom bridge, etc.):**

- Whatever MCP or CLI your harness documents for that stack (often read-only
  investigation tools plus optional write tools for triggers). Respect any
  read-only mode env vars your team configures.

**GitLab CI / GitHub Actions:**

- GitLab and/or GitHub MCP (or equivalent) in the session — use the tools your
  client lists to trigger or refresh pipelines/workflows and fetch logs or
  artifacts. Prefer downloading into this repo’s `tmp/` when the tool supports
  a destination path.

**Optional — remote QA agent only when asked:**

- If your team wires a sandboxed QA MCP or agent, use it only when the user
  explicitly asks for that path (see **Optional remote QA**).

## Pick the CI backend

Before Step 1, decide from `config/projects.yaml` (and the user’s goal) which
path applies. Replace tool names below with what your session actually exposes.

| Backend | Trigger / wait | Cache locally | Analyze |
|--------|----------------|---------------|---------|
| **Jenkins** (example) | Team CI MCP: trigger, track, monitor until done | Download console + artifacts into `tmp/` | Read cached files under `tmp/` |
| **Hosted CI** (GitLab / GitHub) | Pipeline or workflow APIs from the platform MCP | Logs/artifacts into `tmp/` when supported | Local files + MCP summaries |
| **Other** (Tekton, Konflux, etc.) | Per your team’s ci-debug or platform docs | Same principle: persist under `tmp/` | Same |

If unsure, ask once which CI system backs this build.

## Execution flow

### Step 1 — Trigger build (if needed)

If the user already supplied a finished build id or artifact bundle, skip to Step 3.

Use your team’s documented trigger tools (Jenkins job parameters, GitLab
pipeline run, workflow dispatch, etc.). Record job path, run id, URLs, and
parameters in the iteration artifact.

### Step 2 — Wait for completion

Poll until the run reaches a terminal state (success, failed, cancelled).
Respect VPN, auth, and timeouts; surface stalled builds to the user.

### Step 3 — Download console log, artifacts, and results

Prefer helpers that land outputs under **`tmp/`** in this project (fast
re-reads, fewer repeated network calls). Note returned directories for later steps.

### Step 4 — Analyze cached files

Work from **local paths** under `tmp/` (console text, junit, structured logs).
Do not re-fetch large logs if the cache already has them.

If you need a **structured QA-style checklist**, use `roles/qa/prompt-template.md`
(or your team’s QA role file) as an extraction guide unless the user opted into
a remote QA agent (below).

### Step 5 — Process findings and actions

Parse failures, flakes, and infra issues. Categorize recommended actions by
escalation level per `docs/handoff-protocol.md`:

| Level | Behavior |
| ----- | -------- |
| L0 | Execute silently (log to `tmp/`) |
| L1 | Execute with brief user notification |
| L2 | Show preview, ask "proceed?" |
| L3 | Show preview, require explicit "yes" |
| L4 | Recommend only |

Separate **fixable** vs **infra/environment** issues; carry known infra issues
into the next iteration artifact.

### Step 6 — Write iteration artifact

Write:

`tmp/artifacts/ci-iteration/<project>-<branch>/iteration-<N>.md`

Include: build identifiers, findings, fixes applied (after Step 7), known
issues, next plan. At the **start** of each cycle, re-read prior `iteration-*.md`
files in that folder.

### Step 7 — Implement fixes

1. Use error context from Step 4 (logs, failing step, local hints).
2. Locate code or config in the target repo (respect `projects_root` / paths
   from `config/projects.yaml`).
3. Implement the minimal fix.
4. Run local checks per the target repo’s documented test command or your
   team’s testing rules (e.g. `.cursor/rules/testing.mdc` when present).

### Step 7b — Generated CI definitions (e.g. Jenkins XML from DSL)

When the fix touches **generated** CI job definitions (common with Job DSL /
Gradle exports):

1. **Edit source definitions only** — not hand-edited generated XML as the
   source of truth unless your team explicitly does so.
2. Regenerate artifacts using the repo’s documented command (often `./gradlew`
   tasks that emit XML).
3. Deploy or upload using your team’s approved tooling, pointing at the
   **newly generated** files.
4. Do not paste untracked hand-written XML into production deploy paths.

### Step 8 — Review fixes (self-evaluation)

Before push, evaluate the change (minimal fix, tests run, no obvious new
failures) and write:

`tmp/artifacts/ci-iteration/<project>-<branch>/review-<N>.md`

Include a short verdict line: **`ready`** / **`needs-work`** / **`blocked`**, plus notes.

- `ready` → Step 9
- `needs-work` → return to Step 7
- `blocked` → stop for human decision

Optional: run **multi-role-review** for a second pass if the user wants depth.

### Step 9 — Push and restart

1. Commit (repo conventions).
2. Push the working branch.
3. Go to **Step 1** for the next build.

### Single "continue" mid-loop

When the user says "continue":

1. If a build is still running → wait (Step 2).
2. If results exist but are not cached → Step 3, then 4–5.
3. If findings are pending implementation → Step 7 onward.
4. If only push/rebuild remains → Step 9 → Step 1.

## Optional remote QA

Use only when the user asks for a **sandboxed** QA pass **and** your harness
documents how to invoke it:

1. Fill the QA prompt template with build identifiers and known issues.
2. Run the documented submit/wait/extract flow.
3. Feed the report into Step 5.

If no remote QA is available, perform Steps 4–5 in the current session using
files under `tmp/`.

## Speedrun mode

When the trigger includes **"speedrun"**, chain Steps 1–9 with L0–L1 auto-run and
L2 speedrun-safe actions auto-run + logged. Still pause for L3+, non-safe L2,
`needs-work` / `blocked`, hard errors, or when all fixable failures are cleared.

Treat **job cancellation**, **live config deploy**, and other high-blast-radius
actions as **not speedrun-safe** — confirm with the user unless policy says otherwise.

## Related documentation

- `skills/ci-debug/SKILL.md` — read-only investigation patterns
- `docs/handoff-protocol.md` — escalation levels
- `roles/qa/ROLE.md`, `roles/qa/prompt-template.md` — QA checklist when present
- `roles/schemas/` — structured report shapes when your team uses them
