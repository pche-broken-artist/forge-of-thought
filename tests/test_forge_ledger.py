"""
forge-ledger on the fixture: the ledger made at read time from the
documents (projects/forge/00-brief-tests.md). The script is run as the
forge runs it, by the path of a copy of tests/fixture; the tables of
templates/ledger.md are read back and checked for the kind of content
each is to carry, not for its wording.
"""
import forge_docs as fd


def rows(text, table):
    """The rows of one table of a ledger, as dicts by column."""
    return fd.tables(text).get(table, [])


def test_the_ledger_reads_every_kind_of_document(project, run_script):
    out = project.parent / "ledger-out.md"
    r = run_script("forge-ledger", project, "--out", out)
    assert r.returncode == 0, r.stderr
    assert not (project / "ledger.md").exists()  # --out: the project untouched
    text = out.read_text(encoding="utf-8")
    assert "project: fixture" in text and "unparsed" not in text

    briefs = rows(text, "Briefs")
    assert [(b["File"], b["Version"], b["Status"], b["Mined"]) for b in briefs] == [("00-brief.md", "0.1", "draft", "mined")]

    docs = rows(text, "Documents")
    assert [(d["File"], d["Version"], d["Date"]) for d in docs] == [("10-intent.md", "0.2", "2026-03-05")]

    renders = rows(text, "Renders")
    assert len(renders) == 1 and renders[0]["Render"] == "README.md"
    assert renders[0]["Recipe"] == "recipes/readme.md v0.1" and renders[0]["Generated"] == "2026-03-06"
    assert renders[0]["Audience"] == "humans arriving at the project's repository"  # read from the recipe

    sources = rows(text, "Sources")
    assert [(s["File"], s["Date"], s["Date origin"], s["Form"]) for s in sources] == [("shed-minutes.md", "2026-02-28", "content", "text")]
    assert rows(text, "Research") == [] and rows(text, "Dependencies") == []
    assert rows(text, "Published") == [] and rows(text, "Work") == []


def test_findings_and_challenges_take_their_state_from_records_and_verdicts(project, run_script):
    out = project.parent / "ledger-out.md"
    assert run_script("forge-ledger", project, "--out", out).returncode == 0
    text = out.read_text(encoding="utf-8")

    fnd = {f["ID"]: f for f in rows(text, "Findings")}
    assert fnd["FND.0010"]["State"] == "resolved"                 # a `closed` record of the intent's history
    assert fnd["FND.0010"]["Resolution"] == "POS.0020 names the width"
    assert fnd["FND.0020"]["State"] == "rejected"                 # a decision's Verdict
    assert fnd["FND.0020"]["Resolution"] == "DEC.0010"
    assert fnd["FND.0010"]["Source review"] == "2026-03-02-critique-clarity-1000-ab12.md"
    assert (fnd["FND.0010"]["Severity"], fnd["FND.0010"]["Category"]) == ("minor", "ambiguity")

    chl = {c["ID"]: c for c in rows(text, "Challenges")}
    assert chl["CHL.0010"]["State"] == "open" and chl["CHL.0010"]["Resolution"] == "—"
    assert chl["CHL.0010"]["Headline"].endswith("(minor)")


def test_waiting_on_principal_cites_the_open_thread_and_the_open_challenge(project, run_script):
    out = project.parent / "ledger-out.md"
    assert run_script("forge-ledger", project, "--out", out).returncode == 0
    text = out.read_text(encoding="utf-8")
    waiting = text.split("## Waiting on principal", 1)[1]
    lines = [l for l in waiting.splitlines() if l.startswith("- ")]
    assert [l.split(" — ")[0] for l in lines] == ["- THR.0010", "- CHL.0010"]
    assert "THR.0020" not in waiting                              # closed: not waiting
    assert "the question goes to the next house meeting" in lines[0]  # the thread's last dated paragraph


