"""
The token counter's logic without Claude Code: the cases of SOL.0120
of projects/token-counter/40-solution-design.md 0.6, each judged by
the principal, numbered as there: the logic (1 to 20, 41, 42), the
switch (21 to 27, 43, 44) and the wrapping of the user's status line
(28 to 40). The status
line, the compaction and the prompt are driven through
forge_counter.py on a session file in a temporary directory; the two
scripts themselves are run as Claude Code runs them, to show that
they print what their event allows and never fail.
"""
import json
import subprocess
import sys

import pytest

import forge_counter as fc

SID = "test-session"


@pytest.fixture
def store(tmp_path):
    return tmp_path / "token-counter"


def refresh(store, used, size=200000, sid=SID):
    return fc.statusline(json.dumps({
        "session_id": sid,
        "context_window": {"used_percentage": used, "context_window_size": size},
    }), store)


def ask(store, text="hello", sid=SID):
    return fc.prompt({"session_id": sid, "hook_event_name": "UserPromptSubmit",
                      "prompt": text}, store)


def compact(store):
    fc.compacted({"session_id": SID, "hook_event_name": "PostCompact", "trigger": "manual"}, store)


def state(store):
    return json.loads((store / f"{SID}.json").read_text(encoding="utf-8"))


def said(out):
    return out["systemMessage"] if out else ""


def display_file(store):
    return store / fc.DISPLAY_FILE


# --- the milestones (SOL.0050) --------------------------------------

def test_01_crossing_half_announces_over_half(store):
    refresh(store, 49)
    assert ask(store) is None
    refresh(store, 55)
    assert "(over half)" in said(ask(store))


def test_02_within_over_half_nothing(store):
    refresh(store, 55)
    ask(store)
    refresh(store, 60)
    assert ask(store) is None


def test_03_compaction_from_roomy_announces_only_compacted(store):
    refresh(store, 40)
    ask(store)
    compact(store)
    message = said(ask(store))
    assert "(compacted)" in message and "(over half)" not in message


def test_04_after_first_compaction_the_share_sets_nothing(store):
    refresh(store, 40)
    compact(store)
    refresh(store, 30)
    ask(store)
    refresh(store, 60)
    assert ask(store) is None


def test_05_second_compaction_announces_compacted_twice(store):
    compact(store)
    refresh(store, 20)
    ask(store)
    compact(store)
    assert "(compacted twice)" in said(ask(store))


def test_06_read_again_nothing(store):
    refresh(store, 55)
    ask(store)
    assert ask(store) is None


# --- failures (SOL.0080) --------------------------------------------

def test_07_broken_json_empty_line_file_unchanged(store):
    refresh(store, 30)
    before = (store / f"{SID}.json").read_bytes()
    assert fc.statusline("{not json", store) == ""
    assert (store / f"{SID}.json").read_bytes() == before


def test_08_no_session_file_hook_silent(store):
    assert ask(store) is None
    assert not store.exists()


def test_09_three_prompts_without_refresh_warn_once(store):
    refresh(store, 10)
    assert ask(store) is None
    assert ask(store) is None
    assert said(ask(store)) == fc.WARNING
    assert ask(store) is None


# --- the reset (SOL.0080) -------------------------------------------

def test_10_reset_empties_the_figures_and_keeps_the_compactions(store):
    refresh(store, 55)
    ask(store)
    compact(store)
    refresh(store, 8)
    ask(store)
    ask(store)
    ask(store)                     # the warning given
    ask(store, "counter show")
    before = state(store)
    ask(store, "counter reset")
    after = state(store)
    assert after["used"] is None and after["size"] is None
    assert after["prompts_since_refresh"] == 0 and after["warned"] is False
    assert after["compactions"] == before["compactions"] == 1
    assert after["baselines"] == before["baselines"] == [8.0]
    assert after["announced"] == before["announced"] == 2
    assert fc.displayed(store) is True


def test_11_compaction_counted_while_figures_do_not_come(store):
    refresh(store, 70)
    assert "(over half)" in said(ask(store))
    fc.statusline("{broken", store)
    ask(store)
    assert said(ask(store)) == fc.WARNING
    assert state(store)["used"] == 70
    compact(store)
    assert "(compacted)" in said(ask(store))


def test_12_commands_carried_out_and_blocked(store):
    refresh(store, 55)
    ask(store)
    out = ask(store, "counter show")
    assert out["decision"] == "block"
    assert fc.displayed(store) is True
    assert refresh(store, 56).startswith("counter: over half")
    compact(store)
    out = ask(store, "counter reset")
    assert out["decision"] == "block"
    assert state(store)["used"] is None and state(store)["compactions"] == 1


