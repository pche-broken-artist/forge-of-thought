"""
The judgement of scripts/hook-shell.py over a command: a shell runs a
script of the forge or reads git and never reads, searches or writes a
file (POS.2220). Every case is one command and the verdict expected of
it: None (nothing said, the part left to the harness and to the hooks
of git and of the scripts), ask or deny. A case that fails names the
command and the reason the hook gave.
"""
import json
import subprocess
import sys

import pytest

CASES = [
    # what a shell is for: nothing said
    ("python scripts/forge-status.py --remote", None),
    ("python scripts/forge-ledger.py forge", None),
    ("python -X utf8 scripts/forge-status.py", None),
    ("python3 ./scripts/forge-ledger.py forge", None),
    ("python.exe scripts/forge-ledger.py forge", None),
    ("MSYS_NO_PATHCONV=1 python scripts/forge-ledger.py forge", None),
    ("cd /c/engine && python scripts/forge-ledger.py forge", None),
    ("python scripts/forge-ledger.py forge; python scripts/forge-status.py --remote", None),
    ("python scripts/forge-save.py forge -m \"never cat a file, never git push by hand\"", None),
    ("python scripts/forge-save.py forge -m 'say `hook-shell.py` and $(nothing) as text'", None),
    ("python scripts/forge-record.py history forge 10-intent.md --subject THR.1110 --kind created", None),
    ("python scripts/forge-record.py history forge 10-intent.md --subject X --kind changed --reason \"a > b\"", None),
    ("python scripts/forge-status.py 2>&1", None),
    ("python scripts/forge-status.py 2>/dev/null", None),
    ("python scripts/forge-status.py > /dev/null 2>&1", None),
    ("python -m pytest -q", None), ("python -m pytest -q tests/test_hook_shell.py", None),
    ("git status", None), ("git -C projects/forge log --oneline -5", None),
    ("git push", None),                                  # hook-git.py denies it; this hook is silent on git
    ("cd projects/forge && git diff --stat main...FETCH_HEAD", None),
    ("cd projects/forge", None), ("cd", None),
    ("", None),
    # what no tool of the harness does: asked
    ("rm tmp/reply-19.md", "ask"), ("mv a.md b.md", "ask"), ("cp a.md b.md", "ask"),
    ("mkdir tmp/research", "ask"), ("rmdir tmp/x", "ask"),
    ("python tmp/draw.py", "ask"), ("python ./tmp/draw.py out.png", "ask"),   # the drawing code of a png (SOL.0940)
    ("python scripts/forge-ledger.py forge && rm projects/forge/ledger.md", "ask"),
    # reading, listing and searching a file, cutting an output
    ("cat CLAUDE.md", "deny"), ("head -20 CLAUDE.md", "deny"), ("ls threads", "deny"),
    ("grep -n THR.1100 projects/forge/10-intent.history.md", "deny"),
    ("find . -name '*.md'", "deny"), ("wc -l CLAUDE.md", "deny"),
    ("python scripts/forge-scripts.py forge-record.py && grep -n THR.1100 projects/forge/10-intent.history.md | head -5", "deny"),
    ("python scripts/forge-ledger.py forge && grep -n THR.1110 projects/forge/ledger.md | head -3", "deny"),
    ("ls threads | tail -8 && grep -oE 'DEC' decisions.md | tail -4", "deny"),
    ("git diff main | grep -E '^\\+' | sort -u", "deny"),
    ("git log --oneline | head -5", "deny"),
    ("python scripts/forge-status.py | tail -3", "deny"),
    # writing a file
    ("sed -i s/a/b/ CLAUDE.md", "deny"), ("echo x > out.md", "deny"), ("echo done", "deny"),
    ("touch x.md", "deny"), ("tee out.md", "deny"),
    ("python scripts/forge-status.py > out.txt", "deny"),
    ("python scripts/forge-status.py >> out.txt", "deny"),
    ("git log -1 > out.txt", "deny"),
    ("python scripts/doc2md.py < in.docx", "deny"),
    ("cat <<'EOF'\ntext\nEOF", "deny"),
    ("python - <<'EOF'\nopen('x','w').write('y')\nEOF", "deny"),
    ("python -c \"open('x','w').write('y')\"", "deny"),
    ("python tmp/research/run/mine.py", "deny"), ("python tests/scripts/mine.py", "deny"),
    ("python /c/engine/scripts/forge-ledger.py forge", "deny"),
    ("python scripts/../tmp/mine.py", "deny"),
    ("python -m pip install pytest", "deny"), ("python", "deny"),
    # a command inside a command
    ("python scripts/forge-record.py history forge 10-intent.md --was \"$(cat tmp/was.txt)\"", "deny"),
    ("python scripts/forge-save.py forge -m \"say `hook-shell.py`\"", "deny"),
    ("echo $(git status)", "deny"),
    ("for f in *.md; do python scripts/forge-ledger.py $f; done", "deny"),
    ("sh -c 'python scripts/forge-ledger.py forge'", "deny"),
    ("timeout 5 python scripts/forge-ledger.py forge", "deny"),
    # the programs the forge's scripts wrap, and what the hook does not know
    ("pandoc a.md -o a.docx", "deny"), ("markitdown a.docx", "deny"),
    ("gh pr view 25", "deny"), ("claude -p x", "deny"),
    ("curl https://example.org", "deny"), ("npm install", "deny"), ("X=1", "deny"),
    ("cd a b", "deny"),
    ("python scripts/forge-ledger.py 'open", "deny"),    # cannot be read
]


