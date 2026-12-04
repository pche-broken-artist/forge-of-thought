#!/usr/bin/env python3
"""
forge-scripts.py - list the forge's scripts, each with what it is for,
write the list as their index page, print the header of one, and say
which headers are out of shape: the way to a script when a job is at
hand (POS.2100, SOL.1050).

SYNOPSIS
    python scripts/forge-scripts.py
    python scripts/forge-scripts.py <name>
    python scripts/forge-scripts.py --write [<file>]

WHAT IT DOES
    Writes: nothing; with --write the index of the scripts,
    .claude/reference/scripts.md or the file named.

    No model, no git, no network. It runs none of the scripts and
    imports none: it reads their text. Every script of the forge
    carries its help in its module docstring, its header (SOL.0620 of
    the forge solution design).

    Without an argument it reads every `*.py` beside itself and prints
    the commands, one entry each, the name and the first sentence of
    that header; then the modules the commands share, by name alone,
    since they are imported and never run. A file is a command when
    it has a main guard. The listing is whole at every run and takes
    no word to search by. It is as good as the first sentences of the
    headers: a job that no sentence names may still have a script,
    and the headers are searched before it is said to have none.

    With a name (`forge-save`, `forge-save.py`) it prints that
    script's whole header without running it; a hook, which takes no
    `--help`, is read the same way.

    With --write it writes the index, a page with one row per command,
    its name and the first sentence of its header, and the modules by
    name: `.claude/reference/scripts.md`, the page the per-prompt hook
    points at (scripts/hook-walkthrough.py), or the file named, its
    directory made where missing. The page is never edited by hand: it
    is written again in the round that adds a script or changes a
    first sentence, and a test of the engine fails where the page and
    the headers differ. Where a header cannot be read nothing is
    written.

    Below the listing it names every command whose header is out of
    shape, with what is wrong. The shape is SOL.0620's: the header
    opens `<name>.py - <what it is for>` and carries SYNOPSIS, WHAT IT
    DOES, WHAT IT NEEDS and EXAMPLES under those names and in that
    order, EXAMPLES last and any further section between them; WHAT IT
    DOES opens with the line `Writes:`, what the script writes or
    `nothing`, so that reading is told from writing before a script is
    run; every option the script gives its parser by `add_argument`
    stands in the SYNOPSIS; and the parser is made by
    `forge_tools.parser`, so that `--help` prints the header. The
    options are read from the code as it is written: one taken another
    way is not seen. Whether a first sentence names every job of its
    script, and whether a `Writes:` line is true, no program can say;
    that stays with the reader.

    The listing is made from the headers at every run, so a script
    that is added, renamed or removed is in it or out of it at once,
    and what a script is for is written in one place, the script
    itself; the index is a copy this script alone makes. Exit code 0;
    1 where a file has no header or cannot be read as Python, where a
    header is out of shape and where no script carries the name given;
    2 on a usage error.

WHAT IT NEEDS
    Python 3.8 or newer. `forge_docs.py` and `forge_tools.py` beside
    it. Nothing else.

EXAMPLES
    python scripts/forge-scripts.py
    python scripts/forge-scripts.py forge-record
"""

import ast
import re
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import forge_docs as fd  # noqa: E402
import forge_tools as ft  # noqa: E402

WIDTH = 78
INDEX = HERE.parent / ".claude" / "reference" / "scripts.md"
INDEX_HEAD = """# Scripts

The scripts of the forge, each with what it is for, the first sentence
of its header. The page is made from the headers by
`python scripts/forge-scripts.py --write` and never edited by hand.
A script is run as `python scripts/<name>`; its whole header, the
synopsis and what it does, is printed by
`python scripts/forge-scripts.py <name>`.
"""
NO_HEADER = "NO HEADER: the file has no module docstring"
UNREADABLE = "UNREADABLE: the file could not be read as Python"
PARTS = ("SYNOPSIS", "WHAT IT DOES", "WHAT IT NEEDS", "EXAMPLES")
HEADING = re.compile(r"^([A-Z][A-Z ]*[A-Z])(?: \(.*\))?$")
WRITES = "Writes: "
SHAPE = ("OUT OF SHAPE (SOL.0620 of the forge solution design: a header opens "
         "`<name>.py - <what it is for>` and carries SYNOPSIS, WHAT IT DOES, WHAT IT NEEDS "
         "and EXAMPLES in that order, EXAMPLES last, WHAT IT DOES opening with the line "
         "`Writes:`, every option of the parser in the SYNOPSIS, the parser made by "
         "forge_tools.parser so that --help prints the header)")


