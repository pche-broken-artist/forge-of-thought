"""
The token counter's switch without Claude Code: the cases of SOL.0120
of projects/token-counter/40-solution-design.md that write the user's
settings, each judged by the principal, numbered as there (21 to 27,
36, 39, 40, 43, 44, 46), driven through forge_counter_switch.py on a
settings file in a temporary directory (SOL.0060, SOL.0150, SOL.0170).
"""
import json
import subprocess
import sys
from pathlib import Path

import pytest

import forge_counter_switch as sw
import forge_counter_wrap as fw

SID = "test-session"
PY = f'"{Path(sys.executable).as_posix()}"'


@pytest.fixture
def store(tmp_path):
    return tmp_path / "token-counter"


@pytest.fixture
def settings(tmp_path):
    return tmp_path / ".claude" / "settings.local.json"


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def counter_hooks(data, event):
    return [h for group in data.get("hooks", {}).get(event, [])
            for h in group["hooks"] if h.get("args") == sw.HOOK_ARGS]


def figures(used=10, size=200000):
    return json.dumps({"session_id": SID, "context_window": {
        "used_percentage": used, "context_window_size": size}}).encode("utf-8")


def run_registered(settings, store):
    """The status line as Claude Code would run the registered command:
    its --own handed to the wrapper as the script's arguments."""
    command = read_json(settings)["statusLine"]["command"]
    found = command.split(f' {fw.OWN_FLAG} "')
    own = found[1].rstrip('"') if len(found) == 2 else None
    return fw.wrapped_line(figures(), own, store)


def test_21_on_registers_the_status_line_and_both_hooks(settings, store):
    write_json(settings, {"model": "opus"})
    ok, _ = sw.switch_on(settings, store=store)
    data = read_json(settings)
    assert ok
    assert sw.is_counter_statusline(data["statusLine"])
    assert len(counter_hooks(data, "UserPromptSubmit")) == 1
    assert len(counter_hooks(data, "PostCompact")) == 1


def test_22_on_keeps_a_backup_of_the_settings(settings, store):
    write_json(settings, {"model": "opus"})
    before = settings.read_bytes()
    sw.switch_on(settings, store=store)
    assert (store / sw.BACKUP_FILE).read_bytes() == before


def test_23_broken_settings_refused_and_unchanged(settings, store):
    settings.parent.mkdir(parents=True)
    settings.write_text('{"model": "opus",', encoding="utf-8")
    before = settings.read_bytes()
    ok, message = sw.switch_on(settings, store=store)
    assert not ok and "not valid JSON" in message
    assert settings.read_bytes() == before


def test_24_off_keeps_what_the_user_changed_meanwhile(settings, store):
    own = {"type": "command", "command": "echo hello"}
    write_json(settings, {"model": "opus", "statusLine": own})
    sw.switch_on(settings, store=store)
    data = read_json(settings)
    data["model"] = "sonnet"
    write_json(settings, data)
    sw.switch_off(settings, store=store)
    data = read_json(settings)
    assert data == {"model": "sonnet", "statusLine": own}


def test_25_on_without_a_settings_file_creates_it(settings, store):
    assert not settings.exists()
    sw.switch_on(settings, store=store)
    assert sw.is_counter_statusline(read_json(settings)["statusLine"])


def test_26_on_twice_is_the_same_as_once(settings, store):
    write_json(settings, {"statusLine": {"type": "command", "command": "echo hello"}})
    sw.switch_on(settings, store=store)
    once = settings.read_bytes()
    ok, message = sw.switch_on(settings, store=store)
    assert ok and "already on" in message
    assert settings.read_bytes() == once


def test_27_on_leaves_other_entries_unchanged(settings, store):
    other_hook = {"matcher": "Bash", "hooks": [{"type": "command", "command": "python guard.py"}]}
    before = {
        "model": "opus",
        "permissions": {"allow": ["Bash(git status)"]},
        "hooks": {"PreToolUse": [other_hook], "UserPromptSubmit": [other_hook]},
    }
    write_json(settings, before)
    sw.switch_on(settings, store=store)
    data = read_json(settings)
    assert data["model"] == "opus"
    assert data["permissions"] == before["permissions"]
    assert data["hooks"]["PreToolUse"] == [other_hook]
    assert data["hooks"]["UserPromptSubmit"][0] == other_hook


