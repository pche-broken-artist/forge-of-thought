"""
forge_counter_switch.py - the token counter's switch: writes the
counter's registration into the user's settings file and takes it out
again. Imported by forge-counter.py. Not a command
(projects/token-counter/40-solution-design.md, SOL.0060, SOL.0150,
SOL.0170, SOL.0180, SOL.0190, SOL.0200).

THE SETTINGS FILE (SOL.0060)
    The user's own .claude/settings.local.json at the engine root,
    which holds whatever else the user set there; the switch touches
    only the counter's three entries: the status line and one hook
    group under UserPromptSubmit and PostCompact, each recognised by
    its exact command, the status line by the exact resolved path of
    statusline-token-counter.py, never by a name.

ON
    Keeps a backup of the file as it was in tmp/token-counter/, and a
    status line the user already had inside the counter's own
    status-line command as --own, in the form forge_counter_wrap.py
    gives it, never in a file of its own (SOL.0170); the counter's
    entry takes that entry's other keys, padding and refreshInterval
    among them, as they were, so that the user's line keeps refreshing
    and standing as set. A file that is not
    valid JSON is refused and left as it is; a second `on` changes
    nothing and never wraps twice.

OFF
    Takes the counter's entries out, restores the user's own status
    line from --own where the status line is still the counter's, and
    leaves every other entry as it is, a status line the user set
    meanwhile included. When nothing else changed between `on` and
    `off`, `off` writes the backup back byte for byte, and a file that
    did not exist before `on` is removed.

THE GUARD (SOL.0190)
    The registration outlives the counter's files: on a branch or a
    commit of the engine without the counter, Python would end with
    exit code 2 on the missing script, which Claude Code reads on
    UserPromptSubmit as a block of every prompt. Both hooks and the
    status line therefore run their script through GUARD, `python -I
    -c` with the script's path as the first argument: where the file
    exists, it is run as before, with the same input and arguments;
    where it does not, the guard ends at once with exit code 0 and
    prints nothing. -I keeps any module of the working folder and any
    PYTHON* variable away. GUARD is fixed text, free of quotes, $,
    backslashes and backticks, so that no shell reads into it; nothing
    in it comes from the user (SOL.0180). `on` writes the guarded form
    and replaces the earlier unguarded one; `off` recognises both.

THE STYLE
    The file is written in its own style: its indentation, line
    endings, final line ending and byte-order mark.

THE FUNCTIONS
    switch_on(settings, engine, store)   each returns (ok, message);
    switch_off(settings, engine, store)  the message says on or off,
                                         never a figure (POS.0090)
"""

import json
import re
from pathlib import Path

import forge_counter
import forge_counter_wrap

SETTINGS = forge_counter.ENGINE / ".claude" / "settings.local.json"
BACKUP_FILE = "settings.local.json.backup"
HOOK_EVENTS = ("UserPromptSubmit", "PostCompact")
HOOK_ARGS = ["${CLAUDE_PROJECT_DIR}/scripts/hook-token-counter.py"]
SWITCH = forge_counter.ANSWER

# The guard of SOL.0190: runs the script named by its first argument
# when the file exists, and ends silently with exit code 0 when not.
GUARD = ("import os,runpy,sys;a=sys.argv[1:];sys.argv=a;"
         "a and os.path.isfile(a[0]) and runpy.run_path(a[0],run_name=__name__)")
GUARD_ARGS = ["-I", "-c", GUARD]


# --- the counter's entries ------------------------------------------

def _base_command(engine=None, guarded=True):
    """The counter's status-line command without --own: the absolute
    path in forward slashes, since statusLine takes no args and Git
    Bash consumes backslashes; through the guard, or in the earlier
    unguarded form, which is only recognised."""
    script = (Path(engine or forge_counter.ENGINE) / "scripts" / "statusline-token-counter.py").resolve()
    guard = f" -I -c '{GUARD}'" if guarded else ""
    return f'python{guard} "{script.as_posix()}"'


def counter_statusline(engine=None, own=None):
    """The counter's statusLine entry, carrying the user's own entry as
    --own when there is one, and its other keys, padding and
    refreshInterval among them, as they were: only the command is the
    counter's (SOL.0170)."""
    command = _base_command(engine)
    entry = {"type": "command", "command": command}
    if own is not None:
        entry["command"] += f' {forge_counter_wrap.OWN_FLAG} "{forge_counter_wrap.encode_own(own)}"'
        if isinstance(own, dict):
            entry.update({k: v for k, v in own.items() if k not in ("type", "command")})
    return entry


