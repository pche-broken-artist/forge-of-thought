---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 39c00c630f09dcf2
inputs:
  - .claude/reference/development.md#Portability
  - .claude/reference/development.md#GitHub
  - CLAUDE.md#The system's own project
  - .claude/reference/repository-layout.md
  - .claude/reference/scripts.md
  - scripts/hook-scripts.py
  - scripts/hook-shell.py
  - scripts/forge-scripts.py
  - scripts/forge-status.py
  - scripts/forge_repos.py
  - .claude/agents/check-engine.md
  - .claude/skills/test/SKILL.md
  - pytest.ini
  - projects/forge/10-intent.md#POS.0830
  - projects/forge/10-intent.md#POS.1900
  - projects/forge/10-intent.md#POS.1930
  - projects/forge/10-intent.md#POS.1950
  - projects/forge/40-solution-design.md#SOL.0620
  - projects/forge/40-solution-design.md#SOL.0890
  - projects/forge/40-solution-design.md#SOL.0900
  - projects/forge/40-solution-design.md#SOL.1050
---

# Add a script

A script of the forge is a Python file in `scripts/` that does one
job for Claude or for the principal (the person whose thinking is
forged, who decides everything). This page is for the extender who
writes a new script or changes one. It says how the script is
written so that it runs on every system, how its header documents
it, how it is tested, and how it reaches the index of the scripts.

## Before you start

A script is a change of the forge like any other. It is proved,
recorded and released as any change of the forge is, as
[Make a change to the forge](how-a-change-is-made.md) describes.

Before a script is changed, read `.claude/reference/development.md`.
It holds what applies only while the forge itself is developed, the
portability of the scripts among it.

Look in the index of the scripts first. The page
[Scripts](../reference/scripts.md) lists every script with what it is
for. The job you have in mind may already have a script.

## The files

- `scripts/<name>.py`: the new script, its help in its module
  docstring.
- One of the shared modules beside it, where the script needs what
  other scripts already use. The modules are `docs_map.py`,
  `forge_check.py`, `forge_docs.py`, `forge_repos.py`,
  `forge_shell.py` and `forge_tools.py`.
- `tests/`: one test file for the concern the script serves.
- `.claude/reference/scripts.md`: the index of the scripts. It is
  written by a script and never edited by hand.

## Steps

### 1. Write it to run on every system

The script is written to these rules:

- Python 3.8 or newer.
- Run as `python scripts/<name>.py`. `python` on PATH is the one
  prerequisite of the scripts. A system that has only `python3` gives
  it that name.
- Nothing Windows-only.
- Paths composed with `pathlib`.
- Processes started through `subprocess` with argument lists, never
  through a shell.
- External tools (`git`, `markitdown`, `pandoc`, `claude`) resolved
  from PATH and never installed by the script.
- Colour only on a terminal.
- Examples in the help free of platform-specific paths and
  invocations.
- No remote address (URL) and no author identity in the script.

The scripts are written to run unchanged on Linux and macOS. The
tests run in CI on Linux and Windows at every push. Nothing has run
on macOS. For macOS the whole set is the writing rule alone, so a
new script is written to the rule.

You should now see a script that names no path, tool location or
person of one machine.

### 2. Take a project by its slug or its path

A script that works on a project takes it in one of two forms:

- a bare word, which is a slug and means `projects/<slug>`;
- anything with a separator, or an absolute path, which is the
  project's directory taken as given.

The word `forge` stays the engine's own project. The project's name
is the `project` field of its project file, and the directory's name
where there is none. Every script resolves the project through the
one resolver in `forge_repos.py`. Because a copy of a project in a
temporary directory is reached by a path and by nothing else, the
tests depend on the path form.

You should now see the script accept both `<slug>` and the path of a
project directory.

### 3. Share what several scripts need

What several scripts share lives in one module beside them, never
twice. The modules are the six the index names, imported by path. A
module is imported and never run. Requests to GitHub go through
`forge_repos.py`, the one module that asks GitHub.

What calls git serves any remote and belongs to the forge itself.
What calls GitHub's own tool `gh` serves GitHub alone and is a matter
of the forge's development.

You should now see no code in the script that another script already
carries.

### 4. Put working files in `tmp/`

A script's working files go to the engine's working folder `tmp/`,
never to the system's temporary directory. The folder exists on every
clone, and its contents never enter git. Nothing in it is a source of
truth. A run there is kept for inspection and deleted by hand, never
by a script.

You should now see every file the script writes for itself under
`tmp/`.

### 5. Write the header

Each script carries its help in its module docstring, its header. The
header owns the script's facts, and the commands of the forge cite
it. The header of a command has one shape, in this order:

- The opening line `<name>.py - <what it is for>`. Its first sentence
  names the jobs the script does, not the way it does them. That
  sentence becomes the script's row in the index of the scripts.