def parsed(path):
    """The syntax tree of a file, or None where it cannot be read as
    Python."""
    try:
        return ast.parse(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, SyntaxError, ValueError):
        return None


def is_command(tree):
    """Whether a module has a main guard at its top level, which is
    what tells a command from a module the commands import."""
    for node in tree.body:
        if not isinstance(node, ast.If) or not isinstance(node.test, ast.Compare):
            continue
        sides = [node.test.left, *node.test.comparators]
        names = [s.id for s in sides if isinstance(s, ast.Name)]
        values = [s.value for s in sides if isinstance(s, ast.Constant)]
        if "__name__" in names and "__main__" in values:
            return True
    return False


def sentence(doc, name):
    """The first sentence of a header's first paragraph, without the
    file's name that opens it."""
    first = " ".join(doc.strip().split("\n\n")[0].split())
    first = re.sub(r"^" + re.escape(name) + r"\s+-\s+", "", first)
    return fd.first_sentence(first).rstrip(".")


def calls(tree, name):
    """The calls of a function or a method of that name in a module."""
    found = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        func = node.func
        if (isinstance(func, ast.Attribute) and func.attr == name) or (
                isinstance(func, ast.Name) and func.id == name):
            found.append(node)
    return found


def options(tree):
    """The options a script gives its parser, one tuple of names per
    `add_argument` call that names an option (`-o`, `--out`)."""
    found = []
    for node in calls(tree, "add_argument"):
        names = tuple(a.value for a in node.args
                      if isinstance(a, ast.Constant) and isinstance(a.value, str)
                      and a.value.startswith("-"))
        if names:
            found.append(names)
    return found


def part(lines, heads, title):
    """The lines of a header under one of its headings, up to the next
    heading; empty where the heading is missing."""
    for k, (i, found) in enumerate(heads):
        if found == title:
            end = heads[k + 1][0] if k + 1 < len(heads) else len(lines)
            return lines[i + 1:end]
    return []


def faults(name, doc, tree):
    """Where the header of a command departs from the shape of
    SOL.0620, one sentence each; empty where it keeps it."""
    out = []
    lines = doc.strip().splitlines()
    if not lines[0].startswith(name + " - "):
        out.append(f"does not open with `{name} - `")
    heads = [(i, m.group(1)) for i, m in ((i, HEADING.match(ln)) for i, ln in enumerate(lines)) if m]
    titles = [title for _, title in heads]
    missing = [p for p in PARTS if p not in titles]
    if missing:
        out.append("no " + ", ".join(missing))
    else:
        order = [titles.index(p) for p in PARTS]
        if order != sorted(order):
            out.append("SYNOPSIS, WHAT IT DOES, WHAT IT NEEDS, EXAMPLES are not in that order")
        if titles[-1] != "EXAMPLES":
            out.append(f"{titles[-1]} stands after EXAMPLES")
    does = [ln.strip() for ln in part(lines, heads, "WHAT IT DOES") if ln.strip()]
    if "WHAT IT DOES" in titles and not (does and does[0].startswith(WRITES)):
        out.append("WHAT IT DOES does not open with the line `Writes:`")
    synopsis = "\n".join(part(lines, heads, "SYNOPSIS"))
    for names in options(tree) if "SYNOPSIS" in titles else []:
        if not any(re.search(r"(?<![\w-])" + re.escape(n) + r"(?![\w-])", synopsis) for n in names):
            out.append(f"{names[-1]} is not in the SYNOPSIS")
    if calls(tree, "ArgumentParser"):
        out.append("its parser is not made by forge_tools.parser: --help does not print the header")
    return out


def read(directory):
    """Every `*.py` of a directory, by name: the name, its tree or None
    where it cannot be read as Python, and its header or None."""
    found = []
    for path in sorted(Path(directory).glob("*.py")):
        tree = parsed(path)
        doc = ast.get_docstring(tree) if tree is not None else None
        found.append((path.name, tree, doc if doc and doc.strip() else None))
    return found


