"""
docs-check.py beyond the rules of a page: the scan of one file against
what git had at a ref (--since), so that a release stops only on a hit
the released version did not carry, and the failures of a page
written into its writer's task (--tasks), so that the second writer
is told what failed. The facts looked for are given by --fact and a
throwaway engine root, never the instance's own file; the ref is read
on the fixture's throwaway repository.
"""
import pytest

from conftest import git

MAP = """---
target: project
---

## Pages

### docs/use/first.md
- title: First
- state: new

### docs/use/second.md
- title: Second
- state: keep

### docs/use/third.md
- title: Third
- state: new
"""


@pytest.fixture
def check(load_script, monkeypatch, tmp_path):
    """The script as a module, reading no CLAUDE.local.md: its engine
    root is an empty directory of the test."""
    module = load_script("docs-check")
    root = tmp_path / "engine-root"
    root.mkdir()
    monkeypatch.setattr(module, "local_facts", lambda engine_root: set())
    return module


def run(check, capsys, *argv):
    code = check.main([str(a) for a in argv])
    return code, capsys.readouterr().out


# --- --since --------------------------------------------------------------

def test_only_a_hit_the_ref_did_not_carry_is_a_failure(check, capsys, repo, git_env, monkeypatch):
    for name, value in git_env.items():
        monkeypatch.setenv(name, value)
    page = repo / "README.md"
    page.write_text("Intro.\nIt names acme here.\nAnd acme twice.\n", encoding="utf-8")
    git(["add", "README.md"], repo, git_env)
    git(["commit", "-q", "-m", "release 1.0: born"], repo, git_env)
    git(["tag", "v1.0"], repo, git_env)
    # a line moved down, one carried hit kept, a new one added
    page.write_text("A new opening.\nIntro.\nIt names acme here.\nNow acme is new.\n", encoding="utf-8")

    code, out = run(check, capsys, "--file", page, "--fact", "acme")
    assert code == 1 and "1 file checked, 2 failures" in out

    code, out = run(check, capsys, "--file", page, "--since", "v1.0", "--fact", "acme")
    assert code == 1
    assert "1 file checked against v1.0, 1 new failures, 1 carried from v1.0" in out
    assert ":4: instance fact (acme): Now acme is new." in out
    assert "It names acme here." not in out

    page.write_text("Intro.\nIt names acme here.\n", encoding="utf-8")
    code, out = run(check, capsys, "--file", page, "--since", "v1.0", "--fact", "acme")
    assert code == 0 and "no new failure, 1 carried from v1.0" in out


def test_a_line_carried_once_absorbs_one_hit_only(check, capsys, repo, git_env, monkeypatch):
    for name, value in git_env.items():
        monkeypatch.setenv(name, value)
    page = repo / "notes.md"
    page.write_text("acme\n", encoding="utf-8")
    git(["add", "notes.md"], repo, git_env)
    git(["commit", "-q", "-m", "one"], repo, git_env)
    page.write_text("acme\nacme\n", encoding="utf-8")
    code, out = run(check, capsys, "--file", page, "--since", "HEAD", "--fact", "acme")
    assert code == 1 and "1 new failures, 1 carried from HEAD" in out


def test_a_file_new_since_the_ref_carries_nothing_and_a_bad_ref_is_refused(
        check, capsys, repo, git_env, monkeypatch):
    for name, value in git_env.items():
        monkeypatch.setenv(name, value)
    page = repo / "brand-new.md"
    page.write_text("acme\n", encoding="utf-8")
    code, out = run(check, capsys, "--file", page, "--since", "HEAD", "--fact", "acme")
    assert code == 1 and "1 new failures, 0 carried from HEAD" in out
    code, out = run(check, capsys, "--file", page, "--since", "no-such-ref", "--fact", "acme")
    assert code == 2 and "no-such-ref is no commit" in out


def test_since_without_a_file_is_refused(check, capsys):
    with pytest.raises(SystemExit):
        check.main(["map.md", "docs", "--since", "HEAD"])


# --- --tasks --------------------------------------------------------------

def documentation(tmp_path):
    """A map of three pages beside a docs directory: the first fails
    on a long dash, the second (kept, no task) on a fact, the third
    holds; the tasks of the first and the third as docs-state.py
    names them."""
    (tmp_path / "docs-map.md").write_text(MAP, encoding="utf-8")
    use = tmp_path / "docs" / "use"
    use.mkdir(parents=True)
    (use / "first.md").write_text("---\n---\n# First\n\nA dash — here.\n", encoding="utf-8")
    (use / "second.md").write_text("---\n---\n# Second\n\nIt names acme.\n", encoding="utf-8")
    (use / "third.md").write_text("---\n---\n# Third\n\nAll well.\n", encoding="utf-8")
    tasks = tmp_path / "tasks"
    tasks.mkdir()
    (tasks / "use-first.md").write_text("Page to write: first.\n\nWrite the page, then report.\n",
                                        encoding="utf-8")
    (tasks / "use-third.md").write_text("Page to write: third.\n", encoding="utf-8")
    return tmp_path / "docs-map.md", tmp_path / "docs", tasks


def test_the_failures_of_a_page_go_into_its_task(check, capsys, tmp_path):
    map_path, docs, tasks = documentation(tmp_path)
    code, out = run(check, capsys, map_path, docs, "--fact", "acme", "--tasks", tasks)
    assert code == 1
    first = (tasks / "use-first.md").read_text(encoding="utf-8")
    assert first.startswith("Page to write: first.\n\nWrite the page, then report.\n\nRegeneration: ")
    assert first.endswith("\n\n- line 5: long dash\n")
    assert (tasks / "use-third.md").read_text(encoding="utf-8") == "Page to write: third.\n"
    assert "failure written into its task: use/first.md" in out
    assert "failed with no task (a page kept from an earlier run): use/second.md" in out
    assert not (tasks / "use-second.md").exists()


def test_a_page_that_fails_twice_is_said_and_its_task_left_as_it_is(check, capsys, tmp_path):
    map_path, docs, tasks = documentation(tmp_path)
    run(check, capsys, map_path, docs, "--tasks", tasks)
    once = (tasks / "use-first.md").read_text(encoding="utf-8")
    code, out = run(check, capsys, map_path, docs, "--tasks", tasks)
    assert code == 1 and "failed twice, to be left out: use/first.md" in out
    assert (tasks / "use-first.md").read_text(encoding="utf-8") == once


def test_without_tasks_nothing_is_written(check, capsys, tmp_path):
    map_path, docs, tasks = documentation(tmp_path)
    code, out = run(check, capsys, map_path, docs)
    assert code == 1 and "use/first.md:5: long dash" in out
    assert "Regeneration" not in (tasks / "use-first.md").read_text(encoding="utf-8")