def test_36_on_twice_then_off_brings_the_own_line_back(settings, store):
    own = {"type": "command", "command": "echo hello", "padding": 1}
    write_json(settings, {"statusLine": own})
    sw.switch_on(settings, store=store)
    sw.switch_on(settings, store=store)
    sw.switch_off(settings, store=store)
    assert read_json(settings)["statusLine"] == own


def test_39_a_script_named_like_the_counters_is_the_users(settings, store, tmp_path):
    folder = tmp_path / "other"
    folder.mkdir()
    mine = folder / "forge-statusline.py"
    mine.write_text("print('mine')\n", encoding="utf-8")
    own = {"type": "command", "command": f'{PY} "{mine.as_posix()}"'}
    write_json(settings, {"statusLine": own})
    sw.switch_on(settings, store=store)
    assert sw.own_statusline(read_json(settings)["statusLine"]) == own
    assert run_registered(settings, store) == "mine"


def test_40_off_leaves_a_status_line_set_meanwhile(settings, store):
    write_json(settings, {"statusLine": {"type": "command", "command": "echo hello"}})
    sw.switch_on(settings, store=store)
    data = read_json(settings)
    meanwhile = {"type": "command", "command": "echo other"}
    data["statusLine"] = meanwhile
    write_json(settings, data)
    sw.switch_off(settings, store=store)
    assert read_json(settings)["statusLine"] == meanwhile


def test_43_on_keeps_the_files_indentation(settings, store):
    settings.parent.mkdir(parents=True)
    settings.write_text('{\n\t"model": "opus"\n}\n', encoding="utf-8")
    sw.switch_on(settings, store=store)
    text = settings.read_text(encoding="utf-8")
    assert '\n\t"model": "opus"' in text and "\n  " not in text


def test_44_on_then_off_leaves_no_trace(settings, store):
    settings.parent.mkdir(parents=True)
    original = b'{ "model" : "opus",\r\n    "permissions": {"allow": []} }'
    settings.write_bytes(original)
    sw.switch_on(settings, store=store)
    assert settings.read_bytes() != original
    sw.switch_off(settings, store=store)
    assert settings.read_bytes() == original


def test_46_the_switch_opens_no_connection(settings, store, no_network):
    write_json(settings, {"statusLine": {"type": "command", "command": "echo hello"}})
    assert sw.switch_on(settings, store=store)[0]
    assert sw.switch_off(settings, store=store)[0]
    assert no_network == []


def test_on_keeps_line_endings_and_byte_order_mark(settings, store):
    settings.parent.mkdir(parents=True)
    settings.write_bytes(b'\xef\xbb\xbf{\r\n  "model": "opus"\r\n}\r\n')
    sw.switch_on(settings, store=store)
    raw = settings.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    assert raw.count(b"\n") == raw.count(b"\r\n") and raw.endswith(b"\r\n")


def test_on_then_off_without_a_file_leaves_none(settings, store):
    sw.switch_on(settings, store=store)
    sw.switch_off(settings, store=store)
    assert not settings.exists()


def test_the_own_line_is_kept_in_the_command_not_in_a_file(settings, store):
    own = {"type": "command", "command": "cd \"my dir\" && ./status.sh 'a b' $HOME"}
    write_json(settings, {"statusLine": own})
    sw.switch_on(settings, store=store)
    entry = read_json(settings)["statusLine"]
    assert set(entry) == {"type", "command"}
    assert f' {fw.OWN_FLAG} "' in entry["command"] and "status.sh" not in entry["command"]
    assert sw.own_statusline(entry) == own
    assert not store.exists() or {p.name for p in store.iterdir()} == {sw.BACKUP_FILE}


def test_a_registration_without_hooks_keeps_its_own_line(settings, store):
    own = {"type": "command", "command": "echo hello"}
    write_json(settings, {"statusLine": sw.counter_statusline(own=own)})
    sw.switch_on(settings, store=store)
    data = read_json(settings)
    assert sw.own_statusline(data["statusLine"]) == own
    assert len(counter_hooks(data, "PostCompact")) == 1


def test_a_broken_own_value_is_not_the_counters(settings, store):
    broken = {"type": "command",
              "command": sw.counter_statusline()["command"] + f' {fw.OWN_FLAG} "!!"'}
    assert not sw.is_counter_statusline(broken)


def test_switch_script_runs_as_a_user_runs_it(engine_root, settings, tmp_path):
    out = subprocess.run([sys.executable, str(engine_root / "scripts" / "forge-counter.py"),
                          "off", "--settings", str(settings)], capture_output=True)
    assert out.returncode == 0 and b"already off" in out.stdout
