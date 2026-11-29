#!/usr/bin/env python3
"""
statusline-token-counter.py - the status line of the token counter:
reads the share of the context window at each refresh and keeps it
per session (projects/token-counter/40-solution-design.md, SOL.0010,
SOL.0200).

WHAT IT DOES
    Claude Code runs this script at each refresh of the status line and
    hands it a JSON on stdin. It reads context_window.used_percentage
    and context_window.context_window_size, writes them to the session
    file tmp/token-counter/<session_id>.json under the engine root, and
    prints the level with the share and the window size while display
    is on. A status line of your own, kept inside this script's own
    command as --own when you switched the counter on, is run with the
    same input and printed first, without the terminal's control
    sequences but colours, the counter's part after it; while display
    is hidden it stands alone. A missing or broken input is met with
    silence: nothing written, an empty line, never a failure. The
    counting and the session file are forge_counter.py's, the running
    of your own status line forge_counter_wrap.py's.

THE MANUAL
    Switching on and off. The counter is personal: it runs only for a
    user who switches it on, in their own .claude/settings.local.json,
    never in the shared .claude/settings.json. In Claude Code type

        ! python scripts/forge-counter.py on

    or ask Claude to switch the counter on; `off` switches it off. A
    status line of your own is kept: the counter shows it with its own
    part after it. Nothing else in your settings is touched
    (scripts/forge-counter.py says what the switch does).

    Switch the counter off before you move to a branch or a commit of
    the engine without it. Forgotten, no prompt is blocked, but the
    status line stays empty, your own included, until you come back.

    The forge's own status line (scripts/forge-statusline.py) is
    kept like any line of your own: switch it on before the counter
    and both are shown. Switched on after it, it takes the counter's
    place; run `on` again and both are shown.

    The levels. roomy up to half of the context window; over half
    above half; compacted from the first compaction; compacted twice
    from the second. Each is announced to you once, on entering it;
    Claude sees none of it. At the first compaction, start a new
    conversation: what follows costs more and Claude remembers less of
    what came before. The line reads, for instance,
        counter: compacted · 7% of 1M context window full

    The commands. A prompt that is exactly one of these is taken by
    the counter and never reaches Claude:
        counter show    the level in the status line, for every
                        session of this clone until you hide it
        counter hide    the level out of the status line (the default)
        counter reset   counting starts again from the next figures;
                        the compactions and the levels announced stay
    They work only with the counter switched on; without it such a
    prompt reaches Claude as plain text.

    The limitation. The share is measured against the model's full
    window and lags /context by one response. With an auto-compact
    window of your own set, the over half level comes late.

WHAT IT NEEDS
    Python 3.8 or newer on PATH as `python`; Claude Code 2.1.6 or
    later, where used_percentage appeared.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import forge_counter_wrap  # noqa: E402


def main():
    try:
        raw = sys.stdin.buffer.read()
    except OSError:
        raw = b""
    try:
        out = forge_counter_wrap.wrapped_line(raw, forge_counter_wrap.own_from_argv(sys.argv[1:]))
    except Exception:   # the counter never fails the session (SOL.0080)
        out = ""
    # The line carries a middle dot; written as UTF-8 bytes whatever the
    # system's code page, which on Windows is not UTF-8.
    sys.stdout.buffer.write((out + "\n").encode("utf-8"))
    sys.stdout.flush()


if __name__ == "__main__":
    main()
