#!/usr/bin/env python3
"""
forge-report.py - give a reviewer's report its unique name, renaming
the file in place, and take the path of this machine out of its text.

SYNOPSIS
    python scripts/forge-report.py <path>

WHAT IT DOES
    Writes: the one file given, its paths of this machine rewritten
    and its name completed in place.

    No model involved, no git. The command that files a report
    (`/critique`, `/challenge`, `/check`) writes it into the project's
    `reviews/` or `challenges/` under its date, kind and name,
    `YYYY-MM-DD-<kind>-<name>.md`, and then calls this script with the
    file's path. The script reads the file and first replaces the path
    of the engine's root on this machine, written with either slash,
    by the path from the root (`projects/forge/ledger.md:12`; the root
    alone becomes `.`), saying in a line how many places it changed: a
    path of the machine is an instance fact and a report is a public
    file (POS.0950). Then it takes the local time to the minute and
    the first four hex characters of the SHA-256 of the file's bytes,
    renames the file in place to
    `YYYY-MM-DD-<kind>-<name>-HHMM-<hash>.md` and prints the new path
    as its last line, which the command then cites in the ledger.
    Nothing else is read or written. The rule of the name is POS.1720
    of the forge intent, both realised by SOL.0810: two branches must
    not make the same name, and the first report of a day on two
    branches would; the names given before the rule stay as they are.
    A path outside the engine's root, a home directory for one, is not
    recognised and stays.

    It refuses, exit 1, with the reason printed: a path that is not a
    file; a name that already carries the tail `-HHMM-<hash>`; a name
    that ends in a run number (`-2.md`), since the tail alone tells two
    runs apart; a target name that exists. It changes no file but the
    one it was given.

WHAT IT NEEDS
    Python 3.8 or newer. Nothing else.

EXAMPLES
    python scripts/forge-report.py projects/forge/reviews/2026-10-18-critique-clarity.md
    -> projects/forge/reviews/2026-10-18-critique-clarity-1732-8a3f.md
"""

import hashlib
import os
import re
import sys
from datetime import datetime
from pathlib import Path

from forge_repos import ENGINE_ROOT

TAIL = re.compile(r"-\d{4}-[0-9a-f]{4}\.md$")
RUN = re.compile(r"-\d{1,2}\.md$")


def from_root(text, root=ENGINE_ROOT):
    """The text with every path under `root` written from the root, and
    how many places changed. The root is matched with either slash; what
    follows it up to white space or a closing mark is the path, its
    backslashes turned to slashes; the root alone becomes `.`. A longer
    name that only begins like the root is left alone."""
    posix = Path(root).as_posix().rstrip("/")
    forms = sorted({posix, posix.replace("/", "\\")}, key=len, reverse=True)
    pattern = re.compile(
        "(?:" + "|".join(re.escape(f) for f in forms) + ")"
        r"(?:[\\/]([^\s`'\"<>|)\]},;]*)|(?![\w.\-]))",
        re.IGNORECASE if os.name == "nt" else 0)

    def rewrite(match):
        rest = (match.group(1) or "").replace("\\", "/").lstrip("/")
        return rest or "."

    return pattern.subn(rewrite, text)


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(argv) == 2 else 2
    path = Path(argv[1])
    if not path.is_file():
        print(f"forge-report: not a file: {path}")
        return 1
    if TAIL.search(path.name):
        print(f"forge-report: already named with time and hash: {path.name}")
        return 1
    if RUN.search(path.name):
        print(f"forge-report: a run number before the tail: {path.name};"
              " file it under its plain name, the time and the hash tell"
              " two runs of a day apart (POS.1720)")
        return 1
    if path.suffix != ".md":
        print(f"forge-report: not a Markdown file: {path.name}")
        return 1
    data = path.read_bytes()
    try:
        text, changed = from_root(data.decode("utf-8"))
    except UnicodeDecodeError:
        print(f"forge-report: not UTF-8, its paths not read: {path.name}")
        changed = 0
    if changed:
        data = text.encode("utf-8")
    digest = hashlib.sha256(data).hexdigest()[:4]
    stamp = datetime.now().strftime("%H%M")
    target = path.with_name(f"{path.stem}-{stamp}-{digest}.md")
    if target.exists():
        print(f"forge-report: target exists: {target}")
        return 1
    if changed:
        path.write_bytes(data)
        print(f"forge-report: {changed} path{'s' if changed != 1 else ''} of this"
              " machine written from the engine root (POS.0950)")
    path.rename(target)
    print(target.as_posix())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