- `SYNOPSIS`: every option the parser takes.
- `WHAT IT DOES`: it opens with the line `Writes:`, followed by what
  the script writes or by `nothing`. This tells reading from writing
  before a script is run.
- `WHAT IT NEEDS`.
- `EXAMPLES`, last.

Any further section stands between them, never after `EXAMPLES`. An
example names no project of an instance: it uses a placeholder such
as `<slug>`. A header carries neither the way the script came to be
nor a state that goes stale.

The parser of a command is made by `forge_tools.parser`, so that
`--help` prints the header. The header of a module (a shared file
that is imported, not run) is free.

You should now see the header printed whole by
`python scripts/forge-scripts.py <name>`.

### 6. Run it through the forge

A command that a script needs is run as `python scripts/<name>.py`.
A shell of Claude's runs a script of the forge, a call of git and the
tests, and refuses the rest. Why the scripts are the one door is
explained in [Persistence in git](../about/persistence-in-git.md).

A new or changed script is put to the principal at every run until
it is saved. Only a script that git has as committed runs without
asking. A script that lies outside the engine's `scripts/` folder is
asked as well. Why is explained in
[How the rules are held](../about/how-the-rules-are-held.md).

You should now see Claude ask the principal before each run of the
new script, until it is saved.

### 7. Write it into the index

A new script, or a changed first sentence of a header, is written
into the index of the scripts in the same round:

```
python scripts/forge-scripts.py --write
```

The index is never edited by hand. Two more forms of the same script
help along the way:

- `python scripts/forge-scripts.py`: lists the scripts and names every
  header out of shape, with what is wrong.
- `python scripts/forge-scripts.py <name>`: prints one header without
  running the script.

Where a script has a governing rule, the rule stands in `CLAUDE.md`
or in `.claude/reference/development.md`.

You should now see the script's row in
[Scripts](../reference/scripts.md), with the first sentence of its
header.

### 8. Write its test

A script is changed with its test. The tests live in `tests/`, one
test file per concern, and no script carries tests of its own. They
are run by `/test`. Pytest takes `tests/` as its path and puts
`scripts/` on the import path, so the shared modules import by name.

A test uses what the tests share:

- loading a script with a hyphen in its name as a module, without
  running it;
- running a script as the forge runs it, from the engine root;
- a copy of the fixture (a synthetic project kept in `tests/fixture`)
  in a temporary directory, as a repository with an origin where the
  test needs git.

A script that calls an external tool is tested for its failure
without the tool. The test checks that the script names the tool and
how it is installed. A test never runs on a live repository. What
the tests cover and what the fixture is are explained in
[The tests](../about/the-tests.md).

You should now see the new test among those `/test` runs.

## Prove it

Run the tests:

```
/test
```

Among the tests, one fails where the index and the headers differ,
and one holds the shape of the headers. How to run them and read the
result is in [Run the tests](../use/run-the-tests.md).

Run the check of the engine:

```
/check engine
```

It verifies that every file in `scripts/` has its row in the index
or stands among its modules, and that nothing named in the index is
missing on disk.

## Record and release

The script, its test and the rewritten index are recorded and
released as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes. A
release runs the tests first.

## A worked example

A made-up script, `forge-example.py`, lists the open threads of one
project. Its header reads:

```
forge-example.py - list the open threads of one project, each with
its title.

SYNOPSIS
    python scripts/forge-example.py <slug | path> [--closed]

WHAT IT DOES
    Writes: nothing.

    Reads the intent of the project named, by its slug or by the
    path of its directory, and prints one line per open thread;
    with --closed the closed threads as well.

WHAT IT NEEDS
    Python 3.8 or newer. `forge_docs.py`, `forge_repos.py` and
    `forge_tools.py` beside it. Nothing else.

EXAMPLES
    python scripts/forge-example.py <slug>
    python scripts/forge-example.py <slug> --closed
```

The first sentence names the job, not the way. `--closed` stands in
the synopsis because the parser takes it. `Writes: nothing` opens
what it does. The examples name a placeholder, no real project.

Its test is one file in `tests/` for this concern. It runs the
script as the forge runs it, on a copy of the fixture given by its
path. It checks that the open threads of the copy are printed and the
closed ones are not, and that `--closed` prints both. It touches no
live repository. Then `python scripts/forge-scripts.py --write` adds
the script's row to the index, and `/test` and `/check engine` come
back clean.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Run the tests](../use/run-the-tests.md): running the tests.
- [The tests](../about/the-tests.md): what the tests cover and what
  the fixture is.
- [Scripts](../reference/scripts.md): the scripts that exist, the
  index made from their headers.
- [How the rules are held](../about/how-the-rules-are-held.md): why a
  script is found through one page made from the headers, and why a
  new or changed script is asked before it runs.
- [Persistence in git](../about/persistence-in-git.md): why the
  scripts are the only door.
- [Add an engine](add-an-engine.md): a row of the engine script,
  which needs no script of its own.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
