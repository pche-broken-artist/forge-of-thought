"""
forge-scripts: the listing of the forge's scripts made from their
headers, the index page written from it, the header of one, and the
shape a command's header keeps (SOL.0620 of the forge solution
design). The parts are tested on files written into a temporary
directory; the last tests run on the engine's own scripts/, where
every command must keep the shape and print its header on --help,
since the header is the way to a script, and where the index page
must say what the headers say.
"""
import pytest


@pytest.fixture
def script(load_script):
    return load_script("forge-scripts")


COMMAND = '''#!/usr/bin/env python3
"""
do-thing.py - do the thing a project needs done, once per
round (POS.0010). Never twice. A third sentence.

SYNOPSIS
    python scripts/do-thing.py <slug> [-o <file>] [--dry-run]

WHAT IT DOES
    Writes: nothing.

    The thing.

WHAT IT NEEDS
    Python 3.8 or newer.

NOTES
    A further section stands before the examples.

EXAMPLES
    python scripts/do-thing.py fixture
"""
import sys

import forge_tools as ft

if __name__ == "__main__":
    ap = ft.parser(__doc__)
    ap.add_argument("slug")
    ap.add_argument("-o", "--out")
    ap.add_argument("--dry-run", action="store_true")
    sys.exit(0)
'''

MODULE = '''"""
do_shared.py - what the do-* scripts share: the reading of a slug.
Not a command.
"""


def slug(word):
    return word
'''


@pytest.fixture
def folder(tmp_path):
    (tmp_path / "do-thing.py").write_text(COMMAND, encoding="utf-8")
    (tmp_path / "do_shared.py").write_text(MODULE, encoding="utf-8")
    (tmp_path / "notes.txt").write_text("not a script\n", encoding="utf-8")
    return tmp_path


def test_an_entry_is_the_name_and_the_first_sentence_of_the_header(script, folder):
    found = {name: (what, command, read) for name, what, command, read in script.entries(folder)}
    assert set(found) == {"do-thing.py", "do_shared.py"}
    assert found["do-thing.py"] == (
        "do the thing a project needs done, once per round (POS.0010)", True, True)
    assert found["do_shared.py"] == (
        "what the do-* scripts share: the reading of a slug", False, True)


def test_the_listing_puts_commands_first_and_names_the_modules(script, folder):
    text, whole = script.listing(folder)
    assert whole
    assert "OUT OF SHAPE" not in text
    commands, modules = text.split("MODULES")
    assert "do-thing.py" in commands and "once per" in commands
    assert "do_shared.py" not in commands
    assert "do_shared.py" in modules and "reading of a slug" not in modules


def test_a_file_without_a_header_is_said_and_the_listing_is_not_whole(script, folder):
    (folder / "bare.py").write_text("import sys\n\nif __name__ == '__main__':\n    sys.exit(0)\n",
                                    encoding="utf-8")
    (folder / "broken.py").write_text("def (:\n", encoding="utf-8")
    text, whole = script.listing(folder)
    assert not whole
    assert script.NO_HEADER in text and script.UNREADABLE in text
    assert "do-thing.py" in text


def test_the_header_of_one_script_by_its_name_with_or_without_the_suffix(script, folder):
    whole = script.header(folder, "do-thing")
    assert whole.startswith("do-thing.py - do the thing") and "SYNOPSIS" in whole
    assert script.header(folder, "do-thing.py") == whole
    assert script.header(folder, "scripts/do-thing.py") == whole
    assert script.header(folder, "no-such") is None


def put(folder, old, new):
    """The fixture's command with one piece of its text changed."""
    assert old in COMMAND
    (folder / "do-thing.py").write_text(COMMAND.replace(old, new), encoding="utf-8")


def test_a_header_that_keeps_the_shape_has_no_fault(script, folder):
    assert script.out_of_shape(folder) == []


def test_a_header_out_of_shape_is_named_with_what_is_wrong(script, folder):
    put(folder, "WHAT IT NEEDS\n    Python 3.8 or newer.\n\n", "")
    assert script.out_of_shape(folder) == [("do-thing.py", "no WHAT IT NEEDS")]
    put(folder, "do-thing.py - do the thing", "Does the thing")
    assert script.out_of_shape(folder) == [("do-thing.py", "does not open with `do-thing.py - `")]
    put(folder, "NOTES\n    A further section stands before the examples.\n\nEXAMPLES\n"
                "    python scripts/do-thing.py fixture\n",
        "EXAMPLES\n    python scripts/do-thing.py fixture\n\nNOTES\n    Too late.\n")
    assert script.out_of_shape(folder) == [("do-thing.py", "NOTES stands after EXAMPLES")]
    put(folder, "SYNOPSIS\n    python scripts/do-thing.py <slug> [-o <file>] [--dry-run]\n\n"
                "WHAT IT DOES\n    Writes: nothing.\n\n    The thing.\n\n",
        "WHAT IT DOES\n    Writes: nothing.\n\n    The thing.\n\n"
        "SYNOPSIS\n    python scripts/do-thing.py <slug> [-o <file>] [--dry-run]\n\n")
    assert script.out_of_shape(folder) == [
        ("do-thing.py", "SYNOPSIS, WHAT IT DOES, WHAT IT NEEDS, EXAMPLES are not in that order")]
    text, whole = script.listing(folder)
    assert not whole and "OUT OF SHAPE" in text


