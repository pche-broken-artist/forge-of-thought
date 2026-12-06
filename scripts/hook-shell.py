#!/usr/bin/env python3
"""
hook-shell.py - PreToolUse hook of the engine on the Bash and the
PowerShell tool: a shell runs a script of the forge or reads git, and
never reads, searches or writes a file (POS.2220, THR.0400).

SYNOPSIS
    python scripts/hook-shell.py            # as a hook: the tool's JSON on stdin

WHAT IT DOES
    Writes: nothing.

    Claude Code runs this script before every Bash and every
    PowerShell command Claude sends (configured in
    .claude/settings.json). It splits the command into its simple
    commands (forge_shell.split_parts) and judges each one:
      - a script of the forge, `python scripts/<name>.py`, a call of
        git, `cd` to one folder and the tests, `python -m pytest`:
        nothing is said, and the part is left to the harness and to
        the two hooks beside this one, hook-scripts.py for a script
        and hook-git.py for git;
      - `rm`, `rmdir`, `mv`, `cp` and `mkdir`: ask, since no tool of
        the harness removes, moves or copies a file, so that the
        principal sees the command and it runs on his yes;
      - `python tmp/<name>.py`, a file directly in the working
        folder: ask, since the drawing code of a recipe's png is
        written there and run by the session (SOL.0940);
      - everything else: deny. A program that reads, lists or
        searches a file, or cuts or filters an output behind a pipe;
        one that writes a file; inline code given to an interpreter;
        `pandoc`, `markitdown`, `gh` and `claude`, which the forge's
        scripts wrap; and any program the hook does not know.
    Denied whatever the program are a redirection to or from a file,
    a heredoc and a command substitution, `$( )` or backticks.
    `2>&1` and a redirection to /dev/null stay. A command that cannot
    be read is denied.

    The reason of a deny names the rule and where to go instead: Read
    for a file, Grep and Glob for a search or a listing, Write and
    Edit for a write, the script of the forge that wraps a program,
    and for what none of them does, the principal, who may run a
    command of his own from the prompt.

    The hook never answers allow: it says nothing, asks or denies, so
    that what the other two hooks answer for a script and for git
    stands. It answers deny where any part is refused, ask where none
    is refused and one is asked, and nothing otherwise. It reads no
    file. The hook is for Claude's tools alone; what the principal
    runs himself is his. Its cases, every command with the verdict
    expected of it, are tests/test_hook_shell.py.

WHAT IT NEEDS
    Python 3.8 or newer on PATH as `python`. `forge_shell.py` beside
    it.

EXAMPLES
    echo '{"tool_name": "Bash", "tool_input": {"command": "cat CLAUDE.md"}}' | python scripts/hook-shell.py
"""
import json
import re
import sys

from forge_shell import SUBSTITUTED, split_parts

RULE = ("a shell runs a script of the forge or reads git, and never reads, searches or writes"
        " a file (CLAUDE.md, prime directive 10; POS.2220)")
ELSE = ("it is not a script of the forge: if nothing of the forge does this, say what is needed"
        " to the principal, who may run it himself from the prompt")

PYTHONS = {"python", "python3", "py"}
PYTHON_VALUED = {"-X", "-W", "-Q"}   # options of python that take the next word
ASKED = {"rm", "rmdir", "mv", "cp", "mkdir"}

READ = "read the file with Read; an output is taken whole, a long one the harness keeps in a file for Read"
FIND = "search with Grep and list with Glob"
WRITE = "write the file with Write or Edit"
INSTEAD = {}
for _names, _where in (
    ("cat head tail less more type wc nl od xxd strings sort uniq cut tr diff cmp stat file"
     " get-content gc select-object measure-object", READ),
    ("grep egrep fgrep rg ag find fd ls dir tree findstr select-string sls get-childitem gci"
     " test-path where which", FIND),
    ("sed awk gawk perl tee echo printf touch dd truncate set-content out-file add-content"
     " new-item write-output", WRITE),
    ("pandoc markitdown", "convert with python scripts/doc2md.py (/ingest) or python scripts/md2docx.py"
                          " and python scripts/md2pptx.py (/render, /publish)"),
    ("gh", "GitHub is read with python scripts/forge-github.py, python scripts/forge-status.py --remote"
           " and python scripts/forge-ci.py"),
    ("claude", "the headless run is python scripts/md2docx.py's and python scripts/md2pptx.py's (/publish)"),
):
    for _n in _names.split():
        INSTEAD[_n] = _where

HARMLESS = re.compile(r"\d*>&\d+|&>\s*/dev/null|\d*>\s*/dev/null")


