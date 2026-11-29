"""
forge_counter_wrap.py - the token counter's wrapper: runs the user's
own status line beside the counter's part. Imported by
statusline-token-counter.py and, for the form of --own, by
forge_counter_switch.py. Not a command
(projects/token-counter/40-solution-design.md, SOL.0150, SOL.0170,
SOL.0180).

THE USER'S OWN STATUS LINE (SOL.0170)
    Claude Code runs one status-line command, the counter's. A status
    line the user had before `on` is kept inside the counter's own
    command, as `--own "<base64>"`: the user's statusLine entry as
    JSON, encoded so that no shell reads into it. It is never read
    from a file: a file that something else could write would become a
    command run at every refresh (POS.0120). encode_own and decode_own
    are the one form of it.

RUNNING IT
    At each refresh the user's command gets the same JSON on its stdin,
    written once, and its output is printed with the counter's part
    after it on its last line, after " | ". It is run the way Claude
    Code runs it: on Windows through Git Bash where it is installed
    (CLAUDE_CODE_GIT_BASH_PATH, or the bash.exe beside git), otherwise
    through PowerShell; elsewhere through bash, or sh. Its output goes
    to a file, never a pipe, and after USER_TIMEOUT seconds the counter
    stops waiting and ends the command with the processes it started,
    so that nothing it leaves behind can hold the line or act later. A
    command that does not finish in time, fails or prints nothing
    leaves the counter's part alone; while display is hidden, the
    user's output stands alone. FORGE_COUNTER_WRAPPED in the command's
    environment keeps a command that calls the counter again from
    running itself in a loop. GIT_OPTIONAL_LOCKS=0 in the same
    environment keeps a git the command starts from taking an optional
    lock, such as the refresh of the index by git status, which ending
    the command in time would leave behind.

WHAT IS PRINTED (SOL.0180)
    The user's output without the control sequences of the terminal,
    which could write to the clipboard, change the window's title or
    move the cursor: only those that set a colour stay (ESC [ ... m).
    Every other escape sequence and every other control character but
    the line ending and the tab is removed.
"""

import base64
import binascii
import json
import os
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

import forge_counter

USER_TIMEOUT = 1.0          # seconds the user's own status line may take
SEPARATOR = " | "           # between the user's output and the counter's part
WRAPPED = "FORGE_COUNTER_WRAPPED"
OWN_FLAG = "--own"


# --- the form of --own ----------------------------------------------

def encode_own(entry):
    """The user's statusLine entry as the value of --own."""
    raw = json.dumps(entry, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    return base64.b64encode(raw).decode("ascii")


def decode_own(value):
    """The user's statusLine entry from the value of --own, or None
    when it is missing or not what encode_own makes."""
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9+/]+={0,2}", value):
        return None
    try:
        entry = json.loads(base64.b64decode(value, validate=True).decode("utf-8"))
    except (binascii.Error, ValueError):
        return None
    return entry if isinstance(entry, dict) else None


def own_from_argv(argv):
    """The value of --own among the status line's arguments, or None."""
    for index, arg in enumerate(argv):
        if arg == OWN_FLAG and index + 1 < len(argv):
            return argv[index + 1]
    return None


# --- the control sequences of the terminal (SOL.0180) ----------------

_STRING_SEQUENCE = re.compile(
    r"(?:\x1b[\]PX^_]|[\x90\x98\x9d\x9e\x9f])"     # OSC, DCS, SOS, PM, APC
    r".*?(?:\x07|\x1b\\|\x9c|\Z)", re.DOTALL)       # up to its end, or the end
_CSI = re.compile(r"(?:\x1b\[|\x9b)([0-?]*)([ -/]*)([@-~])")
_ESCAPE = re.compile(r"\x1b[ -/]*[0-~]?")
_CONTROL = re.compile(r"[\x00-\x08\x0b-\x1f\x7f-\x9f]")


