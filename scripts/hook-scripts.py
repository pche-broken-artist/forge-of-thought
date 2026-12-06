#!/usr/bin/env python3
"""
hook-scripts.py - PreToolUse hook of the engine on the Bash and the
PowerShell tool: the scripts that run without asking are the ones git
has as committed.

SYNOPSIS
    python scripts/hook-scripts.py            # as a hook: the tool's JSON on stdin

WHAT IT DOES
    Writes: nothing.

    The shared settings let `python scripts/*` run without a prompt
    (.claude/settings.json), so that a release and every other command
    of the forge run through. That rule trusts whatever lies in
    scripts/, and Claude can write there. Claude Code runs this script
    before every Bash and every PowerShell command Claude sends; it
    finds every call of python whose script is given as `scripts/...`,
    the form the rule lets through, and puts the command to the
    principal (ask) where the script
      - resolves to a place outside the engine's scripts/ folder
        (`scripts/../tmp/x.py`, or `scripts/x.py` run from another
        folder than the engine's root), or
      - is not in git as committed: a file git does not track, or one
        that differs from the last commit, staged or not. Committed
        content has been seen; a new or a changed script has not.
    Anything else is left to the harness: the hook prints nothing. A
    command it cannot read and that names scripts/ is asked as well.
    The cost is known: a script being changed is asked at every run
    until it is saved.

    It reads git (ls-files, diff) in the engine and writes nothing. Its
    cases are tests/test_hook_scripts.py, run with the suite.

WHAT IT NEEDS
    Python 3.8 or newer on PATH as `python`; git on PATH.

EXAMPLES
    echo '{"tool_name": "Bash", "tool_input": {"command": "python scripts/forge-status.py"}, "cwd": "."}' | python scripts/hook-scripts.py
"""
import json
import re
import shlex
import subprocess
import sys
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent
PYTHONS = {"python", "python3", "py"}
SEPARATORS = set(";|&()")
VALUED = {"-X", "-W", "-Q"}          # options of python that take the next word
STOPPING = {"-c", "-m", "-"}         # no script file follows


def words(command):
    """The words of a command, separators as words of their own; None
    where the command cannot be read."""
    try:
        lex = shlex.shlex(command, posix=True, punctuation_chars=";|&()")
        lex.whitespace_split = True
        return list(lex)
    except ValueError:
        return None


def is_python(word):
    name = re.split(r"[/\\]", word)[-1].lower()
    if name.endswith(".exe"):
        name = name[:-4]
    return name in PYTHONS


def scripts_called(command):
    """Every script given as scripts/... to a python of the command;
    None where the command cannot be read."""
    ws = words(command)
    if ws is None:
        return None
    found = []
    i = 0
    while i < len(ws):
        if not is_python(ws[i]):
            i += 1
            continue
        i += 1
        while i < len(ws) and not set(ws[i]) <= SEPARATORS:
            w = ws[i]
            if w in STOPPING:
                break
            if w in VALUED:
                i += 2
                continue
            if w.startswith("-"):
                i += 1
                continue
            if re.match(r"^(\./)?scripts[/\\]", w.replace("\\", "/")):
                found.append(w)
            break
        i += 1
    return found


def committed(path, engine):
    """True where git tracks `path` and it is as the last commit has it."""
    rel = path.relative_to(engine).as_posix()
    tracked = subprocess.run(["git", "ls-files", "--error-unmatch", "--", rel], cwd=str(engine),
                             capture_output=True)
    if tracked.returncode != 0:
        return False
    same = subprocess.run(["git", "diff", "--quiet", "HEAD", "--", rel], cwd=str(engine),
                          capture_output=True)
    return same.returncode == 0


def judge(command, cwd, engine=ENGINE, known=committed, tool="Bash"):
    """(verdict, reason): 'ask' with the reasons, or (None, ''). In
    PowerShell a backslash is a separator of a path, not an escape."""
    called = scripts_called(command.replace("\\", "/") if tool == "PowerShell" else command)
    if called is None:
        if re.search(r"scripts[/\\]", command):
            return "ask", "the command cannot be read and names scripts/: what it runs is not known"
        return None, ""
    folder = (engine / "scripts").resolve()
    reasons = []
    for given in called:
        path = (Path(cwd) / given).resolve()
        if path.parent != folder:
            reasons.append(f"`{given}` is not a script of the engine's scripts/ folder")
        elif not known(path, engine):
            reasons.append(f"`{given}` is not in git as committed (new or changed): its content has not been seen")
    if reasons:
        return "ask", "; ".join(reasons)
    return None, ""


def main(argv):
    data = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        hook = json.loads(data) if data.strip() else {}
    except json.JSONDecodeError:
        return 0
    if hook.get("tool_name") not in ("Bash", "PowerShell"):
        return 0
    command = (hook.get("tool_input") or {}).get("command") or ""
    verdict, reason = judge(command, hook.get("cwd") or ".", tool=hook["tool_name"])
    if verdict is None:
        return 0
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": verdict,
        "permissionDecisionReason": reason}}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
