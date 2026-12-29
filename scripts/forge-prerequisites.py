#!/usr/bin/env python3
"""
forge-prerequisites.py - say what the forge needs of this machine and
what of it is there: each tool with what it serves, found with its
version and path or missing with what does not work without it; run by
/setup, and whenever a tool is in doubt or the user asks what is
installed.

SYNOPSIS
    python scripts/forge-prerequisites.py

WHAT IT DOES
    Writes: nothing.

    A notice, never a gate: it prints one row per thing the forge
    uses, installs nothing, changes nothing and always ends with exit
    0, whatever is missing. No network: a tool is looked for on PATH
    and asked for its version, a Python package looked for where this
    Python finds its packages, without being loaded.

    The rows, in this order: what every command needs (git, 2.36 or
    newer for the identity per server, and the Python that runs this
    script, 3.8 or newer); then what serves one purpose only, which a
    user who does not need the purpose does not need either: gh
    (GitHub: what waits there, the runs, the release, the account),
    glab (the login to GitLab), pandoc (the Word document and the
    plain deck of /render), markitdown (/ingest of a document or a
    web page), claude (the designed file of /publish), ffmpeg and
    Pillow (a video), agy (/research on a second engine) and pytest
    (/test, for whoever develops the forge).

    A row says `found`, with the version the tool gave and where it
    lies; `old`, where a version is below what the forge needs;
    `missing`, with what does not work without it and the header that
    says how it is installed: this script owns no instruction of
    installing, each stays with the script that uses the tool
    (forge-scripts.py <name>). A tool that is there and did not give
    a version is `found` with that said.

    What it cannot see it says in a last line: the document skills of
    /publish, for Word and PowerPoint, are skills of Claude Code and
    lie on no PATH; the session says whether it has them, from its
    own list of skills (forge_tools.py, its header, names them and
    how the plugin is installed).

    A tool is found as the scripts find it: on PATH. One installed in
    a virtual environment is found while that environment is active
    and missing otherwise; doc2md also takes its path by
    --markitdown-path.

WHAT IT NEEDS
    Python; `forge_tools.py` beside it. Nothing else: it must run
    where everything else is missing.

EXAMPLES
    python scripts/forge-prerequisites.py
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_tools as ft  # noqa: E402

# name, how it is asked for its version (None: a Python package),
# the least version the forge needs, what it serves, what does not
# work without it, where its installing is said.
ROWS = (
    ("git", ["--version"], (2, 36), "every command of git",
     "nothing is saved, pulled or cloned", "https://git-scm.com"),
    ("gh", ["--version"], None, "GitHub: what waits there, the runs, the release, the account",
     "GitHub is not read; git itself works", ".claude/reference/git-login.md, GitHub"),
    ("glab", ["--version"], None, "the login to GitLab",
     "the login to GitLab goes by a token or a key", ".claude/reference/git-login.md, GitLab"),
    ("pandoc", ["--version"], None, "/render: the Word document and the plain deck",
     "a render stays Markdown", "forge_tools.py, its header"),
    ("markitdown", ["--version"], None, "/ingest of a document or a web page",
     "a binary document is registered as it is, not converted", "forge-scripts.py doc2md"),
    ("claude", ["--version"], None, "/publish: the designed .docx and .pptx",
     "no designed file; the plain one of /render is made", "forge_tools.py, its header"),
    ("ffmpeg", ["-version"], None, "a video (md2video)",
     "no video; the events for the player in the browser are made", "forge-scripts.py md2video"),
    ("Pillow", None, None, "a video (md2video)",
     "no video; the events for the player in the browser are made", "forge-scripts.py md2video"),
    ("agy", ["--version"], None, "/research on a second engine",
     "a research runs on the session model alone", "forge-scripts.py forge-engine"),
    ("pytest", None, None, "/test, for whoever develops the forge",
     "the tests do not run; no user needs them", "CONTRIBUTING.md"),
)

_PACKAGES = {"Pillow": "PIL", "pytest": "pytest"}


def numbers(text):
    """The first version in `text` as a tuple of numbers, () where it
    has none."""
    m = re.search(r"\d+(?:\.\d+)+", text or "")
    return tuple(int(n) for n in m.group(0).split(".")) if m else ()


def tool(name, args):
    """(where, version) of a tool on PATH: None and None where it is
    not there; the version empty where the tool gave none in ten
    seconds."""
    where = shutil.which(name)
    if not where:
        return None, None
    try:
        r = subprocess.run([where, *args], text=True, encoding="utf-8", errors="replace",
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                           stdin=subprocess.DEVNULL, timeout=10)
        first = next((line.strip() for line in r.stdout.splitlines() if line.strip()), "")
    except (OSError, subprocess.SubprocessError):
        first = ""
    m = re.search(r"\d+(?:\.\d+)+\S*", first)
    return where, m.group(0) if m else ""


def package(name):
    """(where, version) of a Python package, found without loading
    it."""
    import importlib.util
    try:
        spec = importlib.util.find_spec(_PACKAGES[name])
    except (ImportError, ValueError):
        spec = None
    if spec is None:
        return None, None
    try:
        from importlib import metadata
        version = metadata.version(name)
    except Exception:                      # no metadata module on 3.7, no record of the package
        version = ""
    return str(Path(spec.origin).parent) if spec.origin else "this Python", version


def rows():
    """One (name, state, version, where, serves, without, how) per
    thing the forge uses; state is found, old or missing."""
    out = []
    py = sys.version_info
    out.append(("python", "found" if py >= (3, 8) else "old",
                f"{py.major}.{py.minor}.{py.micro}", sys.executable,
                "every script of the forge", "3.8 or newer is needed", "https://www.python.org"))
    for name, args, least, serves, without, how in ROWS:
        where, version = tool(name, args) if args else package(name)
        if where is None:
            state = "missing"
        elif least and numbers(version) and numbers(version) < least:
            state = "old"
            without = ".".join(map(str, least)) + " or newer is needed: " + without
        else:
            state = "found"
        out.append((name, state, version or "", where or "", serves, without, how))
    return out


def main(argv):
    ft.utf8_console()
    ft.parser(__doc__).parse_args(argv)
    found = rows()
    width = max(len(r[0]) for r in found)
    for name, state, version, where, serves, without, how in found:
        colour = {"found": "green", "old": "yellow", "missing": "yellow"}[state]
        if state == "found":
            detail = f"{version or 'version not given'}  {where}"
        elif state == "old":
            detail = f"{version}  {where} - {without}"
        else:
            detail = f"{without}; how to install: {how}"
        ft.say(f"{name:<{width}}  {state:<7}  {serves} - {detail}", colour)
    missing = [r[0] for r in found if r[1] != "found"]
    print()
    print("Everything the forge uses is here." if not missing
          else "Not here or too old: " + ", ".join(missing)
               + ". A notice: the forge installs nothing, and each is needed only for what its row says.")
    print("Not seen from here: the document skills of /publish, for Word and PowerPoint. They are "
          "skills of Claude Code; the session says whether it has them (forge_tools.py, its header).")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
