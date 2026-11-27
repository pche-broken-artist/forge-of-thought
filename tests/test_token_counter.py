"""
The token counter's logic without Claude Code: the fourteen cases of
SOL.0120 of projects/token-counter/40-solution-design.md, each judged
by the principal on 2026-11-27, numbered as there. The status line,
the compaction and the prompt are driven through forge_counter.py on
a session file in a temporary directory; the two scripts themselves
are run once each, as Claude Code runs them, to show that they print
what their event allows and never fail.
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


def refresh(store, used, size=200000):
    return fc.statusline(json.dumps({
        "session_id": SID,
        "context_window": {"used_percentage": used, "context_window_size": size},
    }), store)


def ask(store, text="hello"):
    return fc.prompt({"session_id": SID, "hook_event_name": "UserPromptSubmit",
                      "prompt": text}, store)


def compact(store):
    fc.compacted({"session_id": SID, "hook_event_name": "PostCompact", "trigger": "manual"}, store)


def state(store):
    return json.loads((store / f"{SID}.json").read_text(encoding="utf-8"))


def said(out):
    return out["systemMessage"] if out else ""


def test_01_crossing_half_announces_little(store):
    refresh(store, 49)
    assert ask(store) is None
    refresh(store, 55)
    assert "(little)" in said(ask(store))


def test_02_within_little_nothing(store):
    refresh(store, 55)
    ask(store)
    refresh(store, 60)
    assert ask(store) is None


def test_03_compaction_from_least_announces_only_a_lot(store):
    refresh(store, 40)
    ask(store)
    compact(store)
    message = said(ask(store))
    assert "(a lot)" in message and "(little)" not in message


def test_04_after_first_compaction_the_share_sets_nothing(store):
    refresh(store, 40)
    compact(store)
    refresh(store, 30)
    ask(store)
    refresh(store, 60)
    assert ask(store) is None


def test_05_second_compaction_announces_most(store):
    compact(store)
    refresh(store, 20)
    ask(store)
    compact(store)
    assert "(most)" in said(ask(store))


def test_06_read_again_nothing(store):
    refresh(store, 55)
    ask(store)
    assert ask(store) is None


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


def test_10_after_reset_little_announced_again(store):
    refresh(store, 55)
    ask(store)
    ask(store, "counter reset")
    refresh(store, 55)
    assert "(little)" in said(ask(store))


def test_11_compaction_counted_while_figures_do_not_come(store):
    refresh(store, 70)
    assert "(little)" in said(ask(store))
    fc.statusline("{broken", store)
    ask(store)
    assert said(ask(store)) == fc.WARNING
    assert state(store)["used"] == 70
    compact(store)
    assert "(a lot)" in said(ask(store))


def test_12_commands_carried_out_and_blocked(store):
    refresh(store, 55)
    ask(store)
    out = ask(store, "counter show")
    assert out["decision"] == "block"
    assert state(store)["display"] is True
    assert refresh(store, 56).startswith("counter: little 56%")
    out = ask(store, "counter reset")
    assert out["decision"] == "block"
    emptied = state(store)
    assert emptied["used"] is None and emptied["announced"] == 0 and emptied["compactions"] == 0


@pytest.mark.parametrize("text", ["counter is broken?", "tell me about the counter show"])
def test_13_not_a_command_passes_to_claude(store, text):
    refresh(store, 10)
    assert ask(store, text) is None


def test_14_command_that_changes_nothing_says_the_state(store):
    out = ask(store, "counter reset")
    assert out == {"decision": "block", "reason": "Counter: nothing to reset."}
    assert not (store / f"{SID}.json").exists()
    out = ask(store, "counter hide")
    assert out["decision"] == "block" and "already hidden" in out["reason"]
    refresh(store, 10)
    out = ask(store, "counter hide")
    assert out["decision"] == "block" and "already hidden" in out["reason"]


def test_concurrent_writes_are_not_lost(store):
    """The lock (forge_counter.py, THE LOCK): compactions and refreshes
    meeting at once lose none of the compactions."""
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


# --- the scripts as Claude Code runs them ---------------------------

def run(engine_root, name, stdin):
    return subprocess.run([sys.executable, str(engine_root / "scripts" / f"{name}.py")],
                          input=stdin, capture_output=True, text=True, encoding="utf-8")


@pytest.mark.parametrize("stdin", ["", "{broken", "[]", json.dumps({"session_id": "../x"})])
def test_scripts_never_fail_on_broken_input(engine_root, stdin):
    line = run(engine_root, "forge-statusline", stdin)
    assert line.returncode == 0 and line.stdout.strip() == ""
    hook = run(engine_root, "hook-token-counter", stdin)
    assert hook.returncode == 0 and hook.stdout == ""


def test_hook_prints_only_json(engine_root):
    hook = run(engine_root, "hook-token-counter", json.dumps({
        "session_id": "token-counter-test-unknown-session",
        "hook_event_name": "UserPromptSubmit", "prompt": "hello"}))
    assert hook.returncode == 0 and hook.stdout == ""