def shell_marks(command, tool="Bash"):
    """What the command carries outside its quotes that no program
    name shows: 'substitution', 'heredoc', 'redirection'."""
    found, quote, i = set(), None, 0
    while i < len(command):
        ch, two = command[i], command[i:i + 2]
        if tool == "Bash" and ch == "\\" and quote != "'":
            i += 2
            continue
        if quote is None and ch in "'\"":
            quote = ch
        elif quote == ch:
            quote = None
        elif quote != "'" and (two == "$(" or (ch == "`" and tool == "Bash")):
            found.add("substitution")
        elif quote is None and two == "<<":
            found.add("heredoc")
            i += 1
        elif quote is None and ch in "<>":
            found.add("redirection")
        i += 1
    return found


MARKS = {
    "substitution": "a command substitution runs a command inside another; a long text goes to a script"
                    " in a file of tmp/ written with Write (--reason-file, --was-file, -F)",
    "heredoc": "a heredoc writes or feeds a text from the shell; " + WRITE,
    "redirection": "a redirection reads or writes a file from the shell; " + WRITE + ", " + READ,
}


def name_of(word):
    name = re.split(r"[/\\]", word)[-1].lower()
    return name[:-4] if name.endswith(".exe") else name


def judge_python(rest):
    """(verdict, reason) for the words after a python."""
    i = 0
    while i < len(rest):
        w = rest[i]
        if w == "-m":
            if rest[i + 1:i + 2] == ["pytest"]:
                return None, ""
            return "deny", f"python -m {' '.join(rest[i + 1:i + 2])}: {ELSE}"
        if w in ("-c", "-"):
            return "deny", "inline code given to python reads and writes files unseen; " + WRITE + ", " + READ
        if w in PYTHON_VALUED:
            i += 2
            continue
        if w.startswith("-"):
            i += 1
            continue
        if re.match(r"^(\./)?scripts/[^/]+\.py$", w.replace("\\", "/")):
            return None, ""
        if re.match(r"^(\./)?tmp/[^/]+\.py$", w.replace("\\", "/")):
            return "ask", (f"`{w}` is code written into the working folder, the drawing code of a"
                           " recipe's png among it (SOL.0940): it runs on the principal's yes")
        return "deny", (f"`{w}` is not given as scripts/<name>.py: a script of the forge runs from the"
                        " engine's root as python scripts/<name>.py; " + ELSE)
    return "deny", "python alone waits for code on its input; " + ELSE


def judge_part(part):
    """(verdict, reason) for one simple command; verdict None | 'ask' | 'deny'."""
    k = 0
    while k < len(part) and re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", part[k]):
        k += 1
    if k >= len(part):
        return "deny", "a variable set alone runs nothing of the forge; " + ELSE
    head, rest = part[k], part[k + 1:]
    if head == SUBSTITUTED:
        return "deny", MARKS["substitution"]
    name = name_of(head)
    if name in PYTHONS:
        return judge_python(rest)
    if name == "git":
        return None, ""
    if name == "cd":
        if len(rest) <= 1:
            return None, ""
        return "deny", "cd takes one folder; " + ELSE
    if name in ASKED:
        return "ask", (f"`{name}` removes, moves, copies or makes a file or a folder, which no tool of"
                       " the harness does: it runs on the principal's yes")
    if name in INSTEAD:
        return "deny", f"`{name}`: {INSTEAD[name]}"
    return "deny", f"`{name}`: {ELSE}"


def judge(command, tool="Bash"):
    """(verdict, reason) for a whole command; verdict None | 'ask' | 'deny'."""
    if not command.strip():
        return None, ""
    text = HARMLESS.sub(" ", command)
    marks = shell_marks(text, tool)
    denied = [MARKS[m] for m in ("substitution", "heredoc", "redirection") if m in marks]
    parts = split_parts(text.replace("\\", "/") if tool == "PowerShell" else text)
    if parts is None:
        return "deny", f"the command cannot be read; {RULE}"
    asked = []
    for part in parts:
        if not part or part[0] == SUBSTITUTED:
            continue  # said once, by its mark
        words = [t for t in part if not re.match(r"^\d*[<>]", t)]  # a redirection is said by its mark
        if not words:
            continue
        verdict, reason = judge_part(words)
        if verdict == "deny" and reason not in denied:
            denied.append(reason)
        elif verdict == "ask" and reason not in asked:
            asked.append(reason)
    if denied:
        return "deny", "; ".join(denied) + f". The rule: {RULE}"
    if asked:
        return "ask", "; ".join(asked)
    return None, ""


def main(argv):
    data = sys.stdin.buffer.read().decode("utf-8", errors="replace")
    try:
        hook = json.loads(data) if data.strip() else {}
    except json.JSONDecodeError:
        return 0
    tool = hook.get("tool_name")
    if tool not in ("Bash", "PowerShell"):
        return 0
    command = (hook.get("tool_input") or {}).get("command") or ""
    verdict, reason = judge(command, tool)
    if verdict is None:
        return 0
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse",
        "permissionDecision": verdict,
        "permissionDecisionReason": reason}}))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
