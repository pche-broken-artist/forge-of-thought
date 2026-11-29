#!/usr/bin/env python3
"""
hook-token-counter.py - the hook of the token counter, for two events
told apart by hook_event_name
(projects/token-counter/40-solution-design.md, SOL.0030, SOL.0040,
SOL.0080, SOL.0090).

WHAT IT DOES
    PostCompact: raises the count of compactions in the session file
    and marks the share to be recorded at the next refresh of the
    status line. Prints nothing; PostCompact discards a systemMessage.

    UserPromptSubmit: a prompt that is exactly `counter show`,
    `counter hide` or `counter reset` is carried out and blocked; the
    block's reason is shown to the user and not added to Claude's
    context. Any other prompt passes unchanged; when a level above the
    last announced is reached, it is shown to the user once as a
    systemMessage, and when the status line has not refreshed the
    session file through three prompts, a warning is shown once.

    It prints only JSON or nothing: plain text on the standard output
    of a UserPromptSubmit hook would reach Claude. A missing or broken
    input is met with silence; it never fails the session. The logic
    and the session file are forge_counter.py's.

THE MANUAL
    How to switch the counter on and off, the levels, the commands and
    the limitation: the docstring of scripts/statusline-token-counter.py.

WHAT IT NEEDS
    Python 3.8 or newer on PATH as `python`.
"""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import forge_counter  # noqa: E402


def main():
    try:
        data = json.loads(sys.stdin.read())
    except (OSError, UnicodeDecodeError, ValueError):
        return
    if not isinstance(data, dict):
        return
    event = data.get("hook_event_name")
    if event == "PostCompact":
        forge_counter.compacted(data)
    elif event == "UserPromptSubmit":
        out = forge_counter.prompt(data)
        if out:
            print(json.dumps(out))


if __name__ == "__main__":
    main()