def test_what_it_does_opens_with_what_the_script_writes(script, folder):
    fault = [("do-thing.py", "WHAT IT DOES does not open with the line `Writes:`")]
    put(folder, "    Writes: nothing.\n\n", "")
    assert script.out_of_shape(folder) == fault
    put(folder, "    Writes: nothing.\n\n    The thing.\n", "    The thing.\n\n    Writes: nothing.\n")
    assert script.out_of_shape(folder) == fault      # further down is not the opening
    put(folder, "    Writes: nothing.\n", "    Writes: the file of -o.\n")
    assert script.out_of_shape(folder) == []


def test_an_option_of_the_parser_must_stand_in_the_synopsis(script, folder):
    put(folder, " [--dry-run]", "")
    assert script.out_of_shape(folder) == [("do-thing.py", "--dry-run is not in the SYNOPSIS")]
    put(folder, " [-o <file>]", " [--out <file>]")   # either name of an option will do
    assert script.out_of_shape(folder) == []
    put(folder, "--dry-run]", "--dry-run-first]")     # another option's name is not this one
    assert script.out_of_shape(folder) == [("do-thing.py", "--dry-run is not in the SYNOPSIS")]


def test_a_parser_made_past_the_shared_function_is_a_fault(script, folder):
    put(folder, "ap = ft.parser(__doc__)", "import argparse\n    ap = argparse.ArgumentParser()")
    assert script.out_of_shape(folder) == [
        ("do-thing.py", "its parser is not made by forge_tools.parser: --help does not print the header")]


def test_a_module_has_a_free_header(script, folder):
    (folder / "do-thing.py").unlink()
    assert script.out_of_shape(folder) == []


def test_every_script_of_the_engine_is_listed_and_keeps_the_shape(run_script, engine_root):
    r = run_script("forge-scripts")
    assert r.returncode == 0, r.stdout
    assert "OUT OF SHAPE" not in r.stdout
    names = sorted(p.name for p in (engine_root / "scripts").glob("*.py"))
    assert names
    for name in names:
        assert name in r.stdout, name


def test_help_prints_the_whole_header_of_every_command_with_a_parser(run_script, engine_root):
    made = [p for p in sorted((engine_root / "scripts").glob("*.py"))
            if "parser(__doc__" in p.read_text(encoding="utf-8") and p.name != "forge-scripts.py"]
    assert len(made) > 15
    for path in made:
        r = run_script(path.stem, "--help")
        assert r.returncode == 0, path.name
        assert f"{path.name} - " in r.stdout, path.name
        for part in ("SYNOPSIS", "WHAT IT DOES", "WHAT IT NEEDS", "EXAMPLES"):
            assert part in r.stdout, f"{path.name}: {part}"


def test_the_index_is_one_row_per_command_and_the_modules_by_name(script, folder):
    text, whole = script.index(folder)
    assert whole
    assert "| `do-thing.py` | do the thing a project needs done, once per round (POS.0010) |" in text
    assert "| `do_shared.py`" not in text
    assert "imported and never run: `do_shared.py`." in text
    (folder / "bare.py").write_text("import sys\n\nif __name__ == '__main__':\n    sys.exit(0)\n",
                                    encoding="utf-8")
    assert not script.index(folder)[1]


def test_write_makes_the_index_as_the_headers_say(script, run_script, engine_root, tmp_path):
    target = tmp_path / "made" / "scripts.md"
    r = run_script("forge-scripts", "--write", target)
    assert r.returncode == 0, r.stdout
    assert target.read_text(encoding="utf-8") == script.index(engine_root / "scripts")[0]
    assert run_script("forge-scripts", "forge-record", "--write", target).returncode == 2


def test_the_index_of_the_engine_is_what_its_headers_say(script, engine_root):
    page = engine_root / ".claude" / "reference" / "scripts.md"
    assert page.read_text(encoding="utf-8") == script.index(engine_root / "scripts")[0], (
        "the index is older than the headers: python scripts/forge-scripts.py --write")


def test_a_name_prints_the_header_and_an_unknown_name_refuses(run_script):
    r = run_script("forge-scripts", "forge-record")
    assert r.returncode == 0
    assert r.stdout.startswith("forge-record.py - ") and "SYNOPSIS" in r.stdout
    assert run_script("forge-scripts", "no-such-script").returncode == 1
    assert run_script("forge-scripts", "--help").returncode == 0
    assert run_script("forge-scripts", "one", "two").returncode == 2