@pytest.mark.parametrize("text", ["counter is broken?", "tell me about the counter show"])
def test_13_not_a_command_passes_to_claude(store, text):
    refresh(store, 10)
    assert ask(store, text) is None


def test_14_command_that_changes_nothing_says_the_state(store):
    out = ask(store, "counter reset")
    assert out == {"decision": "block", "reason": "Context window counter: nothing to reset."}
    assert not (store / f"{SID}.json").exists()
    out = ask(store, "counter hide")
    assert out["decision"] == "block" and "already hidden" in out["reason"]
    refresh(store, 10)
    out = ask(store, "counter hide")
    assert out["decision"] == "block" and "already hidden" in out["reason"]


def test_15_after_reset_over_half_is_not_announced_again(store):
    refresh(store, 55)
    assert "(over half)" in said(ask(store))
    ask(store, "counter reset")
    refresh(store, 55)
    assert ask(store) is None


def test_16_after_reset_the_next_compaction_tells_the_truth(store):
    refresh(store, 30)
    compact(store)
    refresh(store, 5)
    assert "(compacted)" in said(ask(store))
    ask(store, "counter reset")
    compact(store)
    assert "(compacted twice)" in said(ask(store))


# --- display across sessions (SOL.0020, SOL.0090) -------------------

def test_17_show_in_one_session_holds_in_a_new_one(store):
    refresh(store, 10, sid="session-a")
    ask(store, "counter show", sid="session-a")
    assert not (store / "session-b.json").exists()
    assert refresh(store, 12, sid="session-b").startswith("counter: roomy")


def test_18_no_display_file_empty_line(store):
    assert refresh(store, 10) == ""
    assert not display_file(store).exists()


def test_19_broken_display_file_empty_line_no_failure(store):
    store.mkdir(parents=True)
    display_file(store).write_text("{broken", encoding="utf-8")
    assert refresh(store, 10) == ""


def test_20_show_makes_a_broken_display_file_whole(store):
    store.mkdir(parents=True)
    display_file(store).write_text("{broken", encoding="utf-8")
    ask(store, "counter show")
    assert json.loads(display_file(store).read_text(encoding="utf-8")) == {"display": True}


# --- the switch (SOL.0060) ------------------------------------------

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
            for h in group["hooks"] if h.get("args") == fc.HOOK_ARGS]


def test_21_on_registers_the_status_line_and_both_hooks(settings, store):
    write_json(settings, {"model": "opus"})
    ok, _ = fc.switch_on(settings, store=store)
    data = read_json(settings)
    assert ok
    assert fc.is_counter_statusline(data["statusLine"])
    assert len(counter_hooks(data, "UserPromptSubmit")) == 1
    assert len(counter_hooks(data, "PostCompact")) == 1


def test_22_on_keeps_a_backup_of_the_settings(settings, store):
    write_json(settings, {"model": "opus"})
    before = settings.read_bytes()
    fc.switch_on(settings, store=store)
    assert (store / fc.BACKUP_FILE).read_bytes() == before


def test_23_broken_settings_refused_and_unchanged(settings, store):
    settings.parent.mkdir(parents=True)
    settings.write_text('{"model": "opus",', encoding="utf-8")
    before = settings.read_bytes()
    ok, message = fc.switch_on(settings, store=store)
    assert not ok and "not valid JSON" in message
    assert settings.read_bytes() == before


def test_24_off_keeps_what_the_user_changed_meanwhile(settings, store):
    own = {"type": "command", "command": "echo hello"}
    write_json(settings, {"model": "opus", "statusLine": own})
    fc.switch_on(settings, store=store)
    data = read_json(settings)
    data["model"] = "sonnet"
    write_json(settings, data)
    fc.switch_off(settings, store=store)
    data = read_json(settings)
    assert data == {"model": "sonnet", "statusLine": own}


def test_25_on_without_a_settings_file_creates_it(settings, store):
    assert not settings.exists()
    fc.switch_on(settings, store=store)
    assert fc.is_counter_statusline(read_json(settings)["statusLine"])


def test_26_on_twice_is_the_same_as_once(settings, store):
    write_json(settings, {"statusLine": {"type": "command", "command": "echo hello"}})
    fc.switch_on(settings, store=store)
    once = settings.read_bytes()
    ok, message = fc.switch_on(settings, store=store)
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
    fc.switch_on(settings, store=store)
    data = read_json(settings)
    assert data["model"] == "opus"
    assert data["permissions"] == before["permissions"]
    assert data["hooks"]["PreToolUse"] == [other_hook]
    assert data["hooks"]["UserPromptSubmit"][0] == other_hook


def test_43_on_keeps_the_files_indentation(settings, store):
    settings.parent.mkdir(parents=True)
    settings.write_text('{\n\t"model": "opus"\n}\n', encoding="utf-8")
    fc.switch_on(settings, store=store)
    text = settings.read_text(encoding="utf-8")
    assert '\n\t"model": "opus"' in text and "\n  " not in text


