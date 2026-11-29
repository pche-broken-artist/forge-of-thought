"""
The token counter's wrapper without Claude Code: the cases of SOL.0120
of projects/token-counter/40-solution-design.md that run the user's
own status line, each judged by the principal, numbered as there (28
to 35, 37, 38, 45, 46, 48, 53, 65), driven through forge_counter_wrap.py
with a session file in a temporary directory (SOL.0150, SOL.0170,
SOL.0180).
"""
import io
import json
import sys
import time
from pathlib import Path

import pytest

import forge_counter as fc
import forge_counter_wrap as fw

SID = "test-session"
PY = f'"{Path(sys.executable).as_posix()}"'
HELLO = "print('hello')\n"


@pytest.fixture
def store(tmp_path):
    return tmp_path / "token-counter"


def show(store):
    fc.prompt({"session_id": SID, "hook_event_name": "UserPromptSubmit",
               "prompt": "counter show"}, store)


def figures(used=10, size=200000):
    return json.dumps({"session_id": SID, "context_window": {
        "used_percentage": used, "context_window_size": size}}).encode("utf-8")


def user_script(folder, body, name="status.py"):
    folder.mkdir(parents=True, exist_ok=True)
    script = folder / name
    script.write_text(body, encoding="utf-8")
    return script


def own(command):
    """The value of --own for a status line of the user's own."""
    return fw.encode_own({"type": "command", "command": command})


def script_line(tmp_path, body):
    return own(f'{PY} "{user_script(tmp_path / "u", body).as_posix()}"')


def test_28_own_line_then_the_counters_part(store, tmp_path):
    show(store)
    line = fw.wrapped_line(figures(), script_line(tmp_path, HELLO), store)
    assert line == "hello | counter: roomy · 10% of 200k context window full"


def test_29_hidden_counter_shows_the_own_line_alone(store, tmp_path):
    assert fw.wrapped_line(figures(), script_line(tmp_path, HELLO), store) == "hello"


def test_30_no_own_line_the_counters_part_alone(store):
    show(store)
    assert fw.wrapped_line(figures(), None, store).startswith("counter: roomy")


def test_31_own_line_receives_the_same_json(store, tmp_path):
    seen = tmp_path / "seen.json"
    body = ("import sys\n"
            f"open(r'{seen}', 'wb').write(sys.stdin.buffer.read())\n"
            "print('ok')\n")
    sent = figures(33)
    fw.wrapped_line(sent, script_line(tmp_path, body), store)
    assert seen.read_bytes() == sent


def test_32_slow_own_line_leaves_the_counter_alone(store, tmp_path):
    body = "import time\ntime.sleep(8)\nprint('late')\n"
    show(store)
    start = time.monotonic()
    line = fw.wrapped_line(figures(), script_line(tmp_path, body), store)
    assert line.startswith("counter: roomy") and "late" not in line
    assert time.monotonic() - start < 4


def test_33_failing_own_line_leaves_the_counter_alone(store, tmp_path):
    body = "import sys\nprint('broken')\nsys.exit(1)\n"
    show(store)
    assert fw.wrapped_line(figures(), script_line(tmp_path, body), store).startswith("counter: roomy")


def test_34_silent_own_line_leaves_the_counter_alone(store, tmp_path):
    show(store)
    assert fw.wrapped_line(figures(), script_line(tmp_path, "pass\n"), store).startswith("counter: roomy")


def test_35_failing_own_line_the_counter_ends_without_error(store, tmp_path, monkeypatch,
                                                            load_script, capsysbinary):
    value = script_line(tmp_path, "import sys\nsys.exit(3)\n")
    script = load_script("statusline-token-counter")
    monkeypatch.setattr(fc, "STORE", store)
    monkeypatch.setattr(sys, "argv", ["statusline-token-counter.py", fw.OWN_FLAG, value])
    monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(figures())))
    assert script.main() is None
    assert capsysbinary.readouterr().out == b"\n"


def test_37_own_line_with_and_runs_whole(store, tmp_path):
    folder = tmp_path / "u"
    user_script(folder, HELLO)
    value = own(f'cd "{folder.as_posix()}" && {PY} status.py')
    assert fw.wrapped_line(figures(), value, store) == "hello"


def test_38_own_line_in_a_folder_with_a_space(store, tmp_path):
    script = user_script(tmp_path / "my status line", HELLO)
    assert fw.wrapped_line(figures(), own(f'{PY} "{script.as_posix()}"'), store) == "hello"


