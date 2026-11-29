"""
The token counter's switch without Claude Code: the cases of SOL.0120
of projects/token-counter/40-solution-design.md that write the user's
settings, each judged by the principal, numbered as there (21 to 27,
36, 39, 40, 43, 44, 46, 57 to 64), driven through
forge_counter_switch.py on a settings file in a temporary directory
(SOL.0060, SOL.0150, SOL.0170, SOL.0190, SOL.0200). The cases of the
guard and of the forge's status line run
the registered entries as Claude Code runs them: a hook as its command
with its args, ${CLAUDE_PROJECT_DIR} filled in and the interpreter of
the tests for `python`; the status line through the shell Claude Code
uses (forge_counter_wrap.shell_for), with `python` from PATH; each on
a copy of the counter's scripts, or none, in a temporary directory.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

import forge_counter as fc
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
            for h in group["hooks"] if h.get("args") == sw.GUARD_ARGS + sw.HOOK_ARGS]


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
    mine = folder / "statusline-token-counter.py"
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


COUNTER_SCRIPTS = ("statusline-token-counter.py", "hook-token-counter.py",
                   "forge_counter.py", "forge_counter_wrap.py")


def engine_copy(engine_root, target, with_scripts=True):
    """An engine root in a temporary directory: the counter's scripts
    copied into its scripts/, or none, as on a branch without them."""
    (target / "scripts").mkdir(parents=True)
    if with_scripts:
        for name in COUNTER_SCRIPTS:
            shutil.copy2(engine_root / "scripts" / name, target / "scripts" / name)
    return target


def prompt_input(prompt):
    return json.dumps({"session_id": SID, "hook_event_name": "UserPromptSubmit",
                       "prompt": prompt}).encode("utf-8")


COMPACTED = json.dumps({"session_id": SID, "hook_event_name": "PostCompact"}).encode("utf-8")


def run_hook(entry, project_dir, stdin):
    """A hook entry as Claude Code runs it: its command with its args,
    ${CLAUDE_PROJECT_DIR} filled in."""
    args = [a.replace("${CLAUDE_PROJECT_DIR}", Path(project_dir).as_posix())
            for a in entry["args"]]
    return subprocess.run([sys.executable, *args], input=stdin, capture_output=True, timeout=60)


def run_line(command, stdin):
    """A status-line command as Claude Code runs it, through its shell."""
    return subprocess.run(fw.shell_for(command), input=stdin, capture_output=True, timeout=60)


def registered(settings, engine, store):
    sw.switch_on(settings, engine=engine, store=store)
    data = read_json(settings)
    return (data["statusLine"]["command"], counter_hooks(data, "UserPromptSubmit")[0],
            counter_hooks(data, "PostCompact")[0])


def test_57_a_missing_hook_script_blocks_no_prompt(engine_root, settings, store, tmp_path):
    engine = engine_copy(engine_root, tmp_path / "without", with_scripts=False)
    _, hook, _ = registered(settings, engine, store)
    unguarded = subprocess.run([sys.executable, str(engine / "scripts" / "hook-token-counter.py")],
                               input=prompt_input("hello"), capture_output=True, timeout=60)
    assert unguarded.returncode == 2          # what blocked the prompt (THR.0080)
    out = run_hook(hook, engine, prompt_input("hello"))
    assert (out.returncode, out.stdout, out.stderr) == (0, b"", b"")


def test_58_a_missing_hook_script_at_a_compaction_is_silent(engine_root, settings, store, tmp_path):
    engine = engine_copy(engine_root, tmp_path / "without", with_scripts=False)
    _, _, hook = registered(settings, engine, store)
    out = run_hook(hook, engine, COMPACTED)
    assert (out.returncode, out.stdout, out.stderr) == (0, b"", b"")


def test_59_a_missing_status_line_script_is_silent(engine_root, settings, store, tmp_path):
    engine = engine_copy(engine_root, tmp_path / "without", with_scripts=False)
    line, _, _ = registered(settings, engine, store)
    out = run_line(line, figures())
    assert (out.returncode, out.stdout, out.stderr) == (0, b"", b"")


def test_60_through_the_guard_the_same_as_run_directly(engine_root, settings, store, tmp_path):
    direct = engine_copy(engine_root, tmp_path / "direct")
    guarded = engine_copy(engine_root, tmp_path / "guarded")
    line, prompt_hook, compact_hook = registered(settings, guarded, store)
    hook_script = [sys.executable, str(direct / "scripts" / "hook-token-counter.py")]

    def direct_hook(stdin):
        return subprocess.run(hook_script, input=stdin, capture_output=True, timeout=60)

    steps = [
        (lambda: direct_hook(prompt_input("counter show")),
         lambda: run_hook(prompt_hook, guarded, prompt_input("counter show"))),
        (lambda: run_line(sw._base_command(direct, guarded=False), figures(used=60)),
         lambda: run_line(line, figures(used=60))),
        (lambda: direct_hook(prompt_input("hello")),
         lambda: run_hook(prompt_hook, guarded, prompt_input("hello"))),
        (lambda: direct_hook(COMPACTED),
         lambda: run_hook(compact_hook, guarded, COMPACTED)),
    ]
    outputs = []
    for run_direct, run_guarded in steps:
        a, b = run_direct(), run_guarded()
        assert (b.returncode, b.stdout, b.stderr) == (a.returncode, a.stdout, a.stderr)
        outputs.append(a.stdout)
    assert b"counter:" in outputs[1]                 # the line was shown, not empty
    assert all(out for out in outputs[:3])           # each step said something
    assert (guarded / "tmp" / "token-counter").is_dir()


def earlier_registration(own):
    """The registration `on` wrote before the guard, with the user's own
    status line wrapped."""
    hook = {"type": "command", "command": "python", "args": list(sw.HOOK_ARGS)}
    line = (sw._base_command(guarded=False)
            + f' {fw.OWN_FLAG} "{fw.encode_own(own)}"')
    return {"model": "opus", "statusLine": {"type": "command", "command": line},
            "hooks": {event: [{"hooks": [dict(hook)]}] for event in sw.HOOK_EVENTS}}


def test_61_on_brings_an_earlier_registration_to_the_guard(settings, store):
    own = {"type": "command", "command": "echo hello"}
    write_json(settings, earlier_registration(own))
    ok, message = sw.switch_on(settings, store=store)
    data = read_json(settings)
    assert ok and "already on" not in message
    assert data == {"model": "opus", "statusLine": sw.counter_statusline(own=own),
                    "hooks": {event: [{"hooks": [sw._counter_hook()]}]
                              for event in sw.HOOK_EVENTS}}
    assert "already on" in sw.switch_on(settings, store=store)[1]


def test_62_off_takes_out_an_earlier_registration(settings, store):
    own = {"type": "command", "command": "echo hello"}
    write_json(settings, earlier_registration(own))
    ok, _ = sw.switch_off(settings, store=store)
    assert ok and read_json(settings) == {"model": "opus", "statusLine": own}


FORGE_LINE = "print('forge line one')\nprint('forge line two')\n"


def test_63_the_forges_status_line_is_wrapped_and_given_back(engine_root, settings, store,
                                                             tmp_path):
    engine = engine_copy(engine_root, tmp_path / "engine")
    forge_line = engine / "scripts" / "forge-statusline.py"   # a stand-in, as the forge names it
    forge_line.write_text(FORGE_LINE, encoding="utf-8")
    own = {"type": "command", "command": f'python "{forge_line.resolve().as_posix()}"',
           "refreshInterval": 30}
    write_json(settings, {"statusLine": own})
    line, prompt_hook, _ = registered(settings, engine, store)
    assert "forge-statusline.py" not in line
    shown = run_hook(prompt_hook, engine, prompt_input("counter show"))
    assert shown.returncode == 0 and b"block" in shown.stdout
    out = run_line(line, figures())
    lines = out.stdout.decode("utf-8").splitlines()
    assert out.returncode == 0
    assert lines[0] == "forge line one"
    assert lines[1].startswith("forge line two" + fw.SEPARATOR + "counter: ")
    sw.switch_off(settings, engine=engine, store=store)
    assert read_json(settings)["statusLine"] == own


def test_64_the_wrapped_entrys_keys_stay_and_refreshes_change_nothing(settings, store):
    own = {"type": "command", "command": "echo hello", "refreshInterval": 30, "padding": 2}
    write_json(settings, {"statusLine": own})
    sw.switch_on(settings, store=store)
    entry = read_json(settings)["statusLine"]
    assert entry["refreshInterval"] == 30 and entry["padding"] == 2
    assert sw.own_statusline(entry) == own
    sw.switch_off(settings, store=store)
    assert read_json(settings)["statusLine"] == own

    def say(prompt):
        return fc.prompt(json.loads(prompt_input(prompt)), store)

    fc.statusline(figures(used=60), store)
    assert "over half" in say("hello")["systemMessage"]
    for _ in range(3):
        fc.statusline(figures(used=60), store)     # a timer's refresh: the same figures
    assert say("hello") is None
    assert say("counter reset")["decision"] == "block"
    fc.statusline(figures(used=60), store)
    assert say("hello") is None
    state = fc._read(store / f"{SID}.json")
    assert fc.level(state) == 1 and state["announced"] == 1


def test_the_guard_is_text_no_shell_reads_into():
    assert not set(sw.GUARD) & set("'\"$`\\!%\n")


def test_switch_script_runs_as_a_user_runs_it(engine_root, settings, tmp_path):
    out = subprocess.run([sys.executable, str(engine_root / "scripts" / "forge-counter.py"),
                          "off", "--settings", str(settings)], capture_output=True)
    assert out.returncode == 0 and b"already off" in out.stdout
