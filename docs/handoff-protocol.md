# Handoff Protocol — L0–L4 Escalation

Defines escalation levels for agentic actions.
Every skill and role tags its actions with one of these levels.

## Escalation Matrix

| Level | Label | Description | Examples |
|-------|-------|-------------|----------|
| L0 | Auto-read | Read-only, no side effects. Auto-execute. | Query Jira, read files, search repos |
| L1 | Auto-write (local) | Write to local workspace only. Auto-execute. | Write to tmp/, update brag docs, generate reports |
| L2 | Mutate (remote, low risk) | Remote side effects, reversible. Pause for approval. | Transition Jira ticket, push to feature branch, trigger CI |
| L3 | Mutate (remote, high risk) | Remote side effects, significant impact. Require approval. | Create MR/PR, create Jira tickets, modify pipeline configs |
| L4 | Human-only | Irreversible or high-stakes. Human must execute. | Merge to main, deploy to production, delete resources, dismiss CVEs |

## Behavior

- **L0–L1**: Agent auto-executes. No pause needed.
- **L2**: Agent pauses and describes the action. Proceeds on user approval.
- **L3**: Agent presents full plan with rationale. Proceeds only on explicit approval.
- **L4**: Agent describes what needs to happen but does NOT execute. Human takes the action.

## Speedrun Mode

When the user says "speedrun" or "just do it", escalation thresholds shift:
- L0–L2: Auto-execute
- L3: Pause for approval
- L4: Still human-only (never auto-execute)

Speedrun mode does NOT override L4 guardrails.

## Report Envelope

Role-based reviews produce JSON reports matching `roles/schemas/report-envelope.schema.json`.
Each recommended action includes an `escalation_level` field (L0–L4).

The orchestrating agent:
1. Collects reports from all dispatched roles
2. Groups recommended actions by escalation level
3. Auto-executes L0–L1 actions
4. Presents L2+ actions for user approval
5. Never executes L4 actions

## Dispatch Pattern

Skills dispatch sub-agents via the Task tool with role-specific prompt templates.
Each sub-agent:
1. Reads `roles/_shared.md` for common context
2. Reads `roles/<name>/ROLE.md` for scope and authority
3. Performs analysis within its authority level
4. Returns a JSON report matching the envelope schema
