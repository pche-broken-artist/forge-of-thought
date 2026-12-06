"""
The agents' reports of a documentation run as files, and the count of
the writers by model (scripts/docs-state.py): every task names the
file its writer reports to, a run clears the writers' reports of the
last run and keeps the planner's, --reports prints them all, and the
summary says how many pages are mirrored and how many derived. A
throwaway project in tmp_path; no git, no model.
"""
import pytest

MAP = """---
target: project
---

## Pages

### docs/use/first.md
- title: First
- made: mirrored
- state: new

### docs/use/second.md
- title: Second
- made: derived
- state: new

### docs/about/third.md
- title: Third
- state: new
"""


@pytest.fixture
def run(load_script, tmp_path, capsys):
    """docs-state over a map of three new pages; returns (code, out)."""
    module = load_script("docs-state")
    (tmp_path / "docs-map.md").write_text(MAP, encoding="utf-8")
    (tmp_path / "docs").mkdir()

    def go(*argv):
        code = module.main([str(a) for a in argv])
        return code, capsys.readouterr().out

    return go


def test_every_task_names_the_file_its_writer_reports_to(run, tmp_path):
    tasks = tmp_path / "tasks"
    code, out = run(tmp_path / "docs-map.md", tmp_path / "docs", "--tasks", tasks)
    assert code == 0
    report = (tasks / "reports" / "use-first.md").resolve()
    text = (tasks / "use-first.md").read_text(encoding="utf-8")
    assert text.rstrip().endswith(f"write your report, in a few lines, to `{report}`"
                                  " and give the same lines as your answer.")
    assert (tasks / "reports").is_dir()


def test_the_summary_counts_the_writers_by_model(run, tmp_path):
    code, out = run(tmp_path / "docs-map.md", tmp_path / "docs", "--tasks", tmp_path / "tasks")
    assert ("writers: 1 mirrored (the faster model), 1 derived (the session model),"
            " 1 with no `made` (the session model)") in out


def test_a_run_clears_the_writers_reports_and_keeps_the_planners(run, tmp_path):
    reports = tmp_path / "tasks" / "reports"
    reports.mkdir(parents=True)
    (reports / "planner.md").write_text("12 pages; Unowned: none.\n", encoding="utf-8")
    (reports / "use-old.md").write_text("from the last run\n", encoding="utf-8")
    run(tmp_path / "docs-map.md", tmp_path / "docs", "--tasks", tmp_path / "tasks")
    assert (reports / "planner.md").is_file()
    assert not (reports / "use-old.md").exists()


def test_the_reports_are_printed_the_planners_first(run, tmp_path):
    reports = tmp_path / "tasks" / "reports"
    reports.mkdir(parents=True)
    (reports / "use-first.md").write_text("docs/use/first.md: nothing left out.\n", encoding="utf-8")
    (reports / "about-third.md").write_text("   \n", encoding="utf-8")
    (reports / "planner.md").write_text("12 pages; Unowned: none.\n", encoding="utf-8")
    code, out = run("--reports", tmp_path / "tasks")
    assert code == 0
    assert out == ("== planner.md\n12 pages; Unowned: none.\n\n"
                   "== use-first.md\ndocs/use/first.md: nothing left out.\n\n")


def test_no_report_is_said_and_no_map_without_reports_is_refused(run, tmp_path):
    code, out = run("--reports", tmp_path / "nothing")
    assert code == 0 and out.startswith("no report in ")
    with pytest.raises(SystemExit):
        run()
