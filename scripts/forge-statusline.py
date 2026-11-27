#!/usr/bin/env python3
"""
forge-statusline.py - the status line of the token counter: reads the
share of the context window at each refresh and keeps it per session
(projects/token-counter/40-solution-design.md, SOL.0010).

WHAT IT DOES
    Claude Code runs this script at each refresh of the status line and
    hands it a JSON on stdin. It reads context_window.used_percentage
    and context_window.context_window_size, writes them to the session
    file tmp/token-counter/<session_id>.json under the engine root, and
    prints the level with the share and the window size while display
    is on, an empty line otherwise. A missing or broken input is met
    with silence: nothing written, an empty line, never a failure.
    The logic and the session file are forge_counter.py's.

THE MANUAL
    Switching on and off. The counter is personal: it runs only for a
    user who registers it in their own .claude/settings.local.json,
    never in the shared .claude/settings.json. To switch it on, add:

        "statusLine": {
          "type": "command",
          "command": "python",
          "args": ["${CLAUDE_PROJECT_DIR}/scripts/forge-statusline.py"]
        },
        "hooks": {
          "UserPromptSubmit": [{"hooks": [{"type": "command",
            "command": "python",
            "args": ["${CLAUDE_PROJECT_DIR}/scripts/hook-token-counter.py"]}]}],
          "PostCompact": [{"hooks": [{"type": "command",
            "command": "python",
            "args": ["${CLAUDE_PROJECT_DIR}/scripts/hook-token-counter.py"]}]}]
        }

    To switch it off, remove those entries. A statusLine already set
    there is replaced: Claude Code shows one status line.

    The levels. least up to half of the context window; little above
    half; a lot from the first compaction; most from the second. Each
    is announced to you once, on entering it; Claude sees none of it.
    At the first compaction, start a new conversation: what follows
    costs more and Claude remembers less of what came before.

    The commands. A prompt that is exactly one of these is taken by
    the counter and never reaches Claude:
        counter show    the level in the status line
        counter hide    the status line empty (the default)
        counter reset   counting starts again from the next figures
    They work only with the counter switched on; without it such a
    prompt reaches Claude as plain text.

    The limitation. The share is measured against the model's full
    window and lags /context by one response. With an auto-compact
    window of your own set, the little level comes late.

WHAT IT NEEDS
    Python 3.8 or newer on PATH as `python`; Claude Code 2.1.6 or
    later, where used_percentage appeared.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import forge_counter  # noqa: E402


def main():
    try:
        text = sys.stdin.read()
    except (OSError, UnicodeDecodeError):
        text = ""
    print(forge_counter.statusline(text))


if __name__ == "__main__":
    main()