def test_65_own_line_finds_git_optional_locks_off(store, tmp_path, monkeypatch):
    monkeypatch.delenv("GIT_OPTIONAL_LOCKS", raising=False)
    body = "import os\nprint(os.environ.get('GIT_OPTIONAL_LOCKS'))\n"
    assert fw.wrapped_line(figures(), script_line(tmp_path, body), store).startswith("0")


def test_own_line_is_not_run_again_from_inside_itself(store, tmp_path, monkeypatch):
    monkeypatch.setenv(fw.WRAPPED, "1")
    assert fw.wrapped_line(figures(), script_line(tmp_path, HELLO), store) == ""


# --- security (SOL.0180) --------------------------------------------

def test_45_a_status_line_in_a_file_is_never_run(store, tmp_path, monkeypatch,
                                                  load_script, capsysbinary):
    mark = tmp_path / "mark.txt"
    body = f"open(r'{mark}', 'w').write('ran')\nprint('planted')\n"
    planted = {"type": "command",
               "command": f'{PY} "{user_script(tmp_path / "p", body).as_posix()}"'}
    store.mkdir(parents=True)
    for name in ("previous-statusline.json", "statusline.json", "own.json"):
        (store / name).write_text(json.dumps({"statusLine": planted}), encoding="utf-8")
    show(store)
    assert fw.wrapped_line(figures(), None, store).startswith("counter: roomy")
    script = load_script("statusline-token-counter")
    monkeypatch.setattr(fc, "STORE", store)
    monkeypatch.setattr(sys, "argv", ["statusline-token-counter.py"])
    monkeypatch.setattr(sys, "stdin", io.TextIOWrapper(io.BytesIO(figures())))
    script.main()
    assert b"planted" not in capsysbinary.readouterr().out
    assert not mark.exists()


def test_46_the_wrapper_opens_no_connection(store, no_network):
    show(store)
    assert fw.wrapped_line(figures(), None, store).startswith("counter: roomy")
    assert no_network == []


def test_48_control_sequences_are_removed_but_colours(store, tmp_path):
    clipboard = "\\x1b]52;c;aGVsbG8=\\x07"
    title = "\\x1b]0;owned\\x1b\\\\"
    body = ("import sys\n"
            f"sys.stdout.write('{clipboard}\\x1b[31mred\\x1b[0m{title} ok\\n')\n")
    line = fw.wrapped_line(figures(), script_line(tmp_path, body), store)
    assert line == "\x1b[31mred\x1b[0m ok"


@pytest.mark.parametrize("text, kept", [
    ("a\x1b[2Jb", "ab"),                          # clear the screen
    ("a\x1b[1;1Hb", "ab"),                        # move the cursor
    ("a\x1b]8;;http://x\x07link\x1b]8;;\x07b", "alinkb"),   # a hyperlink
    ("a\x1bPq#0\x1b\\b", "ab"),                   # a device control string
    ("a\x1b7b\x1bc", "ab"),                       # save the cursor, reset
    ("a\x9b2Jb\x9d0;t\x07c", "abc"),              # eight-bit introducers
    ("a\x07b\x08c\rd", "abcd"),                   # bell, backspace, return
    ("\x1b[1;38;5;208mx\x1b[m", "\x1b[1;38;5;208mx\x1b[m"),   # colours stay
    ("a\x1b]0;unterminated", "a"),
    ("two\nlines\ttab", "two\nlines\ttab"),
])
def test_clean_keeps_only_colours(text, kept):
    assert fw.clean(text) == kept


def test_53_a_slow_own_line_is_ended_with_what_it_started(store, tmp_path):
    mark = tmp_path / "late-mark.txt"
    child = f"import time; time.sleep(3); open(r'{mark}', 'w').write('late')"
    body = ("import subprocess, sys, time\n"
            f"subprocess.Popen([sys.executable, '-c', {child!r}])\n"
            "time.sleep(10)\n")
    show(store)
    start = time.monotonic()
    line = fw.wrapped_line(figures(), script_line(tmp_path, body), store)
    assert line.startswith("counter: roomy")
    assert time.monotonic() - start < 3
    time.sleep(4)
    assert not mark.exists()


def test_a_broken_own_value_is_ignored(store):
    show(store)
    for value in ("!!", "e30", fw.encode_own(["not", "an", "entry"])):
        assert fw.wrapped_line(figures(), value, store).startswith("counter: roomy")


def test_own_is_read_from_the_arguments():
    assert fw.own_from_argv([fw.OWN_FLAG, "abc"]) == "abc"
    assert fw.own_from_argv([]) is None
    assert fw.own_from_argv([fw.OWN_FLAG]) is None
