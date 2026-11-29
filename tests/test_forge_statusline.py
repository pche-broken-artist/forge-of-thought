"""
forge-statusline: the project and the thread read from the commands
typed (POS.2090), and the line never blank on an input it cannot read.
The projects are directories of a temporary folder; the live engine's
projects are never read.
"""
import json
import subprocess
import sys

import pytest


@pytest.fixture
def script(load_script):
    return load_script("forge-statusline")


@pytest.fixture
def projects(tmp_path):
    for slug in ("alpha", "beta"):
        (tmp_path / slug).mkdir()
    return tmp_path


def typed(command, args):
    return (f'{{"content":"<command-name>/{command}</command-name>\\n'
            f'<command-message>{command}</command-message>\\n'
            f'<command-args>{args}</command-args>"}}\n')


def test_forge_names_the_project_in_either_place(script, projects):
    assert script.focus(typed("forge", "alpha"), None, None, projects) == ("alpha", None)
    assert script.focus(typed("forge", "intent beta"), None, None, projects) == ("beta", None)


def test_a_word_that_is_no_project_is_ignored(script, projects):
    text = typed("forge", "intent") + typed("forge", "..") + typed("forge", "gamma")
    assert script.focus(text, "alpha", None, projects) == ("alpha", None)


def test_thread_with_an_id_is_taken_up_and_without_one_let_go(script, projects):
    text = typed("thread", "alpha THR.0970")
    assert script.focus(text, None, None, projects) == ("alpha", "THR.0970")
    assert script.focus(text + typed("thread", "alpha"), None, None, projects) == ("alpha", None)


def test_a_new_project_lets_the_thread_go(script, projects):
    assert script.focus(typed("forge", "beta"), "alpha", "THR.0970", projects) == ("beta", None)
    assert script.focus(typed("forge", "alpha"), "alpha", "THR.0970", projects) == ("alpha", "THR.0970")


def test_other_commands_are_not_read(script, projects):
    assert script.focus(typed("save", "beta"), "alpha", None, projects) == ("alpha", None)


def test_on_into_a_missing_file_and_beside_other_keys(script, tmp_path):
    s = tmp_path / ".claude" / "settings.local.json"
    assert script.switch(True, s)[0] == 0
    assert "forge-statusline.py" in json.loads(s.read_text(encoding="utf-8"))["statusLine"]["command"]
    s.write_text('{"model": "fable"}', encoding="utf-8")
    assert script.switch(True, s)[0] == 0
    data = json.loads(s.read_text(encoding="utf-8"))
    assert data["model"] == "fable" and "statusLine" in data


def test_on_twice_says_it_is_on(script, tmp_path):
    s = tmp_path / "settings.local.json"
    script.switch(True, s)
    before = s.read_text(encoding="utf-8")
    code, text = script.switch(True, s)
    assert code == 0 and "already on" in text and s.read_text(encoding="utf-8") == before


def test_a_status_line_of_ones_own_is_left_without_replace(script, tmp_path):
    s = tmp_path / "settings.local.json"
    own = '{"statusLine": {"type": "command", "command": "mine.sh"}}'
    s.write_text(own, encoding="utf-8")
    for on in (True, False):
        code, text = script.switch(on, s)
        assert code == 1 and "mine.sh" in text and s.read_text(encoding="utf-8") == own
    code, text = script.switch(True, s, replace=True)
    assert code == 0 and "It replaced: mine.sh" in text
    assert "forge-statusline.py" in json.loads(s.read_text(encoding="utf-8"))["statusLine"]["command"]


def test_off_removes_the_status_line_only(script, tmp_path):
    s = tmp_path / "settings.local.json"
    s.write_text('{"model": "fable"}', encoding="utf-8")
    script.switch(True, s)
    assert script.switch(False, s)[0] == 0
    assert json.loads(s.read_text(encoding="utf-8")) == {"model": "fable"}
    assert "No status line" in script.switch(False, s)[1]


def test_a_file_that_is_no_json_is_left(script, tmp_path):
    s = tmp_path / "settings.local.json"
    s.write_text("{broken", encoding="utf-8")
    assert script.switch(True, s)[0] == 1 and s.read_text(encoding="utf-8") == "{broken"


@pytest.mark.parametrize("stdin", [b"", b"not json", '{"session_name": "čténí"}'.encode("cp1250")])
def test_the_line_is_printed_on_any_input(engine_root, stdin):
    r = subprocess.run([sys.executable, str(engine_root / "scripts" / "forge-statusline.py")],
                       input=stdin, capture_output=True, timeout=60)
    out = r.stdout.decode("utf-8")
    assert r.returncode == 0 and "⚒" in out and "failed" not in out