def entries(directory):
    """One entry per `*.py` of a directory, by name: the name, what it
    is for, whether it is a command, and whether its header was read."""
    found = []
    for name, tree, doc in read(directory):
        if tree is None:
            found.append((name, UNREADABLE, True, False))
        elif doc is None:
            found.append((name, NO_HEADER, is_command(tree), False))
        else:
            found.append((name, sentence(doc, name), is_command(tree), True))
    return found


def out_of_shape(directory):
    """The commands of a directory whose header is out of shape, each
    with what is wrong; a module's header is free and a file without
    one is said in the listing."""
    found = []
    for name, tree, doc in read(directory):
        if tree is None or doc is None or not is_command(tree):
            continue
        for fault in faults(name, doc, tree):
            found.append((name, fault))
    return found


def listing(directory):
    """The listing as text, and whether every header was read and
    keeps its shape."""
    found = entries(directory)
    wrong = out_of_shape(directory)
    pad = max((len(name) for name, *_ in found), default=0) + 2

    def block(rows):
        return [textwrap.fill(what, WIDTH, initial_indent=name.ljust(pad),
                              subsequent_indent=" " * pad,
                              break_long_words=False, break_on_hyphens=False)
                for name, what in rows]

    commands = [(e[0], e[1]) for e in found if e[2]]
    modules = [e for e in found if not e[2]]
    out = ["The forge's scripts, read from their headers. Run one as",
           "`python scripts/<name>`; its whole header, the synopsis and what it",
           "does: `python scripts/forge-scripts.py <name>`.",
           "", "COMMANDS", *block(commands)]
    if modules:
        out += ["", "MODULES the commands share, imported and never run",
                textwrap.fill(", ".join(e[0] for e in modules), WIDTH,
                              break_long_words=False, break_on_hyphens=False),
                *block([(e[0], e[1]) for e in modules if not e[3]])]
    if wrong:
        out += ["", textwrap.fill(SHAPE, WIDTH), *block(wrong)]
    return "\n".join(out), all(e[3] for e in found) and not wrong


def index(directory):
    """The index of a directory's scripts as a Markdown page: one row
    per command, its name and what it is for, then the modules by
    name; and whether every header was read."""
    found = entries(directory)
    out = [INDEX_HEAD, "| Script | What it is for |", "|---|---|"]
    out += [f"| `{name}` | {what.replace('|', chr(92) + '|')} |"
            for name, what, command, _ in found if command]
    modules = [f"`{name}`" for name, _, command, _ in found if not command]
    if modules:
        out += ["", textwrap.fill("Modules the commands share, imported and never run: "
                                  + ", ".join(modules) + ".", 72,
                                  break_long_words=False, break_on_hyphens=False)]
    return "\n".join(out) + "\n", all(e[3] for e in found)


def header(directory, word):
    """The whole header of one script, named with or without `.py`;
    None where the directory has no such file or it has no header."""
    name = Path(word).name
    if not name.endswith(".py"):
        name += ".py"
    path = Path(directory) / name
    if not path.is_file():
        return None
    tree = parsed(path)
    doc = ast.get_docstring(tree) if tree is not None else None
    return doc.strip() if doc and doc.strip() else None


def main(argv):
    ft.utf8_console()
    ap = ft.parser(__doc__)
    ap.add_argument("name", nargs="?", help="a script, with or without .py: print its whole header")
    ap.add_argument("--write", nargs="?", const=str(INDEX), metavar="FILE",
                    help="write the index of the scripts: .claude/reference/scripts.md, or FILE")
    a = ap.parse_args(argv[1:])
    if a.write is not None:
        if a.name:
            ap.error("--write takes no script name")
        text, whole = index(HERE)
        if not whole:
            print(listing(HERE)[0])
            print("forge-scripts: a header could not be read; nothing written")
            return 1
        target = Path(a.write)
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print(f"forge-scripts: index written: {target}")
        return 0
    if not a.name:
        text, whole = listing(HERE)
        print(text)
        return 0 if whole else 1
    doc = header(HERE, a.name)
    if doc is None:
        print(f"forge-scripts: no script of that name with a header: {a.name};"
              " the listing: python scripts/forge-scripts.py")
        return 1
    print(doc)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
