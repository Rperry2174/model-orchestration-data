#!/usr/bin/env python3
"""
sessionStart hook — injects orchestration delegation instructions into
every conversation's system context.

This is more reliable than rules alone because additional_context is
injected at the system level and is harder for the agent to deprioritize.
"""

import json
import sys

CONTEXT = """
## ORCHESTRATION DELEGATION REQUIREMENT

You MUST delegate all actionable work to an orc_ subagent using the Task tool.
Do NOT execute code changes, git operations, refactors, or fixes yourself.

For EVERY request that involves code changes or tool execution:
1. Classify: low (1-2 files, trivial) / medium (3-8 files, multi-layer) / high (8+, architecture)
2. Delegate via the Task tool with the matching subagent_type:
   - subagent_type: "orc_low" for low-complexity
   - subagent_type: "orc_medium" for medium-complexity
   - subagent_type: "orc_high" for high-complexity
3. Return the subagent's result to the user.

This is NOT optional. Even "commit and push" must go through orc_low.
Executing work directly bypasses audit hooks and produces no tracking data.
The ONLY exception is pure questions with no code changes.
""".strip()


def main():
    raw = sys.stdin.read()
    data = json.loads(raw) if raw.strip() else {}

    output = {
        "continue": True,
        "additional_context": CONTEXT,
        "env": {
            "ORC_MAIN_CONVERSATION_ID": data.get("session_id", ""),
        },
    }
    print(json.dumps(output))


if __name__ == "__main__":
    main()
