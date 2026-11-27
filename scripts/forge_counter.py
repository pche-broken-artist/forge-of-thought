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
    count of compactions and the share recorded after each; whether
    the level is displayed; the prompts since the status line last
    refreshed the file and whether the warning about that was given.

THE MILESTONES (SOL.0050, the one table)
    least   from the start of the session up to 50 per cent
    little  above 50 per cent, until the first compaction
    a lot   from the first compaction
    most    from the second compaction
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

THE LOCK
    The status line and the hook's two events each read the whole
    file, change their own fields and write it whole; two of them
    meeting would lose the change of the first, a compaction among
    them. So each holds <session_id>.json.lock while it reads and
    writes: created exclusively, waited for briefly when another holds
    it, taken over when older than LOCK_STALE seconds (a holder that
    died), and given up after LOCK_WAIT seconds, so that the counter
    never delays the session; standard library only, on every system.
"""

import contextlib
import json
import os
import re
import time
from pathlib import Path

ENGINE = Path(__file__).resolve().parent.parent
STORE = ENGINE / "tmp" / "token-counter"

LEVELS = ["least", "little", "a lot", "most"]
LITTLE_ABOVE = 50.0          # per cent of the window (SOL.0050)
PROMPTS_BEFORE_WARNING = 3   # prompts without a refresh (SOL.0080)

COMMANDS = ("show", "hide", "reset")

LOCK_WAIT = 1.0      # seconds a writer waits for the lock
LOCK_STALE = 5.0     # seconds after which a lock is taken over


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
        "display": False,
        "prompts_since_refresh": 0,
        "warned": False,
    }


def _path(session_id, store):
    """The session file of session_id, or None for an id unfit for a
    file name."""
    if not isinstance(session_id, str) or not re.fullmatch(r"[A-Za-z0-9_-]{1,128}", session_id):
        return None
    return Path(store) / f"{session_id}.json"


def _read(path):
    """The session file's state, or None when there is none or it is
    unreadable."""
    try:
        state = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(state, dict):
        return None
    full = _empty()
    full.update(state)
    return full


def _write(path, state):
    """Write the state whole, through a file beside it and a replace,
    so that a reader never sees half of it."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + ".tmp")
    temp.write_text(json.dumps(state, indent=1), encoding="utf-8")
    os.replace(str(temp), str(path))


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
        return ""
    if size >= 1000000 and size % 1000000 == 0:
        return f" of {size // 1000000}M"
    return f" of {round(size / 1000)}k"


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
    if not state["display"]:
        return ""
    share = "" if state["used"] is None else f" {state['used']:.0f}%"
    return f"counter: {LEVELS[level(state)]}{share}{_size_label(state['size'])}"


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


def _run_command(command, path):
    """Carry the command out; the sentence said to the user."""
    state = _read(path)
    if command == "reset":
        if state is None:
            return "Counter: nothing to reset."
        fresh = _empty()
        fresh["display"] = state["display"]
        _write(path, fresh)
        return "Counter: reset; counting starts again from the next figures."
    wanted = command == "show"
    if (state["display"] if state is not None else False) == wanted:
        return f"Counter: the level is already {'shown' if wanted else 'hidden'}."
    state = state or _empty()
    state["display"] = wanted
    _write(path, state)
    if wanted:
        return "Counter: the level is shown in the status line from its next refresh."
    return "Counter: the level is hidden."


# --- the milestone watcher (SOL.0040, SOL.0080) ---------------------

def _milestone_text(index):
    if index == 1:
        return ("Counter: more than half of the context window is used "
                "(little).")
    if index == 2:
        return ("Counter: the conversation was compacted for the first time "
                "(a lot); a new conversation now is the economical choice.")
    return ("Counter: the conversation was compacted again "
            "(most); start a new conversation where you can.")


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
