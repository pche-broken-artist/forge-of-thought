"""
The scripts that run without asking (scripts/hook-scripts.py): the
shared settings let `python scripts/*` through, and the hook asks where
such a script is not one of the engine's scripts/ folder or not in git
as committed. The judgement over a command with git stood in for, then
the hook on a throwaway engine under git.
"""
import json
import os
import shutil
import subprocess
import sys

import pytest

from conftest import git, identity


@pytest.fixture
def judge(load_script, tmp_path):
    """judge over an engine in tmp_path whose committed scripts are
    `forge-status.py` and `forge-save.py`; returns judge(command, cwd)."""
    hook = load_script("hook-scripts")
    (tmp_path / "scripts").mkdir()
    (tmp_path / "tmp").mkdir()
    seen = {"forge-status.py", "forge-save.py"}

    def known(path, engine):
        return path.name in seen

    return lambda command, cwd=tmp_path, tool="Bash": hook.judge(command, cwd, tmp_path, known, tool)


@pytest.mark.parametrize("command,verdict", [
    ("python scripts/forge-status.py", None),
    ("python scripts/forge-save.py forge -m \"x\"", None),
    ("python -X utf8 scripts/forge-status.py --remote", None),
    ("python scripts/mine.py", "ask"),                                    # not committed
    ("python scripts/../tmp/mine.py", "ask"),                             # leaves scripts/
    ("python3 ./scripts/mine.py", "ask"),
    ("python.exe scripts/mine.py", "ask"),
    ("python scripts/forge-status.py && python scripts/mine.py", "ask"),  # any part
    ("MSYS_NO_PATHCONV=1 python scripts/mine.py", "ask"),
    ("python -m pytest -q tests/test_hook_scripts.py", None),            # no script file
    ("python -c \"print('scripts/x.py')\"", None),
    ("python tests/scripts/mine.py", None),                               # not the form the rule lets through
    ("ls scripts/", None),
    ("python scripts/mine.py 'open", "ask"),                              # cannot be read
])
def test_the_hook_asks_for_a_script_not_seen(judge, command, verdict):
    got, reason = judge(command)
    assert got == verdict, reason
    if got:
        assert "scripts" in reason


@pytest.mark.parametrize("command,verdict", [
    ("python scripts\\forge-status.py", None),
    ("python scripts\\..\\tmp\\mine.py", "ask"),
    ("python scripts\\mine.py", "ask"),
])
def test_a_backslash_in_powershell_is_a_path(judge, command, verdict):
    got, reason = judge(command, tool="PowerShell")
    assert got == verdict, reason


def test_a_script_run_from_another_folder_is_not_the_engines(judge, tmp_path):
    other = tmp_path / "tmp"
    got, reason = judge("python scripts/forge-status.py", other)
    assert got == "ask" and "not a script of the engine" in reason


def test_the_hook_reads_git_in_a_throwaway_engine(engine_root, tmp_path, git_env):
    engine = tmp_path / "engine"
    (engine / "scripts").mkdir(parents=True)
    shutil.copy(engine_root / "scripts" / "hook-scripts.py", engine / "scripts")
    (engine / "scripts" / "seen.py").write_text("print('seen')\n", encoding="utf-8")
    (engine / "scripts" / "changed.py").write_text("print('one')\n", encoding="utf-8")
    git(["init", "-q", "-b", "main"], engine, git_env)
    identity(engine, git_env)
    git(["add", "-A"], engine, git_env)
    git(["commit", "-q", "-m", "scripts"], engine, git_env)
    (engine / "scripts" / "changed.py").write_text("print('two')\n", encoding="utf-8")
    (engine / "scripts" / "new.py").write_text("print('new')\n", encoding="utf-8")

    def ask(command, tool="Bash"):
        hook = json.dumps({"tool_name": tool, "tool_input": {"command": command}, "cwd": str(engine)})
        r = subprocess.run([sys.executable, str(engine / "scripts" / "hook-scripts.py")],
                           input=hook.encode("utf-8"), capture_output=True, env={**os.environ, **git_env})
        assert r.returncode == 0, r.stderr
        out = r.stdout.decode("utf-8").strip()
        return json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out else None

    assert ask("python scripts/seen.py") is None
    assert ask("python scripts/changed.py") == "ask"
    assert ask("python scripts/new.py", "PowerShell") == "ask"
    assert ask("python scripts/seen.py", "Read") is None


def test_the_settings_hang_the_hook_on_both_shells(engine_root):
    settings = json.loads((engine_root / ".claude" / "settings.json").read_text(encoding="utf-8"))
    matchers = [h["matcher"] for h in settings["hooks"]["PreToolUse"]
                if any("hook-scripts.py" in " ".join(x.get("args", [])) for x in h["hooks"])]
    assert matchers == ["Bash|PowerShell"]