def test_44_on_then_off_leaves_no_trace(settings, store):
    settings.parent.mkdir(parents=True)
    original = b'{ "model" : "opus",\r\n    "permissions": {"allow": []} }'
    settings.write_bytes(original)
    fc.switch_on(settings, store=store)
    assert settings.read_bytes() != original
    fc.switch_off(settings, store=store)
    assert settings.read_bytes() == original


def test_on_keeps_line_endings_and_byte_order_mark(settings, store):
    settings.parent.mkdir(parents=True)
    settings.write_bytes(b'\xef\xbb\xbf{\r\n  "model": "opus"\r\n}\r\n')
    fc.switch_on(settings, store=store)
    raw = settings.read_bytes()
    assert raw.startswith(b"\xef\xbb\xbf")
    assert raw.count(b"\n") == raw.count(b"\r\n") and raw.endswith(b"\r\n")


def test_on_then_off_without_a_file_leaves_none(settings, store):
    fc.switch_on(settings, store=store)
    fc.switch_off(settings, store=store)
    assert not settings.exists()


def test_switch_script_runs_as_a_user_runs_it(engine_root, settings, tmp_path):
    out = subprocess.run([sys.executable, str(engine_root / "scripts" / "forge-counter.py"),
                          "off", "--settings", str(settings)], capture_output=True)
    assert out.returncode == 0 and b"already off" in out.stdout


# --- the wrapper (SOL.0170) -----------------------------------------

PY = f'"{__import__("pathlib").Path(sys.executable).as_posix()}"'


def figures(used=10, size=200000):
    return json.dumps({"session_id": SID, "context_window": {
        "used_percentage": used, "context_window_size": size}}).encode("utf-8")


def user_script(folder, body, name="status.py"):
    folder.mkdir(parents=True, exist_ok=True)
    script = folder / name
    script.write_text(body, encoding="utf-8")
    return script


def own_status_line(store, command):
    fc._write(store / fc.PREVIOUS_FILE, {"statusLine": {"type": "command", "command": command}})


HELLO = "print('hello')\n"


def test_28_own_line_then_the_counters_part(store, tmp_path):
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", HELLO).as_posix()}"')
    ask(store, "counter show")
    line = fc.wrapped_line(figures(), store)
    assert line == "hello | counter: roomy · 10% of 200k context window full"


def test_29_hidden_counter_shows_the_own_line_alone(store, tmp_path):
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", HELLO).as_posix()}"')
    assert fc.wrapped_line(figures(), store) == "hello"


def test_30_no_own_line_the_counters_part_alone(store):
    ask(store, "counter show")
    assert fc.wrapped_line(figures(), store).startswith("counter: roomy")


def test_31_own_line_receives_the_same_json(store, tmp_path):
    seen = tmp_path / "seen.json"
    body = ("import sys\n"
            f"open(r'{seen}', 'wb').write(sys.stdin.buffer.read())\n"
            "print('ok')\n")
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", body).as_posix()}"')
    sent = figures(33)
    fc.wrapped_line(sent, store)
    assert seen.read_bytes() == sent


def test_32_slow_own_line_leaves_the_counter_alone(store, tmp_path):
    import time
    body = "import time\ntime.sleep(8)\nprint('late')\n"
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", body).as_posix()}"')
    ask(store, "counter show")
    start = time.monotonic()
    line = fc.wrapped_line(figures(), store)
    assert line.startswith("counter: roomy") and "late" not in line
    assert time.monotonic() - start < 4


def test_33_failing_own_line_leaves_the_counter_alone(store, tmp_path):
    body = "import sys\nprint('broken')\nsys.exit(1)\n"
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", body).as_posix()}"')
    ask(store, "counter show")
    assert fc.wrapped_line(figures(), store).startswith("counter: roomy")


def test_34_silent_own_line_leaves_the_counter_alone(store, tmp_path):
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", "pass\n").as_posix()}"')
    ask(store, "counter show")
    assert fc.wrapped_line(figures(), store).startswith("counter: roomy")


def test_35_failing_own_line_the_counter_ends_without_error(store, tmp_path, monkeypatch,
                                                            load_script, capsysbinary):
    import io
    body = "import sys\nsys.exit(3)\n"
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", body).as_posix()}"')
    script = load_script("forge-statusline")
    monkeypatch.setattr(fc, "STORE", store)
    monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(figures())))
    assert script.main() is None
    assert capsysbinary.readouterr().out == b"\n"