def _id(case):
    return case[0].replace("\n", "\\n") or "(empty)"


@pytest.mark.parametrize("command,expected", CASES, ids=[_id(c) for c in CASES])
def test_judge(load_script, command, expected):
    hook = load_script("hook-shell")
    verdict, reason = hook.judge(command)
    assert verdict == expected, reason


@pytest.mark.parametrize("command,expected", [
    ("python scripts/forge-status.py --remote", None),
    ("python scripts\\forge-status.py", None),
    ("Get-Content CLAUDE.md", "deny"),
    ("Get-ChildItem tmp", "deny"),
    ("Select-String -Path CLAUDE.md -Pattern x", "deny"),
    ("python scripts/forge-status.py | Select-Object -First 5", "deny"),
    ("Set-Content x.md 'y'", "deny"),
    ("Remove-Item x.md", "deny"),
    ("python scripts/forge-save.py forge -m \"say `n and $(x)\"", "deny"),
])
def test_powershell_is_judged_as_bash_is(load_script, command, expected):
    hook = load_script("hook-shell")
    verdict, reason = hook.judge(command, "PowerShell")
    assert verdict == expected, reason


@pytest.mark.parametrize("command,pointer", [
    ("cat CLAUDE.md", "Read"),
    ("grep -n x CLAUDE.md", "Grep"),
    ("ls threads", "Glob"),
    ("sed -i s/a/b/ CLAUDE.md", "Edit"),
    ("pandoc a.md -o a.docx", "md2docx.py"),
    ("markitdown a.docx", "doc2md.py"),
    ("gh pr view 25", "forge-github.py"),
    ("curl https://example.org", "the principal"),
    ("python scripts/x.py --was \"$(cat f)\"", "--was-file"),
])
def test_a_deny_names_where_to_go(load_script, command, pointer):
    hook = load_script("hook-shell")
    verdict, reason = hook.judge(command)
    assert verdict == "deny"
    assert pointer in reason
    assert "POS.2220" in reason


def test_the_hook_never_answers_allow(load_script):
    hook = load_script("hook-shell")
    assert {hook.judge(c)[0] for c, _ in CASES} == {None, "ask", "deny"}


@pytest.mark.parametrize("tool,command,verdict", [
    ("Bash", "cat CLAUDE.md", "deny"),
    ("PowerShell", "Get-Content CLAUDE.md", "deny"),
    ("Bash", "rm tmp/x.md", "ask"),
    ("Bash", "python scripts/forge-status.py", None),
    ("Read", "cat CLAUDE.md", None),
])
def test_the_hook_answers_by_the_tool(engine_root, tool, command, verdict):
    hook = json.dumps({"tool_name": tool, "tool_input": {"command": command}})
    r = subprocess.run([sys.executable, str(engine_root / "scripts" / "hook-shell.py")],
                       input=hook.encode("utf-8"), capture_output=True)
    assert r.returncode == 0, r.stderr
    out = r.stdout.decode("utf-8").strip()
    if verdict is None:
        assert out == ""
    else:
        assert json.loads(out)["hookSpecificOutput"]["permissionDecision"] == verdict


def test_the_settings_hang_the_hook_on_both_shells(engine_root):
    settings = json.loads((engine_root / ".claude" / "settings.json").read_text(encoding="utf-8"))
    matchers = [h["matcher"] for h in settings["hooks"]["PreToolUse"]
                if any("hook-shell.py" in " ".join(x.get("args", [])) for x in h["hooks"])]
    assert matchers == ["Bash|PowerShell"]
