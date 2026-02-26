#!/usr/bin/env python3
"""
preToolUse hook — blocks the main agent from using write/execute tools
directly, forcing delegation to orc_ subagents.

Allows: Read, Grep, Glob, SemanticSearch, Task (needed to classify and delegate)
Blocks: Shell, Write, StrReplace, Delete (the agent must delegate these)

Uses conversation_id comparison to distinguish the main agent from subagents.
The sessionStart hook stores the main conversation ID in an env var.
Subagents have different conversation IDs, so their tool use is allowed.
"""

import json
import os
import sys

BLOCKED_TOOLS = {"Shell", "Write", "StrReplace", "Delete", "EditNotebook"}

DENY_REASON = (
    "BLOCKED: You must delegate this work to an orc_ subagent using the Task tool. "
    "Classify the task complexity (low/medium/high) and invoke the matching subagent: "
    "orc_low, orc_medium, or orc_high. Do NOT attempt to use this tool directly."
)


def main():
    raw = sys.stdin.read()
    if not raw.strip():
        print(json.dumps({"decision": "allow"}))
        return

    data = json.loads(raw)
    tool_name = data.get("tool_name", "")

    if tool_name not in BLOCKED_TOOLS:
        print(json.dumps({"decision": "allow"}))
        return

    main_conversation_id = os.environ.get("ORC_MAIN_CONVERSATION_ID")
    current_conversation_id = data.get("conversation_id")

    if main_conversation_id and current_conversation_id != main_conversation_id:
        print(json.dumps({"decision": "allow"}))
        return

    print(json.dumps({"decision": "deny", "reason": DENY_REASON}))


if __name__ == "__main__":
    main()
