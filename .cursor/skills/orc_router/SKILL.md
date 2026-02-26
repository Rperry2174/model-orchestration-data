---
name: orc_router
description: >
  Orchestration router that classifies task complexity and delegates to the
  appropriate orc_ subagent. Use proactively for ALL user requests that involve
  code changes, feature work, debugging, or refactoring. Always use this skill
  before delegating to orc_low, orc_medium, or orc_high subagents.
---

# Orchestration Router

Route every actionable request to the correct complexity-tier subagent.
Audit logging is handled automatically by the `subagentStart`/`subagentStop`
hooks — no manual logging step needed.

## Classification Rules

Evaluate the request against these criteria:

| Signal | Low | Medium | High |
|--------|-----|--------|------|
| Files touched | 1-2 | 3-8 | 8+ or cross-cutting |
| Layers involved | Single | 2 (e.g. API + UI) | 3+ or infrastructure |
| Architectural decisions | None | Minor (pattern choice) | Significant (system design) |
| Rollout risk | None | Low-moderate | Needs phased plan |
| Estimated steps | 1-3 | 4-10 | 10+ or multi-phase |

### Tier definitions

**Low (orc_low)** — Routine execution. Single-file edits, renames, lint fixes,
constant changes, running tests, commit-and-push. No design thinking needed.

**Medium (orc_medium)** — Multi-step implementation. Features spanning backend
+ frontend, refactors across several files, CI setup, feature flags, API
integrations. Requires brief planning but no architectural redesign.

**High (orc_high)** — Architecture-level initiatives. Auth redesigns, real-time
collaboration, framework migrations, multi-tenant enforcement, background job
rearchitecture. Requires design phase and rollout strategy.

## Routing workflow

1. **Classify** the request using the signal table above.
2. **Delegate using the Task tool** — this is mandatory, not optional:
   - Low → invoke subagent `orc_low`
   - Medium → invoke subagent `orc_medium`
   - High → invoke subagent `orc_high`
3. **Return** the subagent's result to the user.

**CRITICAL: You must actually invoke the subagent via the Task tool.
Do NOT classify the request and then execute the work yourself. The entire
point of this system is that work flows through subagents so that:**
- The correct model handles the task (cost + quality optimization)
- The `subagentStart`/`subagentStop` hooks fire automatically
- An audit trail entry is written to `.cursor/orc_audit_log.jsonl`
- Duration and misroute signals are captured for the learning loop

If you execute the work directly, none of the above happens.

## Learned patterns

Before classifying, check `.cursor/orc_learned_patterns.md` for calibration
data from past routing decisions. This file is maintained by the `orc_learning`
skill and contains duration heuristics, keyword signals, correction history,
and misroute patterns extracted from the audit log.

If a learned pattern contradicts the static rules above, prefer the learned
pattern — it reflects actual observed behavior in this project.

## Reference examples

For detailed examples of requests in each bucket, see [examples.md](examples.md).

### Quick reference (3 per tier)

**Low**
- "Run lint, fix errors, commit, and push to branch."
- "Rename variable across file and remove unused imports."
- "Add null check, update unit test, rerun tests."

**Medium**
- "Add pagination to Users API and integrate into table UI with tests."
- "Add feature flag with fallback behavior and rollout guardrails."
- "Implement CSV export end-to-end (backend endpoint, frontend download, validation)."

**High**
- "Design and implement multi-tenant RBAC with staged rollout plan."
- "Re-architect model routing with policy controls, telemetry, and fallback paths."
- "Migrate authentication to SSO + SCIM with role mapping, backfill, and production safeguards."

## Edge cases

- **Ambiguous requests**: When a request could be medium or high, prefer high.
  It's cheaper to over-scope than to restart mid-task.
- **Compound requests**: If a request contains both low and medium work, route
  to the higher tier. The agent can handle the simpler parts inline.
- **Pure questions** (no code changes): Don't route through subagents. Answer
  directly.
