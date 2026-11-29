"""
forge_counter.py - the token counter's counting: the session file, the
lock, the writing, the table of milestones, display and the clearing
away, and the logic of each event. Imported by
statusline-token-counter.py and hook-token-counter.py; the switch is
forge_counter_switch.py's, the running of the user's own status line
forge_counter_wrap.py's. Not a command
(projects/token-counter/40-solution-design.md, SOL.0010 to SOL.0090,
SOL.0150, SOL.0160, SOL.0180).

THE SESSION FILE (SOL.0020)
    One JSON file per session, tmp/token-counter/<session_id>.json
    under the engine root, never in git (tmp/ keeps no contents). It
    holds the latest share of the context window and the window size,
    as the status line last read them; the last level announced; the
    count of compactions and the share recorded after each; the
    prompts since the status line last refreshed the file and whether
    the warning about that was given. A session id that is not a plain
    name is refused, so nothing is read or written outside the folder
    (SOL.0180).

TRUE OR SILENT (SOL.0010, POS.0140)
    A share below 0, above 100 or not a number is not taken, and the
    file keeps the last true one; a window size that is not a positive
    whole number is not taken either. What the file holds is read field
    by field: a field that is not what the counter writes reads as
    empty, so a share out of range found there is neither shown nor
    sets a level, and nothing read from the file ever enters a message.

THE DISPLAY FILE (SOL.0020, SOL.0090)
    One file for every session of the clone,
    tmp/token-counter/display.json: whether the level is displayed,
    the user's choice by `counter show` and `counter hide`, so that it
    outlasts /clear. No file, or a broken one, reads as hidden; the
    next show or hide writes it whole again. A reset leaves it.

THE CLEARING AWAY (SOL.0020)
    When a new session file is made, the session files untouched for
    more than CLEAR_SESSIONS seconds are removed, and the .tmp and
    .lock files a failed run left once they are CLEAR_LEFTOVERS
    seconds old; the display file and the backup of the settings stay.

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
                             the JSON on stdin; returns the counter's
                             part of the line
    prompt(data, store)      UserPromptSubmit: returns the JSON object
                             to print, or None for silence
    compacted(data, store)   PostCompact: counts the compaction
    write_bytes(path, raw)   a file written whole (THE LOCK), shared
                             with the switch
    Every event is silent on a missing or broken input and never
    raises (SOL.0080).

THE LOCK (SOL.0160)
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
    again (write_bytes).
"""

import contextlib
import json
import os
import re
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

CLEAR_SESSIONS = 30 * 24 * 3600   # seconds a session file may lie untouched
CLEAR_LEFTOVERS = 3600            # seconds a .tmp or .lock file may be left

SESSION_ID = re.compile(r"[A-Za-z0-9_-]{1,128}")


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


# --- the figures: true or silent (SOL.0010, POS.0140) ---------------

def _share(value):
    """A share of the window as a float, or None when it is not a
    number from 0 to 100."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return None
    value = float(value)
    return value if 0.0 <= value <= 100.0 else None


def _size(value):
    """A window size, or None when it is not a positive whole number."""
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        return None
    return value


def _count(value, highest=None):
    """A count, or None when it is not a whole number from 0 (to highest)."""
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        return None
    if highest is not None and value > highest:
        return None
    return value


# --- the session file (SOL.0020) ------------------------------------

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
    """The session file of session_id, or None for an id that is not a
    plain name or one that would be the display file (SOL.0180)."""
    if not isinstance(session_id, str) or not SESSION_ID.fullmatch(session_id):
        return None
    path = Path(store) / f"{session_id}.json"
    if path.name == DISPLAY_FILE:
        return None
    return path


def _read(path):
    """The session file's state, field by field, or None when there is
    none or it is unreadable. A field that is not what the counter
    writes reads as its empty value (TRUE OR SILENT)."""
    try:
        found = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(found, dict):
        return None
    state = _empty()
    state["used"] = _share(found.get("used"))
    state["size"] = _size(found.get("size"))
    state["announced"] = _count(found.get("announced"), len(LEVELS) - 1) or 0
    state["compactions"] = _count(found.get("compactions")) or 0
    baselines = found.get("baselines")
    if isinstance(baselines, list):
        state["baselines"] = [b for b in (_share(v) for v in baselines) if b is not None]
    state["baseline_pending"] = found.get("baseline_pending") is True
    state["prompts_since_refresh"] = _count(found.get("prompts_since_refresh")) or 0
    state["warned"] = found.get("warned") is True
    return state


def write_bytes(path, raw):
    """Write a file whole, through a file beside it and a replace, so
    that a reader never sees half of it. The file beside it is the
    writer's own (process and thread in its name), so that two writers
    never meet on one name. Windows refuses a replace while another
    process, an antivirus or the indexer, holds the file for a moment
    (WinError 32 or 5); the replace is tried again for up to
    REPLACE_RETRY seconds before the error is let through (SOL.0160)."""
    path = Path(path)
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
    """Write a session's state whole (write_bytes)."""
    write_bytes(path, json.dumps(state, indent=1).encode("utf-8"))


