#!/usr/bin/env python3
"""
forge-counter.py - switch the token counter on or off for yourself
(projects/token-counter/40-solution-design.md, SOL.0060, SOL.0170,
SOL.0190).

WHAT IT DOES
    on   registers the counter in your own .claude/settings.local.json
         at the engine root: its status line and its hook for
         UserPromptSubmit and PostCompact. A status line of your own
         is kept beside the counter's, inside the counter's own
         command, never lost and never in a file. Everything else in
         the file stays as it is; a backup of the file as it was is
         kept in tmp/token-counter/. A file that is not valid JSON is
         refused and left untouched. Run twice, it changes nothing.
         Each entry runs its script through a guard that ends
         silently where the script is missing, as on a branch of the
         engine without the counter; run over an earlier registration
         without the guard, `on` brings it to the guarded form.
    off  takes the counter's entries out again and brings your own
         status line back; everything else, including what you changed
         meanwhile, stays as it is.
    It says only on or off, never a figure. The logic is
    forge_counter_switch.py's; the manual of the counter is the
    docstring of scripts/statusline-token-counter.py.

USAGE
    python scripts/forge-counter.py on
    python scripts/forge-counter.py off
    In Claude Code type it after `!`, or ask Claude to switch the
    counter on: Claude runs this script on your word.

WHAT IT NEEDS
    Python 3.8 or newer on PATH as `python`.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import forge_counter_switch  # noqa: E402


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1].strip())
    ap.add_argument("action", choices=["on", "off"])
    ap.add_argument("--settings", type=Path, default=None,
                    help="the settings file (default: .claude/settings.local.json at the engine root)")
    args = ap.parse_args(argv)
    switch = (forge_counter_switch.switch_on if args.action == "on"
              else forge_counter_switch.switch_off)
    ok, message = switch(args.settings)
    print(message)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
