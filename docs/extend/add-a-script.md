---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 86bc6d87f132b0ab
inputs:
  - CLAUDE.md#Portability
  - .claude/reference/repository-layout.md
  - .claude/reference/scripts.md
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
mechanical job for Claude or for you, such as saving to git, making the
ledger (the file that holds the state of a project) or converting a
document. This page is for the extender: whoever adds a new script to
the engine (the forge's own repository, beside which the projects
live). It says how the script is written so that it runs on any
system, describes itself in its header, comes with its test and is the
one place its facts are written. Every term of the forge is explained
in one line in the [Glossary](../reference/glossary.md).

## Before you start

A new script is a change of the forge like any other. How a change is
proved, recorded and released is [Make a change to the
forge](how-a-change-is-made.md). The script is recorded and released as
any change of the forge.

Look first whether a script for the job exists already. The scripts
that exist are listed, each with what it is for, in
[Scripts](../reference/scripts.md). That list is made from the headers
of the scripts themselves. Why a script is found through one page made
from the headers is explained in [How the rules are
held](../about/how-the-rules-are-held.md).

## The files

- `scripts/<name>.py`: the new script.
  A command has a main guard and is run as `python scripts/<name>.py`.
- `scripts/forge_repos.py`, `scripts/forge_tools.py`,
  `scripts/forge_docs.py`, `scripts/docs_map.py`,
  `scripts/forge_check.py`: the five modules the scripts share.
  They are imported and never run.
- `.claude/reference/scripts.md`: the index of the scripts.
  It holds one row per command and is written by
  `python scripts/forge-scripts.py --write`, never by hand.
- `tests/`: the engine's tests, one test file per concern.
  `tests/conftest.py` holds what the tests share, and `tests/fixture`
  is the synthetic project the tests copy.
- `pytest.ini`: how pytest runs the tests.
  It takes `tests/` as the test path and puts `scripts/` on the import
  path, so a test imports a shared module by its name.
- `CLAUDE.md`: where a script has a governing rule, the rule stands
  here.
- `tmp/`: the engine's working folder.
  A script that needs working files writes them here.

What each shared module holds, and which scripts it serves:

- `forge_repos.py`: the engine root, the git check, the list of
  repositories to visit and running git, for the five git scripts.
  It also holds the one resolver of a project, described under Steps.
- `forge_tools.py`: the parser, for every command that takes
  arguments.
  It also holds finding a tool on PATH, resolving paths and the
  headless Claude Code run, for the three conversions.
- `docs_map.py`: the reader of the documentation map, for the three
  documentation scripts.
- `forge_docs.py`: the front-matter, the records, the ledger tables,
  the index entries and the threads as the scripts read them, for
  `forge-ledger`, `forge-migrate` and `forge-history`.
- `forge_check.py`: a finding and its report, and the keys and
  comments a template owns, for `forge-check`.

## Steps

### 1. Write it to run everywhere

The scripts are written to run unchanged on Linux and macOS as well as
on Windows. Follow these rules:

- Python 3.8 or newer.
- The script is run as `python scripts/<name>.py`.
  `python` on PATH is the one prerequisite of the scripts.
- Nothing Windows-only.
- Paths are composed with `pathlib`.
- Processes are run through `subprocess` with argument lists, never
  through a shell.
- External tools (such as `git`, `markitdown`, `pandoc`, `claude`) are
  resolved from PATH.
  The script never installs one.
- Colour only when the output goes to a terminal.
- Usage examples in the header are free of platform-specific paths and
  invocations.
- No URL and no identity in the script.
  No remote address, no author name, no first-run setup: git
  configuration belongs to the user.

The tests run in CI on Linux and Windows at every push. Nothing has
run on macOS. For macOS these rules are all there is, so a new script
is written to them.

You should now see a script that uses no path, command or tool that
exists on one system only.

### 2. Take a project by its slug or by its path

A script that works on a project takes it in one of two forms:

- a slug (the short name of a project): a bare word, meaning
  `projects/<slug>`;
- a path: anything with a separator, or absolute, is the project's
  directory as given.