def test_the_open_threads_stand_by_what_waits_and_by_priority(project, run_script):
    def thread(n, head, matter):
        (project / "threads" / f"THR.{n}.md").write_text(
            f"---\nid: THR.{n}\nconcerns: intent\norigin: the principal\n{head}status: open\n---\n\n{matter} Opened 2026-03-06.\n",
            encoding="utf-8")
    thread("0030", "priority: low\n", "The colour of the door.")
    thread("0040", "", "Who keeps the key.")                          # no priority: read as medium
    thread("0050", "priority: low\nblocks: the roof\n", "Which timber is ordered.")
    out = project.parent / "ledger-out.md"
    assert run_script("forge-ledger", project, "--out", out).returncode == 0
    waiting = out.read_text(encoding="utf-8").split("## Waiting on principal", 1)[1]
    lines = [l for l in waiting.splitlines() if l.startswith("- THR.")]
    # what something waits on first, then high, medium, low
    assert [l.split(" — ")[0] for l in lines] == ["- THR.0050", "- THR.0010", "- THR.0040", "- THR.0030"]
    assert lines[0].split(" — ")[1].startswith("[low; blocks: the roof] Which timber")
    assert lines[1].split(" — ")[1].startswith("[high] ")
    assert lines[2].split(" — ")[1].startswith("[medium] Who keeps the key.")


def test_waiting_takes_the_questions_a_document_is_not_finished_with(project, run_script):
    head = "---\nversion: 0.1\nstatus: draft\nproject: fixture\n---\n\n"
    (project / "30-brd.md").write_text(
        head + "# Fixture — BRD\n\n## Open questions\n"
        "- **TBC.0010** (owner: the joiner; blocker: no) Which hinge the door takes.\n"
        "- **TBC.0020** (owner: principal) Whether the shed is painted. Asked twice.\n"
        "- **TBC.0030** (owner: the joiner; blocker:\n  yes) How wide the door is. It waits for the\n  measurement.\n"
        "- **TBC.0040** (owner: unassigned; blocker: no) Who signs the order.\n"
        "- **TBC.0050** (owner: unassigned; blocker: yes) What the roof may weigh.\n",
        encoding="utf-8")
    # the questions of a story are TBC items inside their story (POS.2010)
    (project / "35-user-stories.md").write_text(
        head + "# Fixture — User stories\n\n### US.0010 — The door opens\n"
        "The owner opens the door, so that the tools can be reached.\n- The door opens outwards.\n\n"
        "**Questions:**\n"
        "- **TBC.0090** (owner: the joiner; blocker: yes) Which way the door swings in winter.\n"
        "- **TBC.0110** (owner: the joiner; blocker: no) Whether the handle is brass.\n\n"
        "**Reference:** BR.0010\n",
        encoding="utf-8")
    (project / "40-solution-design.md").write_text(
        head + "# Fixture — Solution design\n\n## Open\n"
        "- **TBC.0060** (owner: JDo; blocker: yes) Which screws hold the frame. Closed by: a trial.\n"
        "- **TBC.0070** (owner: JDo; blocker: no) Which colour the screws are. Closed by: a word.\n"
        "- **TBC.0080** (owner: JDo; blocker: yes | no) What the skeleton left. Closed by: a word.\n",
        encoding="utf-8")
    out = project.parent / "ledger-out.md"
    assert run_script("forge-ledger", project, "--out", out).returncode == 0
    waiting = out.read_text(encoding="utf-8").split("## Waiting on principal", 1)[1]
    lines = [l for l in waiting.splitlines() if l.startswith("- ")]
    # the unowned and the blocking first, whoever owns them, then the principal's own;
    # one mark in every layer, so the line says that a question blocks, not what
    assert [l for l in lines if l.startswith("- TBC.")] == [
        "- TBC.0030 of 30-brd.md — [blocks] How wide the door is.",
        "- TBC.0040 of 30-brd.md — [no owner] Who signs the order.",
        "- TBC.0050 of 30-brd.md — [no owner; blocks] What the roof may weigh.",
        "- TBC.0090 of 35-user-stories.md — [blocks] Which way the door swings in winter.",
        "- TBC.0060 of 40-solution-design.md — [blocks] Which screws hold the frame.",
        "- TBC.0020 of 30-brd.md — Whether the shed is painted.",
    ]
    # open with another owner and blocking nothing: the document is complete with it
    assert not any(t in waiting for t in ("TBC.0010", "TBC.0070", "TBC.0080", "TBC.0110"))
    # the questions stand after the threads and before the challenges
    assert [l.split(" ")[1][:3] for l in lines] == ["THR", "TBC", "TBC", "TBC", "TBC", "TBC", "TBC", "CHL"]


