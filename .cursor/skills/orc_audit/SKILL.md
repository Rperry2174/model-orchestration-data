---
name: orc_audit
description: >
  Review and analyze the orchestration audit trail. Use when the user asks about
  routing accuracy, wants to see what was routed where, or needs to audit past
  task delegation decisions. Capture is automatic via hooks — this skill is for
  reading and analyzing the log.
---

# Orchestration Audit Trail

The audit log at `.cursor/orc_audit_log.jsonl` is populated **automatically**
by the `subagentStart` and `subagentStop` hooks in `.cursor/hooks.json`.
No manual logging is needed — every orc_ subagent invocation is captured.

## How capture works

The hook at `.cursor/hooks/orc_audit.py` fires on two events:

| Event | Matcher | What it captures |
|-------|---------|-----------------|
| `subagentStart` | `orc_low\|orc_medium\|orc_high` | timestamp, subagent type, model, prompt preview (first 500 chars) |
| `subagentStop` | `orc_low\|orc_medium\|orc_high` | timestamp, subagent type, status, duration, result preview (first 300 chars) |

Each event writes one JSONL line. A routed task produces two entries (start + stop).

## Log schema

```json
{
  "timestamp": "ISO-8601",
  "event": "subagentStart | subagentStop",
  "conversation_id": "stable conversation ID",
  "subagent_type": "orc_low | orc_medium | orc_high",
  "model": "fast | claude-sonnet-4-6 | claude-opus-4-6",
  "prompt_preview": "(start only) first 500 chars of the prompt",
  "status": "(stop only) completed | error",
  "duration_ms": "(stop only) execution time in ms",
  "result_preview": "(stop only) first 300 chars of the result"
}
```

## Reviewing the audit trail

### 1. Read the log
Read `.cursor/orc_audit_log.jsonl` and parse each line as JSON.

### 2. Pair start/stop entries
Match entries by `conversation_id` + `subagent_type` to see the full
lifecycle of each routed task.

### 3. Summarize by tier
Count `subagentStart` entries per subagent type:

```
Routing Summary
───────────────
orc_low:    12 tasks (48%)
orc_medium:  9 tasks (36%)
orc_high:    4 tasks (16%)
───────────────
Total:      25 tasks
```

### 4. Flag potential misroutes
Scan `prompt_preview` fields for signals that suggest wrong classification:
- `orc_low` entries whose prompt mentions "across multiple files", "refactor",
  or "end-to-end" → might belong in medium
- `orc_high` entries whose prompt mentions "single file", "rename", or "typo"
  → might belong in low
- `orc_medium` entries with >8 files mentioned in prompt → might be high

### 5. Generate audit report
Produce a markdown table for human review:

```markdown
| # | Time | Type | Model | Prompt (abbrev) | Status | Duration |
|---|------|------|-------|-----------------|--------|----------|
| 1 | 10:30 | orc_low | fast | Fix typo in... | completed | 2.1s |
```

### 6. Performance analysis
Use `duration_ms` from stop entries to identify:
- Unusually slow low-complexity tasks (might be misclassified)
- Fast high-complexity tasks (might be over-scoped)
- Error rates per tier