def _clear_away(store, now=None):
    """Remove the session files untouched for more than CLEAR_SESSIONS
    and the .tmp and .lock files older than CLEAR_LEFTOVERS; the
    display file, the backup of the settings and anything else stay
    (SOL.0020). Run when a new session file is made."""
    now = time.time() if now is None else now
    try:
        entries = list(Path(store).iterdir())
    except OSError:
        return
    for entry in entries:
        name = entry.name
        if name.endswith((".tmp", ".lock")):
            limit = CLEAR_LEFTOVERS
        elif name.endswith(".json") and name != DISPLAY_FILE \
                and SESSION_ID.fullmatch(name[:-len(".json")]):
            limit = CLEAR_SESSIONS
        else:
            continue
        try:
            if entry.is_file() and now - entry.stat().st_mtime > limit:
                entry.unlink()
        except OSError:
            pass


def _read_or_begin(path):
    """The session's state; a new one, after the clearing away, when the
    session has no file yet."""
    state = _read(path)
    if state is not None:
        return state
    if not path.exists():
        _clear_away(path.parent)
    return _empty()


# --- display (SOL.0020, SOL.0090) -----------------------------------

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


# --- the level and the line (SOL.0010, SOL.0050) --------------------

def level(state):
    """The index into LEVELS the state stands at (SOL.0050)."""
    if state["compactions"] >= 2:
        return 3
    if state["compactions"] == 1:
        return 2
    used = _share(state["used"])
    if used is not None and used > LITTLE_ABOVE:
        return 1
    return 0


def _size_label(size):
    if _size(size) is None:
        return "the"
    if size >= 1000000 and size % 1000000 == 0:
        return f"{size // 1000000}M"
    return f"{round(size / 1000)}k"


def line(state):
    """The counter's part of the status line (SOL.0010):
    `counter: <level> · <share>% of <size> context window full`."""
    name = LEVELS[level(state)]
    used = _share(state["used"])
    if used is None:
        return f"counter: {name}"
    return (f"counter: {name} · {used:.0f}% of "
            f"{_size_label(state['size'])} context window full")


# --- the status line (SOL.0010) -------------------------------------

def statusline(text, store=None):
    """One refresh of the status line: write the figures to the session
    file and return the counter's part of the line, empty while display
    is off or on any broken input."""
    try:
        data = json.loads(text)
        path = _path(data.get("session_id"), store or STORE)
        if path is None:
            return ""
        window = data.get("context_window") or {}
        used = _share(window.get("used_percentage"))
        size = _size(window.get("context_window_size"))
    except (ValueError, AttributeError, TypeError):
        return ""
    try:
        with _locked(path):
            state = _read_or_begin(path)
            if used is not None:
                state["used"] = used
                if state["baseline_pending"]:
                    state["baselines"].append(used)
                    state["baseline_pending"] = False
            if size is not None:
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
            state = _read_or_begin(path)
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