def test_the_wording_the_mark_had_before_is_read_for_one_release(project, run_script):
    head = "---\nversion: 0.1\nstatus: draft\nproject: fixture\n---\n\n"
    (project / "30-brd.md").write_text(
        head + "# Fixture — BRD\n\n## Open questions\n"
        "- **TBC.0010** (owner: the joiner; blocks estimation: no) Which hinge the door takes.\n"
        "- **TBC.0030** (owner: the joiner; blocks estimation:\n  yes) How wide the door is.\n",
        encoding="utf-8")
    (project / "40-solution-design.md").write_text(
        head + "# Fixture — Solution design\n\n## Open\n"
        "- **TBC.0060** (owner: JDo) Which screws hold the frame. Closed by: a trial. Blocks\n  realisation: yes.\n"
        "- **TBC.0070** (owner: JDo) Which colour the screws are. Closed by: a word. Blocks\n  realisation: no.\n"
        "- **TBC.0080** (owner: JDo) What the skeleton left. Closed by: a word. Blocks\n  realisation: yes | no.\n",
        encoding="utf-8")
    out = project.parent / "ledger-out.md"
    assert run_script("forge-ledger", project, "--out", out).returncode == 0
    waiting = out.read_text(encoding="utf-8").split("## Waiting on principal", 1)[1]
    # a document not yet brought to the mark (forge-migrate --blocker) loses no blocking question
    assert [l for l in waiting.splitlines() if l.startswith("- TBC.")] == [
        "- TBC.0030 of 30-brd.md — [blocks] How wide the door is.",
        "- TBC.0060 of 40-solution-design.md — [blocks] Which screws hold the frame.",
    ]


def test_a_finding_and_a_challenge_with_one_number_are_reported(project, run_script):
    # Two branches merged, each with a report that took the same number (POS.1640, POS.0220).
    front = "---\ndate: 2026-03-09\nproject: fixture\n---\n\n"
    (project / "reviews" / "2026-03-09-check-light-1000-ef56.md").write_text(
        front + "### FND.0010 — minor — another finding of the same number\n- **Where:** here\n\n"
        "### FND.0020 — minor — the same finding again\n- **Known as:** FND.0020, still open\n", encoding="utf-8")
    (project / "challenges" / "2026-03-09-challenge-cto-1000-ab78.md").write_text(
        front + "### CHL.0010 — Another challenge of the same number\n- **Severity:** minor\n", encoding="utf-8")
    out = project.parent / "ledger-out.md"
    assert run_script("forge-ledger", project, "--out", out).returncode == 0
    said = [l for l in out.read_text(encoding="utf-8").splitlines() if "defined twice" in l and l.startswith("- ")]
    assert said == [
        "- CHL.0010 defined twice: challenges/2026-03-03-challenge-cto-1000-cd34.md, "
        "challenges/2026-03-09-challenge-cto-1000-ab78.md",
        "- FND.0010 defined twice: reviews/2026-03-02-critique-clarity-1000-ab12.md, "
        "reviews/2026-03-09-check-light-1000-ef56.md",
    ]   # FND.0020 carries Known as: the same finding named again, no clash


def test_without_out_the_ledger_is_written_into_the_project(project, run_script):
    r = run_script("forge-ledger", project)
    assert r.returncode == 0, r.stderr
    assert (project / "ledger.md").exists()
    assert "ledger.md made" in r.stdout


def test_a_missing_project_fails_aloud(tmp_path, run_script):
    r = run_script("forge-ledger", tmp_path / "nowhere")
    assert r.returncode != 0
    assert "not found" in r.stderr + r.stdout


def test_an_item_with_a_name_defined_twice_is_reported(project, run_script):
    # an item whose bold carries its name, as the SAD's elements do (templates/sad.md)
    (project / "50-sad.md").write_text(
        "---\nversion: 0.1\nstatus: draft\nproject: fixture\n---\n\n# Fixture — SAD\n\n## Business\n"
        "- **BB.0010 The shed.** Category: used. Effect: none.\n"
        "- **BB.0010 The lock.** Category: new. Effect: fitted.\n", encoding="utf-8")
    out = project.parent / "ledger-out.md"
    r = run_script("forge-ledger", project, "--out", out)
    assert r.returncode == 0, r.stderr
    assert "BB.0010 defined twice" in out.read_text(encoding="utf-8")
