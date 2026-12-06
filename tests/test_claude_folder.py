"""
No code in .claude/: the folder Claude Code reads its skills, agents
and settings from holds text and settings alone. A skill can carry a
script beside it, run a shell command where its text writes !`...`,
and a skill or an agent can bring hooks or tools in its front-matter;
the settings run hooks and grant permissions. A change slipped in
through a pull request would run on the next session of whoever pulls
it. This test is a tripwire for the review, not a wall: a pull request
can change the test as well, and a harmful instruction written as prose
is caught by reading alone (2026-12-06, THR.1010).

The personal settings, .claude/settings.local.json, are never in the
repository and are left out.
"""
import json
import re

import pytest

PERSONAL = "settings.local.json"
TEXT = {".md", ".json"}
FRONT_KEYS = {"name", "description", "tools", "model", "skills", "argument-hint", "user-invocable"}
SHELLS = {"Bash", "PowerShell"}
SETTINGS_KEYS = {"attribution", "permissions", "hooks"}
ALLOW = ["Bash(python scripts/*)", "PowerShell(python scripts/*)"]
HOOK = re.compile(r"^\$\{CLAUDE_PROJECT_DIR\}/scripts/(hook-[a-z-]+\.py)$")


def files(engine_root):
    return [p for p in sorted((engine_root / ".claude").rglob("*"))
            if p.is_file() and p.name != PERSONAL]


def front_keys(text):
    if not text.startswith("---"):
        return set()
    head = text.split("---", 2)[1]
    return {m.group(1) for m in re.finditer(r"^([A-Za-z][\w-]*):", head, re.M)}


def front_value(text, key):
    m = re.search(rf"^{key}:(.*)$", text.split("---", 2)[1], re.M)
    return m.group(1) if m else ""


def test_the_folder_holds_text_and_settings_alone(engine_root):
    found = files(engine_root)
    assert len(found) > 20
    code = [p.relative_to(engine_root).as_posix() for p in found if p.suffix not in TEXT]
    assert code == [], "a file that is not text or settings in .claude/: " + ", ".join(code)


def test_no_text_runs_a_shell_command(engine_root):
    hits = []
    for p in files(engine_root):
        if p.suffix == ".md":
            for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
                if "!`" in line:
                    hits.append(f"{p.relative_to(engine_root).as_posix()}:{n}")
    assert hits == [], "a shell command run from the text (!`...`): " + ", ".join(hits)


def test_no_skill_or_agent_brings_hooks_tools_or_permissions(engine_root):
    claude = engine_root / ".claude"
    defined = list((claude / "agents").glob("*.md")) + list((claude / "skills").rglob("SKILL.md"))
    assert defined
    for p in defined:
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(engine_root).as_posix()
        unknown = front_keys(text) - FRONT_KEYS
        assert not unknown, f"{rel}: front-matter keys not known to the forge: {sorted(unknown)}"
        tools = {t.strip() for t in front_value(text, "tools").split(",") if t.strip()}
        assert not tools & SHELLS, f"{rel}: a shell among its tools: {sorted(tools & SHELLS)}"


def test_the_settings_run_the_engines_hooks_alone_and_grant_what_is_known(engine_root):
    settings = json.loads((engine_root / ".claude" / "settings.json").read_text(encoding="utf-8"))
    assert set(settings) <= SETTINGS_KEYS, sorted(set(settings) - SETTINGS_KEYS)
    permissions = settings.get("permissions", {})
    assert set(permissions) <= {"allow", "deny"}, sorted(permissions)
    assert permissions.get("allow", []) == ALLOW
    for event, entries in settings.get("hooks", {}).items():
        for entry in entries:
            for hook in entry["hooks"]:
                assert hook.get("type") == "command" and hook.get("command") == "python", (event, hook)
                args = hook.get("args", [])
                assert len(args) == 1, (event, hook)
                m = HOOK.match(args[0])
                assert m, f"{event}: a hook that is not one of the engine's: {args[0]}"
                assert (engine_root / "scripts" / m.group(1)).is_file(), args[0]


@pytest.mark.parametrize("text,keys", [
    ("---\nname: x\nhooks:\n  PreToolUse: []\n---\nbody", {"name", "hooks"}),
    ("no front-matter", set()),
])
def test_the_front_matter_is_read_by_its_keys(text, keys):
    assert front_keys(text) == keys
