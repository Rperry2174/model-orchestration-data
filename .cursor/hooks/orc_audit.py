#!/usr/bin/env python3
"""
Orchestration audit hook — logs every orc_ subagent start/stop to the audit trail
and flags duration-based misroute signals on stop events.

Fires on: subagentStart, subagentStop
Matcher:  orc_low|orc_medium|orc_high

Writes JSONL entries to .cursor/orc_audit_log.jsonl
"""

import json
import os
import sys
from datetime import datetime, timezone

AUDIT_FILENAME = ".cursor/orc_audit_log.jsonl"

DURATION_THRESHOLDS = {
    "orc_low": {"warn_above_ms": 30_000, "suspect": "medium"},
    "orc_medium": {"warn_above_ms": 120_000, "suspect": "high"},
    "orc_high": {"warn_below_ms": 5_000, "suspect": "low"},
}


def get_project_dir():
    return os.environ.get("CURSOR_PROJECT_DIR", os.getcwd())


def get_log_path():
    return os.path.join(get_project_dir(), AUDIT_FILENAME)


def check_duration_anomaly(subagent_type, duration_ms):
    """Flag tasks whose duration suggests they may be in the wrong tier."""
    if duration_ms is None:
        return None
    thresholds = DURATION_THRESHOLDS.get(subagent_type)
    if not thresholds:
        return None

    warn_above = thresholds.get("warn_above_ms")
    warn_below = thresholds.get("warn_below_ms")

    if warn_above and duration_ms > warn_above:
        return (
            f"{subagent_type} took {duration_ms}ms (>{warn_above}ms) — "
            f"might belong in {thresholds['suspect']}"
        )
    if warn_below and duration_ms < warn_below:
        return (
            f"{subagent_type} took {duration_ms}ms (<{warn_below}ms) — "
            f"might belong in {thresholds['suspect']}"
        )
    return None


def build_entry(data):
    event = data.get("hook_event_name", "unknown")
    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event": event,
        "conversation_id": data.get("conversation_id"),
        "subagent_type": data.get("subagent_type"),
        "model": data.get("model"),
    }

    if event == "subagentStart":
        prompt = data.get("prompt", "")
        entry["prompt_preview"] = prompt[:500] if len(prompt) > 500 else prompt

    elif event == "subagentStop":
        entry["status"] = data.get("status")
        entry["duration_ms"] = data.get("duration")
        result = data.get("result", "")
        entry["result_preview"] = result[:300] if len(result) > 300 else result

        flag = check_duration_anomaly(
            data.get("subagent_type"), data.get("duration")
        )
        if flag:
            entry["misroute_flag"] = flag

    return entry


def main():
    raw = sys.stdin.read()
    if not raw.strip():
        print(json.dumps({"decision": "allow"}))
        return

    data = json.loads(raw)
    entry = build_entry(data)

    log_path = get_log_path()
    os.makedirs(os.path.dirname(log_path), exist_ok=True)
    with open(log_path, "a") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    event = data.get("hook_event_name", "")
    if event == "subagentStart":
        print(json.dumps({"decision": "allow"}))
    else:
        print(json.dumps({}))


if __name__ == "__main__":
    main()