def _parse(entry, engine=None):
    """(True, the user's own entry or None, whether guarded) for the
    counter's statusLine entry, recognised by its exact command in
    either form; (False, None, False) for any other."""
    if not isinstance(entry, dict) or not isinstance(entry.get("command"), str):
        return False, None, False
    command = entry["command"]
    for guarded in (True, False):
        base = _base_command(engine, guarded)
        if command == base:
            return True, None, guarded
        found = re.fullmatch(re.escape(base) + " " + re.escape(forge_counter_wrap.OWN_FLAG)
                             + r' "([A-Za-z0-9+/=]+)"', command)
        if found:
            own = forge_counter_wrap.decode_own(found.group(1))
            return (True, own, guarded) if own is not None else (False, None, False)
    return False, None, False


def is_counter_statusline(entry, engine=None):
    """Whether a statusLine entry is the counter's."""
    return _parse(entry, engine)[0]


def own_statusline(entry, engine=None):
    """The user's own statusLine entry the counter's entry carries, or None."""
    return _parse(entry, engine)[1]


def _counter_hook():
    return {"type": "command", "command": "python", "args": GUARD_ARGS + HOOK_ARGS}


def _is_counter_hook(hook, guarded_only=False):
    """Whether a hook is the counter's: guarded, or in the earlier
    unguarded form unless guarded_only."""
    forms = [GUARD_ARGS + HOOK_ARGS] + ([] if guarded_only else [HOOK_ARGS])
    return (isinstance(hook, dict) and hook.get("command") == "python"
            and hook.get("args") in forms)


def _has_counter_hook(groups, guarded_only=False):
    return isinstance(groups, list) and any(
        isinstance(group, dict) and isinstance(group.get("hooks"), list)
        and any(_is_counter_hook(h, guarded_only) for h in group["hooks"])
        for group in groups)


# --- the file in its own style --------------------------------------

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
    forge_counter.write_bytes(settings, raw)


# --- on and off -----------------------------------------------------

def switch_on(settings=None, engine=None, store=None):
    """Register the counter in the user's settings file (SOL.0060)."""
    settings = Path(settings or SETTINGS)
    store = Path(store or forge_counter.STORE)
    data, style = _read_settings(settings)
    if data is None:
        return False, SWITCH + style
    hooks = data.get("hooks", {})
    ours, own_kept, guarded = _parse(data.get("statusLine"), engine)
    current = ours and data.get("statusLine") == counter_statusline(engine, own_kept)
    if current and all(_has_counter_hook(hooks.get(event), True) for event in HOOK_EVENTS):
        return True, SWITCH + "already on; nothing was changed."
    store.mkdir(parents=True, exist_ok=True)
    backup = store / BACKUP_FILE
    if settings.exists():
        forge_counter.write_bytes(backup, settings.read_bytes())
    elif backup.exists():
        backup.unlink()
    kept = ""
    if ours:
        # never wrapped twice: the counter's status line keeps what it
        # carries, brought to the guarded form (SOL.0190) and to the
        # keys of the entry it wraps (SOL.0170)
        data["statusLine"] = counter_statusline(engine, own_kept)
    else:
        own = data.get("statusLine")
        data["statusLine"] = counter_statusline(engine, own)
        if own is not None:
            kept = " Your own status line is kept beside it."
    hooks = data.setdefault("hooks", {})
    for event in HOOK_EVENTS:
        groups = hooks.setdefault(event, [])
        if _has_counter_hook(groups):
            for group in groups:
                if isinstance(group, dict) and isinstance(group.get("hooks"), list):
                    group["hooks"] = [_counter_hook() if _is_counter_hook(h) else h
                                      for h in group["hooks"]]
        else:
            groups.append({"hooks": [_counter_hook()]})
    _write_settings(settings, data, style)
    return True, (SWITCH + f"on. It counts from the next response; type `counter show` "
                  f"to see the level in the status line.{kept} A backup of your settings "
                  f"is in {backup}.")


def switch_off(settings=None, engine=None, store=None):
    """Take the counter out of the user's settings file and restore the
    user's own status line where the status line is still the
    counter's; every other entry stays as it is (SOL.0060)."""
    settings = Path(settings or SETTINGS)
    store = Path(store or forge_counter.STORE)
    data, style = _read_settings(settings)
    if data is None:
        return False, SWITCH + style
    hooks = data.get("hooks", {})
    ours, own, _ = _parse(data.get("statusLine"), engine)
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
    note = ""
    if ours:
        if own is not None:
            data["statusLine"] = own
            note = " Your own status line is back."
        else:
            del data["statusLine"]
    elif "statusLine" in data:
        note = " The status line set meanwhile is left as it is."
    backup = store / BACKUP_FILE
    before = _backup_data(backup)
    if before is not None and before[0] == data:
        forge_counter.write_bytes(settings, before[1])   # nothing else changed: no trace
    elif not backup.exists() and data == {}:
        settings.unlink()                                # there was no file before `on`
    else:
        _write_settings(settings, data, style)
    return True, SWITCH + "off." + note