def test_36_on_twice_then_off_brings_the_own_line_back(settings, store):
    own = {"type": "command", "command": "echo hello"}
    write_json(settings, {"statusLine": own})
    fc.switch_on(settings, store=store)
    fc.switch_on(settings, store=store)
    fc.switch_off(settings, store=store)
    assert read_json(settings)["statusLine"] == own


def test_37_own_line_with_and_runs_whole(store, tmp_path):
    folder = tmp_path / "u"
    user_script(folder, HELLO)
    own_status_line(store, f'cd "{folder.as_posix()}" && {PY} status.py')
    assert fc.wrapped_line(figures(), store) == "hello"


def test_38_own_line_in_a_folder_with_a_space(store, tmp_path):
    script = user_script(tmp_path / "my status line", HELLO)
    own_status_line(store, f'{PY} "{script.as_posix()}"')
    assert fc.wrapped_line(figures(), store) == "hello"


def test_39_a_script_named_like_the_counters_is_the_users(settings, store, tmp_path):
    mine = user_script(tmp_path / "other", "print('mine')\n", name="forge-statusline.py")
    own = {"type": "command", "command": f'{PY} "{mine.as_posix()}"'}
    write_json(settings, {"statusLine": own})
    fc.switch_on(settings, store=store)
    assert fc.previous_statusline(store) == own
    assert fc.wrapped_line(figures(), store) == "mine"


def test_40_off_leaves_a_status_line_set_meanwhile(settings, store):
    write_json(settings, {"statusLine": {"type": "command", "command": "echo hello"}})
    fc.switch_on(settings, store=store)
    data = read_json(settings)
    meanwhile = {"type": "command", "command": "echo other"}
    data["statusLine"] = meanwhile
    write_json(settings, data)
    fc.switch_off(settings, store=store)
    assert read_json(settings)["statusLine"] == meanwhile


def test_own_line_is_not_run_again_from_inside_itself(store, tmp_path, monkeypatch):
    own_status_line(store, f'{PY} "{user_script(tmp_path / "u", HELLO).as_posix()}"')
    monkeypatch.setenv(fc.WRAPPED, "1")
    assert fc.wrapped_line(figures(), store) == ""


# --- the look (SOL.0010, SOL.0090) ----------------------------------

def test_41_the_line_reads_as_designed(store):
    ask(store, "counter show")
    refresh(store, 40, size=1000000)
    compact(store)
    assert refresh(store, 7, size=1000000) == "counter: compacted · 7% of 1M context window full"


def test_42_answers_begin_with_the_counters_name(store):
    out = ask(store, "counter hide")
    assert out["reason"].startswith("Context window counter:")


# --- the lock (SOL.0160) --------------------------------------------

@pytest.mark.parametrize("round_", range(30))
def test_concurrent_writes_are_not_lost(store, round_):
    """Compactions and refreshes meeting at once lose none of the
    compactions. Thirty rounds, since on Windows the loss came in about
    one round in thirty: a lock still being deleted was taken for no
    lock at all (forge_counter.py, THE LOCK)."""
    import threading
    refresh(store, 10)
    workers = [threading.Thread(target=compact, args=(store,)) for _ in range(10)]
    workers += [threading.Thread(target=refresh, args=(store, 20)) for _ in range(10)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    assert state(store)["compactions"] == 10
    assert not (store / f"{SID}.json.lock").exists()


def test_stale_lock_is_taken_over(store, monkeypatch):
    refresh(store, 10)
    lock = store / f"{SID}.json.lock"
    lock.write_text("")
    monkeypatch.setattr(fc, "LOCK_STALE", -1.0)
    compact(store)
    assert state(store)["compactions"] == 1
    assert not lock.exists()


def test_a_session_cannot_be_the_display_file(store):
    assert refresh(store, 10, sid="display") == ""
    assert not display_file(store).exists()


# --- the scripts as Claude Code runs them ---------------------------

def run(engine_root, name, stdin):
    return subprocess.run([sys.executable, str(engine_root / "scripts" / f"{name}.py")],
                          input=stdin.encode("utf-8"), capture_output=True)


@pytest.mark.parametrize("stdin", ["", "{broken", "[]", json.dumps({"session_id": "../x"})])
def test_scripts_never_fail_on_broken_input(engine_root, stdin):
    line = run(engine_root, "forge-statusline", stdin)
    assert line.returncode == 0 and line.stdout.strip() == b""
    hook = run(engine_root, "hook-token-counter", stdin)
    assert hook.returncode == 0 and hook.stdout == b""


def test_hook_prints_only_json(engine_root):
    hook = run(engine_root, "hook-token-counter", json.dumps({
        "session_id": "token-counter-test-unknown-session",
        "hook_event_name": "UserPromptSubmit", "prompt": "hello"}))
    assert hook.returncode == 0 and hook.stdout == b""
