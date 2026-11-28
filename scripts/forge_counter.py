"""
forge_counter.py - what the token counter's two scripts share
(forge-statusline.py, hook-token-counter.py): the session file, the
table of milestones and the logic of each event. Not a command
(projects/token-counter/40-solution-design.md, SOL.0010 to SOL.0090).

THE SESSION FILE (SOL.0020)
    One JSON file per session, tmp/token-counter/<session_id>.json
    under the engine root, never in git (tmp/ keeps no contents). It
    holds the latest share of the context window and the window size,
    as the status line last read them; the last level announced; the
    count of compactions and the share recorded after each; the
    prompts since the status line last refreshed the file and whether
    the warning about that was given.

THE DISPLAY FILE (SOL.0020, SOL.0090)
    One file for every session of the clone,
    tmp/token-counter/display.json: whether the level is displayed,
    the user's choice by `counter show` and `counter hide`, so that it
    outlasts /clear. No file, or a broken one, reads as hidden; the
    next show or hide writes it whole again. A reset leaves it.

THE MILESTONES (SOL.0050, the one table)
    roomy            from the start of the session up to 50 per cent
    over half        above 50 per cent, until the first compaction
    compacted        from the first compaction
    compacted twice  from the second compaction
    After the first compaction the share no longer sets the level; the
    compactions alone do. A level is announced once, on entering its
    band; when one step enters several, only the highest is announced;
    never downwards.

THE FUNCTIONS
    statusline(text, store)  the status line's refresh: the text of
                             the JSON on stdin; returns the line to
                             print
    prompt(data, store)      UserPromptSubmit: returns the JSON object
                             to print, or None for silence
    compacted(data, store)   PostCompact: counts the compaction
    Every one of them is silent on a missing or broken input and never
    raises (SOL.0080).
    switch_on(settings, ...)   the registration written into the
    switch_off(settings, ...)  user's settings file and taken out of it
                               (SOL.0060); each returns (ok, message)

THE SWITCH (SOL.0060, SOL.0170)
    The settings file is the user's own .claude/settings.local.json,
    which holds whatever else the user set there; the switch touches
    only the counter's three entries: the status line and one hook
    group under UserPromptSubmit and PostCompact, each recognised by
    its exact command, never by a name. `on` keeps a backup of the
    file as it was and the user's own status line in a file of the
    counter's, tmp/token-counter/previous-statusline.json, never
    inside statusLine; a file that is not valid JSON is refused and
    left as it is; a second `on` changes nothing. `off` takes the
    counter's entries out, restores the user's own status line where
    the status line is still the counter's, and leaves every other
    entry as it is, a status line the user set meanwhile included.
    The file is written in its own style: its indentation, line
    endings, final line ending and byte-order mark. When nothing else
    changed between `on` and `off`, `off` writes the backup back byte
    for byte, and a file that did not exist before `on` is removed.

THE WRAPPER (SOL.0170)
    Claude Code runs one status-line command, the counter's. The user's
    own, saved by `on`, is run by the counter at each refresh with the
    same JSON on its stdin, written once, and its output printed with
    the counter's part after it on its last line, after " | ". It is
    run the way Claude Code runs it: on Windows through Git Bash where
    it is installed (CLAUDE_CODE_GIT_BASH_PATH, or the bash.exe beside
    git), otherwise through PowerShell; elsewhere through bash, or sh.
    Its output goes to a file, never a pipe, and after USER_TIMEOUT
    seconds the counter stops waiting and ends the command with the
    processes it started, so that nothing it leaves behind can hold
    the line. A command that does not finish in time, fails or prints
    nothing leaves the counter's part alone; while display is hidden,
    the user's output stands alone. The counter always exits with 0.
    FORGE_COUNTER_WRAPPED in the command's environment keeps a command
    that calls the counter again from running itself in a loop.

THE LOCK
    The status line and the hook's two events each read the whole
    file, change their own fields and write it whole; two of them
    meeting would lose the change of the first, a compaction among
    them. So each holds <session_id>.json.lock while it reads and
    writes: created exclusively, waited for briefly when another holds
    it, taken over when older than LOCK_STALE seconds (a holder that
    died), and given up after LOCK_WAIT seconds, so that the counter
    never delays the session; standard library only, on every system.
    On Windows a lock its holder has just removed may still be in
    deletion for a moment, and creating it again is refused as a
    permission error: that is a lock still held, waited for like one
    that exists, never a reason to go on without it. A replace that
    Windows refuses while another process holds the file is tried
    again (_write_bytes).
"""

import contextlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent
STORE = ENGINE / "tmp" / "token-counter"

LEVELS = ["roomy", "over half", "compacted", "compacted twice"]
DISPLAY_FILE = "display.json"
ANSWER = "Context window counter: "   # the head of every answer to a command (SOL.0090)
LITTLE_ABOVE = 50.0          # per cent of the window (SOL.0050)
PROMPTS_BEFORE_WARNING = 3   # prompts without a refresh (SOL.0080)

COMMANDS = ("show", "hide", "reset")

LOCK_WAIT = 1.0      # seconds a writer waits for the lock
LOCK_STALE = 5.0     # seconds after which a lock is taken over
REPLACE_RETRY = 0.5  # seconds a replace refused by Windows is tried again


@contextlib.contextmanager
def _locked(path):
    """Hold the lock of a session file while the block runs; after
    LOCK_WAIT the block runs without it rather than delay the session."""
    lock = path.with_name(path.name + ".lock")
    lock.parent.mkdir(parents=True, exist_ok=True)
    held = False
    deadline = time.monotonic() + LOCK_WAIT
    while True:
        try:
            os.close(os.open(str(lock), os.O_CREAT | os.O_EXCL | os.O_WRONLY))
            held = True
            break
        except PermissionError:
            # Windows: the lock just removed by its holder is still being
            # deleted; it is taken, so wait as for one that exists.
            pass
        except FileExistsError:
            try:
                if time.time() - lock.stat().st_mtime > LOCK_STALE:
                    lock.unlink()
                    continue
            except OSError:
                pass
        except OSError:
            break
        if time.monotonic() >= deadline:
            break
        time.sleep(0.01)
    try:
        yield
    finally:
        if held:
            try:
                lock.unlink()
            except OSError:
                pass


def _empty():
    return {
        "used": None,
        "size": None,
        "announced": 0,
        "compactions": 0,
        "baselines": [],
        "baseline_pending": False,
        "prompts_since_refresh": 0,
        "warned": False,
    }