Do not write this rule again. Use the one resolver,
`forge_repos.project_path`, which the shared module provides. The
module also gives `is_path` (the rule itself), `project_label` (how a
report names the target) and `project_file` (the project's name). A
copy of a project in a temporary directory is reached by a path and by
nothing else. Taking a path is what lets the tests run the script on a
copy.

You should now see the script accept both `<slug>` and the path of a
project's directory.

### 3. Share instead of repeating

What several scripts share lives in one module beside them and never
twice. Before writing a helper, look in the five shared modules above.
Where a new piece is needed by more than one script, it goes into the
module whose concern it is. A module is imported by path from
`scripts/`, as the existing scripts do.

You should now see no function in the new script that already exists
in a shared module.

### 4. Write the working files into `tmp/`

`tmp/` at the engine's root is the one working folder of the forge.
A script that keeps working files makes its own subfolder there. It
never writes into the system's temporary directory. Nothing in `tmp/`
enters git, and nothing in it is a source of truth: no check, ledger or
history reads it. A run is kept there for inspection and deleted by
hand, never by a script.

You should now see every working file of the script land under `tmp/`.

### 5. Write the header

Each script carries its help in its module docstring: its header. The
header is the one place the script is described. The commands of the
forge cite it instead of repeating it. The header of a command has one
shape:

- It opens `<name>.py - <what it is for>`.
  The first sentence names the jobs the script does, not the way it
  does them. That sentence becomes the script's row in the index of the
  scripts.
- `SYNOPSIS`: every option the parser takes.
- `WHAT IT DOES`: it opens with the line `Writes:`, which says what the
  script writes, or `nothing`.
  The reader can then tell a script that reads from one that writes
  before running it.
- `WHAT IT NEEDS`: the Python version, the shared modules beside it,
  the external tools.
- `EXAMPLES`: always last.

Any further section stands between `SYNOPSIS` and `EXAMPLES`, under a
name of its own. An example names no real project: it uses a
placeholder such as `<slug>`. A header carries neither the way the
script came to be nor a state that goes stale.

Make the parser of a command with `forge_tools.parser`. That way
`--help` prints the header. The header of a shared module is free of
this shape.

You should now see the header printed whole by
`python scripts/forge-scripts.py <name>`.

### 6. Write the index again

Write the index of the scripts again in the same round in which you
add the script. Do the same whenever you change the first sentence of
a header:

```
python scripts/forge-scripts.py --write
```

The index is never edited by hand. Run bare, the same script lists the
scripts and names every header out of shape, with what is wrong:

```
python scripts/forge-scripts.py
```

Whether the first sentence names every job of its script, and whether
the `Writes:` line is true, no program can say. Read them yourself.

You should now see the new script's row in
`.claude/reference/scripts.md` and no header named out of shape.

### 7. Write its test

A script is changed with its test. The tests live in `tests/`, one
test file per concern, run by `/test`. No script carries tests of its
own. The tests share these, from `tests/conftest.py`:

- `load_script`: a script with a hyphen in its name, loaded as a module
  without running its main.
- `run_script`: a script run as the forge runs it,
  `python scripts/<name>.py` from the engine root.
- `project`: a copy of the fixture.
- `git_env`: git with an empty global configuration and no system one.
- `repo` and `other_clone`: the copy as a repository with a bare
  origin, and a second clone.

Rules for the test:

- Never a test on a live repository.
  A test works on a copy of the fixture in a temporary directory.
- A script that calls an external tool is tested for its failure
  without the tool.
  The test checks that the script names the tool and how it is
  installed.
- In proportion: enough to catch what a change of the script breaks.

You should now see the new test pass under `/test`.

## Prove it

Run the tests:

```
/test
```

Among the tests, one fails where the index of the scripts and the
headers differ, and one holds the shape of the headers. How to run the
tests and read the result is [Run the tests](../use/run-the-tests.md).
What the tests cover and what the fixture is: [The
tests](../about/the-tests.md).

Run the check of the engine:

```
/check engine
```

It verifies that every file in `scripts/` has its row in the index or
stands among its modules, that its governing rule stands in `CLAUDE.md`
where it has one, and that nothing named in the index is missing on
disk.

## Record and release

The new script is recorded and released as any change of the forge,
as [Make a change to the forge](how-a-change-is-made.md) describes. A
release of the engine runs the tests first. The same tests run in CI
at every push.

## A worked example

Imagine a new script, `forge-example.py`, that lists the open threads
of one project. Its header, in the shape above:

```
forge-example.py - list the open threads of one project, each with
its title.

SYNOPSIS
    python scripts/forge-example.py <slug | path>

WHAT IT DOES
    Writes: nothing.

    Reads the threads of the project named and prints one line for
    each that is open.

WHAT IT NEEDS
    Python 3.8 or newer. `forge_repos.py`, `forge_docs.py` and
    `forge_tools.py` beside it. Nothing else.

EXAMPLES
    python scripts/forge-example.py <slug>
```

The script takes the project through `forge_repos.project_path`, reads
the threads through `forge_docs.py`, and makes its parser with
`forge_tools.parser`. It calls no external tool. After writing it, you
run `python scripts/forge-scripts.py --write`, and the index gains the
row "list the open threads of one project, each with its title".

The test that goes with it, in words: a new test file in `tests/` for
this concern takes `project`, a copy of the fixture. It runs the
script through `run_script`, passing the copy by its path. It asserts
that the open threads of the copy are listed and that no closed one
is. Nothing of a real project is touched. Then `/test` and
`/check engine` prove it, and the change is recorded and released.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Run the tests](../use/run-the-tests.md): running the tests.
- [The tests](../about/the-tests.md): what the tests cover and what the
  fixture is.
- [Scripts](../reference/scripts.md): the scripts that exist, the index
  made from their headers.
- [How the rules are held](../about/how-the-rules-are-held.md): why a
  script is found through one page made from the headers.
- [Persistence in git](../about/persistence-in-git.md): why the scripts
  are the only door.
- [Add an engine](add-an-engine.md): a row of the engine script, which
  needs no script of its own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
