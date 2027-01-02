"""
forge-report on a report in a temporary directory: the name completed
with the time and the hash, the path of the engine's root on this
machine taken out of the text before the hash (POS.1720, POS.0950,
SOL.0810), the refusals kept. The root the script knows is the live
engine's, so the test writes that path into its report; nothing of the
engine is touched.
"""
import hashlib
import re
from pathlib import Path

NAME = re.compile(r"2026-03-02-check-light-\d{4}-[0-9a-f]{4}\.md$")


def report(tmp_path, body, name="2026-03-02-check-light.md"):
    path = tmp_path / name
    path.write_bytes(body.encode("utf-8"))
    return path


def filed(r):
    """The file the script named: its last printed line."""
    return Path(r.stdout.strip().splitlines()[-1])


def test_the_name_is_completed_and_a_clean_text_is_kept(tmp_path, run_script):
    body = "# Check (light)\n\n- **Where:** projects/forge/ledger.md:12\n"
    path = report(tmp_path, body)
    r = run_script("forge-report", path)
    assert r.returncode == 0, r.stdout + r.stderr
    target = filed(r)
    assert NAME.search(target.name) and not path.exists()
    assert target.read_bytes() == body.encode("utf-8")
    assert "written from the engine root" not in r.stdout
    assert target.name.endswith(hashlib.sha256(body.encode("utf-8")).hexdigest()[:4] + ".md")


def test_the_root_of_the_machine_leaves_the_text_with_either_slash(tmp_path, run_script, engine_root):
    posix = engine_root.as_posix()
    back = posix.replace("/", "\\")
    body = (f"# Check (light) — {posix}/projects/forge — 2026-03-02\r\n"
            f"- **Where:** {posix}/projects/forge/ledger.md:12; `{back}\\scripts\\forge-save.py`:3\r\n"
            f"- **Rule:** the root {posix}, and ({posix}/CLAUDE.md)\r\n"
            f"- **Fix:** {posix}-other/file.md stays\r\n")
    r = run_script("forge-report", report(tmp_path, body))
    assert r.returncode == 0, r.stdout + r.stderr
    assert "forge-report: 5 paths of this machine written from the engine root" in r.stdout
    target = filed(r)
    data = target.read_bytes()
    assert data.decode("utf-8") == (
        "# Check (light) — projects/forge — 2026-03-02\r\n"
        "- **Where:** projects/forge/ledger.md:12; `scripts/forge-save.py`:3\r\n"
        "- **Rule:** the root ., and (CLAUDE.md)\r\n"
        f"- **Fix:** {posix}-other/file.md stays\r\n")
    assert target.name.endswith(hashlib.sha256(data).hexdigest()[:4] + ".md")   # the hash of what is kept


def test_the_refusals_stay(tmp_path, run_script, engine_root):
    body = f"- **Where:** {engine_root.as_posix()}/CLAUDE.md:1\n"
    for name, word in (("2026-03-02-check-light-1000-ab12.md", "already named"),
                       ("2026-03-02-check-light-2.md", "run number"),
                       ("2026-03-02-check-light.txt", "not a Markdown file")):
        path = report(tmp_path, body, name)
        r = run_script("forge-report", path)
        assert r.returncode == 1 and word in r.stdout
        assert path.read_bytes() == body.encode("utf-8")   # a refused file is not rewritten
    r = run_script("forge-report", tmp_path / "missing.md")
    assert r.returncode == 1 and "not a file" in r.stdout