def _path(session_id, store):
    """The session file of session_id, or None for an id unfit for a
    file name or one that would be the display file."""
    if not isinstance(session_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", session_id):
        return None
    path = Path(store) / f"{session_id}.json"
    if path.name == DISPLAY_FILE:
        return None
    return path


def _display_path(store):
    return Path(store) / DISPLAY_FILE


def displayed(store):
    """Whether the level is displayed: the display file's word, hidden
    when there is no file or it cannot be read (SOL.0090)."""
    try:
        data = json.loads(_display_path(store).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return isinstance(data, dict) and data.get("display") is True


def _display_whole(store):
    """Whether the display file reads as the counter wrote it."""
    try:
        data = json.loads(_display_path(store).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return False
    return isinstance(data, dict) and isinstance(data.get("display"), bool)


def _set_display(store, wanted):
    """Write the display file whole, under its own lock."""
    path = _display_path(store)
    with _locked(path):
        _write(path, {"display": bool(wanted)})


def _read(path):
    """The session file's state, or None when there is none or it is
    unreadable."""
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(state, dict):
        return None
    state.pop("display", None)   # display lives in the display file since 0.6
    full = _empty()
    full.update(state)
    return full


def _write_bytes(path, raw):
    """Write a file whole, through a file beside it and a replace, so
    that a reader never sees half of it. The file beside it is the
    writer's own (process and thread in its name), so that two writers
    never meet on one name. Windows refuses a replace while another
    process, an antivirus or the indexer, holds the file for a moment
    (WinError 32 or 5); the replace is tried again for up to
    REPLACE_RETRY seconds before the error is let through (SOL.0160)."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(f"{path.name}.{os.getpid()}-{threading.get_ident()}.tmp")
    temp.write_bytes(raw)
    deadline = time.monotonic() + REPLACE_RETRY
    while True:
        try:
            os.replace(str(temp), str(path))
            return
        except PermissionError:
            if time.monotonic() >= deadline:
                try:
                    temp.unlink()
                except OSError:
                    pass
                raise
            time.sleep(0.01)


def _write(path, state):
    """Write a session's state whole (_write_bytes)."""
    _write_bytes(path, json.dumps(state, indent=1).encode("utf-8"))


def level(state):
    """The index into LEVELS the state stands at (SOL.0050)."""
    if state["compactions"] >= 2:
        return 3
    if state["compactions"] == 1:
        return 2
    used = state["used"]
    if isinstance(used, (int, float)) and used > LITTLE_ABOVE:
        return 1
    return 0


def _size_label(size):
    if not isinstance(size, int) or size <= 0:
        return "the"
    if size >= 1000000 and size % 1000000 == 0:
        return f"{size // 1000000}M"
    return f"{round(size / 1000)}k"


def line(state):
    """The counter's part of the status line (SOL.0010):
    `counter: <level> · <share>% of <size> context window full`."""
    name = LEVELS[level(state)]
    if not isinstance(state["used"], (int, float)):
        return f"counter: {name}"
    return (f"counter: {name} · {state['used']:.0f}% of "
            f"{_size_label(state['size'])} context window full")


# --- the status line (SOL.0010) -------------------------------------

def statusline(text, store=None):
    """One refresh of the status line: write the figures to the session
    file and return the line to print, empty while display is off or
    on any broken input."""
    try:
        data = json.loads(text)
        path = _path(data.get("session_id"), store or STORE)
        if path is None:
            return ""
        window = data.get("context_window") or {}
        used = window.get("used_percentage")
        size = window.get("context_window_size")
    except (ValueError, AttributeError, TypeError):
        return ""
    try:
        with _locked(path):
            state = _read(path) or _empty()
            if isinstance(used, (int, float)):
                state["used"] = float(used)
                if state["baseline_pending"]:
                    state["baselines"].append(float(used))
                    state["baseline_pending"] = False
            if isinstance(size, int):
                state["size"] = size
            state["prompts_since_refresh"] = 0
            state["warned"] = False
            _write(path, state)
    except OSError:
        return ""
    if not displayed(path.parent):
        return ""
    return line(state)


# --- the compaction marker (SOL.0030) -------------------------------

def compacted(data, store=None):
    """PostCompact: raise the count of compactions and mark the
    baseline to be recorded at the next refresh. Counts even without
    a session file, since it does not depend on the status line."""
    try:
        path = _path(data.get("session_id"), store or STORE)
        if path is None:
            return
        with _locked(path):
            state = _read(path) or _empty()
            state["compactions"] += 1
            state["baseline_pending"] = True
            _write(path, state)
    except (OSError, AttributeError, TypeError):
        return


# --- the commands (SOL.0090) ----------------------------------------

def _command(prompt_text):
    """The command a prompt carries, or None: exactly the word counter
    and one known command."""
    if not isinstance(prompt_text, str):
        return None
    words = prompt_text.strip().split()
    if len(words) == 2 and words[0].lower() == "counter" and words[1].lower() in COMMANDS:
        return words[1].lower()
    return None


RESET_EMPTIES = ("used", "size", "prompts_since_refresh", "warned")


def _run_command(command, path):
    """Carry the command out; the sentence said to the user. A reset
    empties only what comes from the status line and the warning; the
    compactions, their baselines and the level announced are kept,
    since they are counted apart from the status line and are always
    true (SOL.0080)."""
    if command == "reset":
        state = _read(path)
        if state is None:
            return ANSWER + "nothing to reset."
        fresh = _empty()
        for key in RESET_EMPTIES:
            state[key] = fresh[key]
        _write(path, state)
        return ANSWER + "reset; counting starts again from the next figures."
    store = path.parent
    wanted = command == "show"
    if displayed(store) == wanted:
        if _display_path(store).exists() and not _display_whole(store):
            _set_display(store, wanted)
        return ANSWER + f"the level is already {'shown' if wanted else 'hidden'}."
    _set_display(store, wanted)
    if wanted:
        return ANSWER + "the level is shown in the status line from its next refresh."
    return ANSWER + "the level is hidden."


# --- the milestone watcher (SOL.0040, SOL.0080) ---------------------

def _milestone_text(index):
    if index == 1:
        return ("Counter: more than half of the context window is used "
                "(over half).")
    if index == 2:
        return ("Counter: the conversation was compacted for the first time "
                "(compacted); a new conversation now is the economical choice.")
    return ("Counter: the conversation was compacted again "
            "(compacted twice); start a new conversation where you can.")


WARNING = ("Counter: no figures have arrived through the last "
           f"{PROMPTS_BEFORE_WARNING} prompts; milestones may come late or "
           "not at all. Type `counter reset` to start counting again.")


def prompt(data, store=None):
    """UserPromptSubmit: a command is carried out and its prompt
    blocked; otherwise a newly entered level, and the warning about
    figures that stopped coming, are shown to the user. Returns the
    JSON object to print, or None for silence."""
    try:
        path = _path(data.get("session_id"), store or STORE)
        if path is None:
            return None
        command = _command(data.get("prompt"))
        if not command and not path.exists():
            return None
        with _locked(path):
            if command:
                return {"decision": "block", "reason": _run_command(command, path)}
            state = _read(path)
            if state is None:
                return None
            messages = []
            now = level(state)
            if now > state["announced"]:
                messages.append(_milestone_text(now))
                state["announced"] = now
            state["prompts_since_refresh"] += 1
            if state["prompts_since_refresh"] >= PROMPTS_BEFORE_WARNING and not state["warned"]:
                messages.append(WARNING)
                state["warned"] = True
            _write(path, state)
    except (OSError, AttributeError, TypeError):
        return None
    if not messages:
        return None
    return {"systemMessage": "\n".join(messages)}


# --- the switch (SOL.0060, SOL.0170) --------------------------------

SETTINGS = ENGINE / ".claude" / "settings.local.json"
PREVIOUS_FILE = "previous-statusline.json"
BACKUP_FILE = "settings.local.json.backup"
HOOK_EVENTS = ("UserPromptSubmit", "PostCompact")
HOOK_ARGS = ["${CLAUDE_PROJECT_DIR}/scripts/hook-token-counter.py"]
SWITCH = "Context window counter: "


def counter_statusline(engine=None):
    """The counter's statusLine entry: one command string with the
    absolute path in forward slashes, since statusLine takes no args
    and Git Bash consumes backslashes."""
    script = (Path(engine or ENGINE) / "scripts" / "forge-statusline.py").resolve()
    return {"type": "command", "command": f'python "{script.as_posix()}"'}


def _counter_hook():
    return {"type": "command", "command": "python", "args": list(HOOK_ARGS)}


def is_counter_statusline(entry, engine=None):
    """Whether a statusLine entry is the counter's: by its exact command."""
    return (isinstance(entry, dict)
            and entry.get("command") == counter_statusline(engine)["command"])


def _is_counter_hook(hook):
    return (isinstance(hook, dict) and hook.get("command") == "python"
            and hook.get("args") == HOOK_ARGS)


def _has_counter_hook(groups):
    return isinstance(groups, list) and any(
        isinstance(group, dict) and isinstance(group.get("hooks"), list)
        and any(_is_counter_hook(h) for h in group["hooks"])
        for group in groups)


def previous_statusline(store=None):
    """The user's own statusLine entry saved by `on`, or None."""
    try:
        data = json.loads((Path(store or STORE) / PREVIOUS_FILE).read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None
    if not isinstance(data, dict) or not isinstance(data.get("statusLine"), dict):
        return None
    return data["statusLine"]


NEW_FILE_STYLE = {"indent": "  ", "newline": "\n", "final": True, "bom": False}


def _style(raw):
    """How a settings file is written, so that the switch writes it the
    same way: its indentation (spaces, a tab or none), its line endings,
    whether it ends with a line ending and whether it starts with a
    byte-order mark."""
    bom = raw.startswith(b"\xef\xbb\xbf")
    text = raw.decode("utf-8-sig")
    newline = "\r\n" if "\r\n" in text else "\n"
    found = re.search(r"\n([ \t]+)\S", text)
    return {"indent": found.group(1) if found else None, "newline": newline,
            "final": text.endswith(("\n", "\r")), "bom": bom}


def _backup_data(backup):
    """(the backup's settings as a dict, its bytes), or None."""
    try:
        raw = backup.read_bytes()
        data = json.loads(raw.decode("utf-8-sig"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None
    return (data, raw) if isinstance(data, dict) else None


def _read_settings(settings):
    """(settings as a dict, its style), or (None, why it cannot be used)."""
    if not settings.exists():
        return {}, dict(NEW_FILE_STYLE)
    try:
        raw = settings.read_bytes()
        style = _style(raw)
        data = json.loads(raw.decode("utf-8-sig"))
    except (OSError, UnicodeDecodeError, ValueError):
        return None, f"{settings} is not valid JSON; nothing was changed."
    if not isinstance(data, dict):
        return None, f"{settings} is not a JSON object; nothing was changed."
    hooks = data.get("hooks", {})
    if not isinstance(hooks, dict) or any(
            not isinstance(hooks.get(event, []), list) for event in HOOK_EVENTS):
        return None, f"{settings} has hooks the counter cannot read; nothing was changed."
    return data, style


def _write_settings(settings, data, style):
    """Write the settings whole, in the style the file had."""
    text = json.dumps(data, indent=style["indent"], ensure_ascii=False)
    if style["newline"] != "\n":
        text = text.replace("\n", style["newline"])
    if style["final"]:
        text += style["newline"]
    raw = text.encode("utf-8")
    if style["bom"]:
        raw = b"\xef\xbb\xbf" + raw
    _write_bytes(settings, raw)


def switch_on(settings=None, engine=None, store=None):
    """Register the counter in the user's settings file (SOL.0060)."""
    settings = Path(settings or SETTINGS)
    store = Path(store or STORE)
    data, style = _read_settings(settings)
    if data is None:
        return False, SWITCH + style
    hooks = data.get("hooks", {})
    if (is_counter_statusline(data.get("statusLine"), engine)
            and all(_has_counter_hook(hooks.get(event)) for event in HOOK_EVENTS)):
        return True, SWITCH + "already on; nothing was changed."
    store.mkdir(parents=True, exist_ok=True)
    backup = store / BACKUP_FILE
    if settings.exists():
        _write_bytes(backup, settings.read_bytes())
    elif backup.exists():
        backup.unlink()
    own = data.get("statusLine")
    if own is not None and not is_counter_statusline(own, engine):
        _write(store / PREVIOUS_FILE, {"statusLine": own})
    data["statusLine"] = counter_statusline(engine)
    hooks = data.setdefault("hooks", {})
    for event in HOOK_EVENTS:
        groups = hooks.setdefault(event, [])
        if not _has_counter_hook(groups):
            groups.append({"hooks": [_counter_hook()]})
    _write_settings(settings, data, style)
    kept =" Your own status line is kept beside it." if own is not None and not is_counter_statusline(own, engine) else ""
    return True, (SWITCH + f"on. It counts from the next response; type `counter show` "
                  f"to see the level in the status line.{kept} A backup of your settings "
                  f"is in {store / BACKUP_FILE}.")


def switch_off(settings=None, engine=None, store=None):
    """Take the counter out of the user's settings file and restore the
    user's own status line where the status line is still the
    counter's; every other entry stays as it is (SOL.0060)."""
    settings = Path(settings or SETTINGS)
    store = Path(store or STORE)
    data, style = _read_settings(settings)
    if data is None:
        return False, SWITCH + style
    hooks = data.get("hooks", {})
    ours = is_counter_statusline(data.get("statusLine"), engine)
    if not ours and not any(_has_counter_hook(hooks.get(event)) for event in HOOK_EVENTS):
        return True, SWITCH + "already off; nothing was changed."
    for event in HOOK_EVENTS:
        groups = hooks.get(event)
        if not isinstance(groups, list):
            continue
        kept_groups = []
        for group in groups:
            if isinstance(group, dict) and isinstance(group.get("hooks"), list):
                group["hooks"] = [h for h in group["hooks"] if not _is_counter_hook(h)]
                if not group["hooks"]:
                    continue
            kept_groups.append(group)
        if kept_groups:
            hooks[event] = kept_groups
        else:
            del hooks[event]
    if "hooks" in data and not data["hooks"]:
        del data["hooks"]
    previous = store / PREVIOUS_FILE
    note = ""
    if ours:
        saved = previous_statusline(store)
        if saved is not None:
            data["statusLine"] = saved
            note = " Your own status line is back."
        else:
            del data["statusLine"]
    else:
        note = " The status line set meanwhile is left as it is."
    backup = store / BACKUP_FILE
    before = _backup_data(backup)
    if before is not None and before[0] == data:
        _write_bytes(settings, before[1])          # nothing else changed: no trace
    elif not backup.exists() and data == {}:
        settings.unlink()                          # there was no file before `on`
    else:
        _write_settings(settings, data, style)
    try:
        previous.unlink()
    except OSError:
        pass
    return True, SWITCH + "off." + note


# --- the wrapper (SOL.0170) -----------------------------------------

USER_TIMEOUT = 1.0          # seconds the user's own status line may take
SEPARATOR = " | "           # between the user's output and the counter's part
WRAPPED = "FORGE_COUNTER_WRAPPED"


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


def wrapped_line(stdin_bytes, store=None):
    """The whole status line: the user's own output, if any, with the
    counter's part after it on its last line (SOL.0010, SOL.0170)."""
    store = Path(store or STORE)
    try:
        text = stdin_bytes.decode("utf-8")
    except UnicodeDecodeError:
        text = ""
    counter = statusline(text, store)
    own_entry = previous_statusline(store)
    own = ""
    if own_entry is not None and not is_counter_statusline(own_entry) \
            and not os.environ.get(WRAPPED):
        own = run_own(own_entry, stdin_bytes)
    if own and counter:
        return own + SEPARATOR + counter
    return own or counter
