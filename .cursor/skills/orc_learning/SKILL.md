---
name: orc_learning
description: >
  Incrementally mine the orchestration audit log and agent transcripts to
  extract routing calibration patterns. Updates orc_learned_patterns.md with
  durable corrections, duration heuristics, and keyword signals. Use when the
  user asks to improve routing accuracy, learn from past routing decisions, or
  calibrate the orchestration system.
---

# Orchestration Learning

Build a self-improving feedback loop for the orc_ routing system by mining
audit data and transcripts incrementally.

## Inputs

- Audit log: `.cursor/orc_audit_log.jsonl`
- Transcripts: `~/.cursor/projects/<workspace-slug>/agent-transcripts/`
- Incremental index: `.cursor/hooks/state/orc_learning_index.json`
- Existing patterns: `.cursor/orc_learned_patterns.md`

## Workflow

1. **Load state**: Read `.cursor/orc_learned_patterns.md` and the incremental
   index. If either is missing, start fresh.

2. **Process audit log incrementally**:
   - Read `.cursor/orc_audit_log.jsonl`.
   - Skip entries already processed (tracked by line count in index).
   - Pair `subagentStart` + `subagentStop` entries by `conversation_id` +
     `subagent_type` to get full task lifecycle.
   - Extract signals from each pair (see Signal Extraction below).

3. **Scan transcripts for corrections** (optional, if transcripts exist):
   - Process only new/modified transcript files (mtime-based, same as
     continual-learning pattern).
   - Look for user messages that indicate routing corrections:
     - "that should have been orc_low/medium/high"
     - "too complex for", "too simple for", "wrong agent"
     - Re-routing after a subagent error or incomplete result
   - Extract the correction as a learned pattern.

4. **Merge into learned patterns file**:
   - Update matching bullets in place.
   - Add net-new patterns only.
   - Deduplicate semantically similar entries.
   - Keep the file under 100 bullets total (prune lowest-confidence items).

5. **Update incremental index**:
   - Store the audit log line count processed.
   - Store transcript mtimes for processed files.
   - Remove entries for deleted transcript files.

## Signal Extraction

From each paired start/stop audit entry, extract:

### Duration anomalies
- `orc_low` task with `duration_ms > 30000` → possible under-classification
- `orc_high` task with `duration_ms < 5000` → possible over-classification
- `orc_medium` task with `duration_ms > 120000` → might be high

### Error patterns
- `status: "error"` → note the subagent type and prompt keywords
- Repeated errors in same tier → classification criteria may be wrong

### Prompt keyword correlations
- Track which keywords in `prompt_preview` correlate with each tier
- Over time, build a keyword→tier affinity list
- Examples: "rename" → low, "end-to-end" → medium, "architecture" → high

### User corrections (from transcripts)
- Explicit re-routes are the highest-signal data
- Weight these 3x over duration-based heuristics

## orc_learned_patterns.md Output Contract

Keep only these sections:

```markdown
## Duration Heuristics
- [bullets about duration thresholds learned from data]

## Keyword Signals
- [bullets about prompt keywords that correlate with tiers]

## Correction History
- [bullets about explicit user corrections]

## Misroute Patterns
- [bullets about recurring misclassification patterns]
```

Use plain bullet points only. Each bullet should be:
- Actionable (tells the router something useful for future classification)
- Specific (references concrete keywords, thresholds, or patterns)
- Dated (include rough timeframe like "as of Feb 2026")

Do not write confidence scores, evidence blocks, or process metadata.

## Incremental Index Format

```json
{
  "version": 1,
  "audit_log": {
    "lines_processed": 0,
    "last_processed_at": null
  },
  "transcripts": {
    "/abs/path/to/file.jsonl": {
      "mtime_ms": 1730000000000,
      "last_processed_at": "2026-02-23T12:00:00.000Z"
    }
  }
}
```

## Inclusion Bar

Keep a pattern only if:
- Supported by 2+ data points (or 1 explicit user correction)
- Actionable for future routing decisions
- Stable (not a one-off anomaly)
- Non-sensitive (no prompt content that reveals private data)

## Exclusions

Never store:
- Raw prompt text beyond keyword extractions
- Secrets, tokens, or credentials from prompts
- One-off task details (specific file paths, branch names)
- Transient error messages

## When to Run

- **On request**: User asks to "learn from routing" or "calibrate routing"
- **Periodically**: After every ~20 routed tasks (check audit log length)
- **After corrections**: When user explicitly corrects a routing decision
