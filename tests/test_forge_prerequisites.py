"""
forge-prerequisites.py: a notice of what the forge uses and what of it
is on the machine. The tests never depend on what the machine has:
they ask for a row of everything, and make a tool missing or old by
replacing the two functions that look.
"""
NAMES = ["python", "git", "gh", "glab", "pandoc", "markitdown", "claude", "ffmpeg", "Pillow",
         "agy", "pytest"]


def test_it_prints_a_row_for_everything_and_ends_green(run_script):
    r = run_script("forge-prerequisites")
    assert r.returncode == 0, r.stdout + r.stderr
    lines = r.stdout.splitlines()
    for name in NAMES:
        assert any(line.split()[:1] == [name] for line in lines), name
    assert "Not seen from here: the document skills of /publish" in r.stdout


def test_a_missing_tool_is_said_with_what_does_not_work_and_exit_stays_0(load_script, monkeypatch,
                                                                         capsys):
    fp = load_script("forge-prerequisites")
    monkeypatch.setattr(fp, "tool", lambda name, args: (None, None))
    monkeypatch.setattr(fp, "package", lambda name: (None, None))
    assert fp.main([]) == 0
    out = capsys.readouterr().out
    assert "pandoc      missing  " in out and "a render stays Markdown" in out
    assert "Not here or too old: git, gh, glab, pandoc, markitdown, claude, ffmpeg, Pillow, agy, pytest" in out


def test_a_git_below_the_floor_is_old(load_script, monkeypatch):
    fp = load_script("forge-prerequisites")
    monkeypatch.setattr(fp, "tool", lambda name, args: ("/usr/bin/" + name, "2.30.1"))
    monkeypatch.setattr(fp, "package", lambda name: ("site-packages", "1.0"))
    states = {r[0]: r[1] for r in fp.rows()}
    assert states["git"] == "old"
    assert states["pandoc"] == "found" and states["Pillow"] == "found"


def test_a_tool_that_gives_no_version_is_still_found(load_script, monkeypatch, capsys):
    fp = load_script("forge-prerequisites")
    monkeypatch.setattr(fp, "tool", lambda name, args: ("/usr/bin/" + name, ""))
    monkeypatch.setattr(fp, "package", lambda name: ("site-packages", ""))
    assert fp.main([]) == 0
    assert "version not given" in capsys.readouterr().out


def test_the_first_version_of_a_line_is_read(load_script):
    fp = load_script("forge-prerequisites")
    assert fp.numbers("git version 2.47.1.windows.2") == (2, 47, 1)
    assert fp.numbers("no number here") == ()
