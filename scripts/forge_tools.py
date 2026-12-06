"""
forge_tools.py - what the conversion scripts share (md2pptx, md2docx):
finding an external tool on PATH, resolving paths, running a tool, the
headless Claude Code run; and the console set to UTF-8, which every
script that prints the text of documents or paths calls first, because a
Windows console defaults to a code page that cannot print the documents'
characters (.claude/reference/development.md, Portability); and the parser of a
command, whose --help prints the script's header (SOL.0620 of the forge
solution design). Not a command.

WHAT THE CONVERSIONS NEED (the one owner of this text)
    Every tool is resolved from PATH and never installed by a script
    (.claude/reference/development.md, Portability); the model of the claude
    engine is told to install and download nothing as well.

    pandoc, the engine of /render: install it yourself, one-off, from
    https://pandoc.org/installing.html (Windows: winget install
    JohnMacFarlane.Pandoc; macOS: brew install pandoc; Linux: your
    package manager).

    The claude engine, behind /publish: the `claude` CLI on PATH and
    the official document skill of the format, pptx or docx, under
    either of its names - anthropic-skills:<format> where Claude Code
    brings it, document-skills:<format> where the plugin does. Where
    neither is there, install the plugin yourself, one-off, from an
    interactive Claude Code session:
        /plugin marketplace add anthropics/skills
        /plugin install document-skills@anthropic-agent-skills
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def parser(doc, prog=None):
    """The argument parser of a script. Its --help prints the script's
    whole header and then the arguments as the parser has them: the
    header is where a script's help is written (SOL.0620 of the forge
    solution design), and the usage argparse makes stands beside its
    SYNOPSIS, so that an option one of the two lacks is seen."""
    return argparse.ArgumentParser(prog=prog, description=doc.strip(),
                                   formatter_class=argparse.RawDescriptionHelpFormatter)


def utf8_console():
    """Print UTF-8 whatever the console's code page; a no-op where the
    streams cannot be reconfigured (Python before 3.7, or a replaced
    stream)."""
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            try:
                s.reconfigure(encoding="utf-8", errors="replace")
            except (ValueError, OSError):
                pass


def say(text, colour=None):
    colours = {"red": "31", "green": "32", "yellow": "33", "cyan": "36", "grey": "90"}
    if colour and sys.stdout.isatty() and os.environ.get("NO_COLOR") is None:
        print(f"\033[{colours[colour]}m{text}\033[0m")
    else:
        print(text)


def fail(text):
    say(f"ERROR: {text}", "red")
    sys.exit(1)


def tool(name, hint):
    """The path of an external tool on PATH, or fail with `hint`."""
    p = shutil.which(name)
    if not p:
        fail(hint)
    return p


def existing(path, what, suffixes=None):
    """Resolve `path`, which must exist and, when `suffixes` is given,
    carry one of them."""
    p = Path(path)
    if not p.exists():
        fail(f"{what} '{path}' not found.")
    if suffixes and p.suffix.lower() not in suffixes:
        fail(f"{what} '{path}' is not a {' or '.join(suffixes)} file.")
    return p.resolve()


def run(cmd, cwd=None):
    """Run a tool, streaming its output; returns the exit code."""
    return subprocess.run(cmd, cwd=cwd).returncode


def size_kb(path):
    return round(Path(path).stat().st_size / 1024)


def claude_headless(prompt, model):
    """Run Claude Code non-interactively with the prompt, on the model,
    with the tools a document skill needs. Returns the exit code."""
    exe = tool("claude", "claude CLI not found on PATH - the claude engine runs on headless Claude Code.")
    return run([exe, "-p", prompt, "--model", model,
                "--allowedTools", "Skill,Read,Write,Edit,Bash,Glob,Grep"])