def _keep_colour(match):
    params, middle, final = match.groups()
    if final == "m" and not middle and re.fullmatch(r"[0-9;:]*", params):
        return "\x1b[" + params + "m"
    return ""


def clean(text):
    """The text without the terminal's control sequences but colours."""
    text = _STRING_SEQUENCE.sub("", text)
    text = _CSI.sub(_keep_colour, text)
    kept = []
    for part in re.split(r"(\x1b\[[0-9;:]*m)", text):
        if part.startswith("\x1b["):
            kept.append(part)
        else:
            kept.append(_CONTROL.sub("", _ESCAPE.sub("", part)))
    return "".join(kept)


# --- running the user's command (SOL.0170) --------------------------

def _git_bash():
    """Git Bash on Windows, as Claude Code finds it: the path the user
    set, or the bash.exe of the Git that is on PATH; None without it."""
    named = os.environ.get("CLAUDE_CODE_GIT_BASH_PATH")
    if named and Path(named).is_file():
        return named
    git = shutil.which("git")
    if not git:
        return None
    # git.exe lies in Git\cmd, Git\bin or Git\mingw64\bin, depending on
    # the PATH it was found by; bash.exe in Git\bin or Git\usr\bin.
    for root in list(Path(git).resolve().parents)[:3]:
        for candidate in (root / "bin" / "bash.exe", root / "usr" / "bin" / "bash.exe"):
            if candidate.is_file():
                return str(candidate)
    return None


def shell_for(command):
    """The argument list that runs a status-line command as Claude Code
    runs it."""
    if os.name == "nt":
        bash = _git_bash()
        if bash:
            return [bash, "-c", command]
        return ["powershell", "-NoProfile", "-Command", command]
    return [shutil.which("bash") or "/bin/sh", "-c", command]


def _end(process):
    """End a command with the processes it started."""
    try:
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)],
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=5)
        else:
            os.killpg(process.pid, 9)
    except (OSError, subprocess.SubprocessError):
        pass
    try:
        process.kill()
    except OSError:
        pass


def run_own(entry, stdin_bytes, timeout=None):
    """Run the user's own status line with the counter's stdin; its
    output, or "" when it does not finish in time, fails or prints
    nothing."""
    command = entry.get("command") if isinstance(entry, dict) else None
    if not isinstance(command, str) or not command.strip():
        return ""
    env = dict(os.environ)
    env[WRAPPED] = "1"
    env["GIT_OPTIONAL_LOCKS"] = "0"
    kwargs = {"env": env}
    if os.name == "nt":
        kwargs["creationflags"] = getattr(subprocess, "CREATE_NO_WINDOW", 0)
    else:
        kwargs["start_new_session"] = True
    try:
        with tempfile.TemporaryFile() as stdin, tempfile.TemporaryFile() as stdout:
            stdin.write(stdin_bytes)
            stdin.seek(0)
            process = subprocess.Popen(shell_for(command), stdin=stdin, stdout=stdout,
                                       stderr=subprocess.DEVNULL, **kwargs)
            try:
                code = process.wait(timeout=USER_TIMEOUT if timeout is None else timeout)
            except subprocess.TimeoutExpired:
                _end(process)
                return ""
            if code != 0:
                return ""
            stdout.seek(0)
            out = stdout.read().decode("utf-8", errors="replace")
    except (OSError, ValueError, subprocess.SubprocessError):
        return ""
    return out.rstrip("\r\n")


def wrapped_line(stdin_bytes, own=None, store=None):
    """The whole status line: the user's own output, if --own carries
    one, with the counter's part after it on its last line (SOL.0010,
    SOL.0170)."""
    try:
        text = stdin_bytes.decode("utf-8")
    except UnicodeDecodeError:
        text = ""
    counter = forge_counter.statusline(text, store)
    entry = decode_own(own)
    out = ""
    if entry is not None and not os.environ.get(WRAPPED):
        out = clean(run_own(entry, stdin_bytes)).rstrip("\r\n")
    if out and counter:
        return out + SEPARATOR + counter
    return out or counter
