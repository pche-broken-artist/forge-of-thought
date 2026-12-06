---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 98d658e195ffd7bb
inputs:
  - .claude/reference/development.md#Portability
  - CLAUDE.md#The system's own project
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
job for the forge's commands, and this page shows an extender how to
write a new one. The new script has to be portable, carry its own
documentation in its header, be tested together with its change and
be the one place its facts are stated.

## Before you start

The addition is recorded and released like any other change of the
forge. How that works is described in
[Make a change to the forge](how-a-change-is-made.md).

Read `.claude/reference/development.md` before you change a script.
That file holds what applies only while the forge itself is
developed, the portability of the scripts among it.

Check first whether the job already has a script. The scripts that
exist, each with what it is for, are listed in
[Scripts](../reference/scripts.md). The listing is made from the
scripts' own headers. Why a script is found through one page made
from the headers is described in
[How the rules are held](../about/how-the-rules-are-held.md). Running
`python scripts/forge-scripts.py` prints the same listing.

A new engine does not need a script of its own. It is a row of the
engine script, as described in [Add an engine](add-an-engine.md).

## The files

- `scripts/<name>.py`: the new script, with its help in its module
  docstring (its header).
- A module beside the scripts, where the new script shares code with
  others. What several scripts share lives in one module, never twice.
  There are five today:
  - `forge_repos.py`: the engine root, the git check, the list of
    repositories to visit, running git, and the one resolver of a
    project.
  - `forge_tools.py`: the parser for every command that takes
    arguments, a tool on PATH, resolving paths, the headless Claude
    Code run.
  - `forge_docs.py`: the front-matter, the records, the ledger tables,
    the index entries and the threads as the scripts read them.
  - `docs_map.py`: the reader of the documentation map.
  - `forge_check.py`: a finding and its report, the keys and comments a
    template owns.
- A test file in `tests/`: one file per concern, beside the scripts it
  tests.
- `.claude/reference/scripts.md`: the index of the scripts. It is
  written by a script and never edited by hand.

## Steps

1. **Write the script to the portability rules.** A script is Python
   3.8 or newer and is run as `python scripts/<name>.py`. The command
   `python` on PATH is the one prerequisite of the scripts; a system
   that has only `python3` gives it that name. Nothing in the script
   is Windows-only:
   - paths are composed with `pathlib`;
   - processes run through `subprocess` with argument lists, never a
     shell;
   - external tools (`git`, `markitdown`, `pandoc`, `claude`) are
     resolved from PATH and never installed by the script;
   - colour is printed only on a terminal;
   - the usage examples in the help are free of platform-specific
     paths and invocations.

   The script carries no URL and no identity. You should now see a
   script that names no machine, no account and no address of its
   own.

2. **Know what has run where.** The scripts are written to run
   unchanged on Linux and macOS. The tests run in CI on Linux and
   Windows at every push. Nothing has run on macOS: for macOS the
   whole set rests on the writing rule alone. Write a new script to
   the rule for that reason. You should now see no construct in the
   script that only one system offers.

3. **Write the header in its one shape.** The header of a command
   opens with `<name>.py - <what it is for>`. Its first sentence names
   the jobs the script does, not the way it does them. That sentence
   becomes the script's row in the index of the scripts. Then come
   these sections, under these names and in this order:
   - `SYNOPSIS`: every option the parser takes.
   - `WHAT IT DOES`: it opens with the line `Writes:`, followed by what
     the script writes, or `nothing`. The line lets a reader tell
     reading from writing before a script is run.
   - `WHAT IT NEEDS`: Python and what else the script needs.
   - `EXAMPLES`: last.

   A further section may stand between them, never after `EXAMPLES`.
   An example names no project of an instance; a placeholder such as
   `<slug>` stands in its place. A header carries neither the way the
   script came to be nor a state that goes stale. The header of a
   module (a file the commands import, with no main guard) is free.
   The smallest model of a command's header is that of
   `scripts/forge-status.py`; a model of a module is
   `scripts/forge_repos.py`. You should now see `python
   scripts/forge-scripts.py <name>` print your whole header.

4. **Make the parser through the shared module.** A command's parser
   is made by `forge_tools.parser`, so that `--help` prints the
   header. Every option you add to the parser with `add_argument` has
   to stand in the `SYNOPSIS`. You should now see `python
   scripts/<name>.py --help` print the header.

5. **Take a project by its slug or by its path.** A script that takes
   a project takes it by its slug or by the path of its directory,
   through the one resolver of `forge_repos.py`
   (`forge_repos.project_path`). A bare word is a slug and means
   `projects/<slug>`. Anything with a separator, or an absolute path,
   is the directory itself, taken as given. The project's name is the
   `project` field of its project file. A copy of a project in a
   temporary directory can be reached by its path and by nothing
   else. A path is an argument like any other, visible in the
   command. You should now see the script accept both `<slug>` and a
   path such as `./some/project`.

6. **Put working files in `tmp/`.** A script's working files go to
   the engine's working folder `tmp/`, never to the system's temporary
   directory. The folder exists on every clone and its contents never
   enter git. Nothing in it is a source of truth. A run is kept there
   for inspection and deleted by hand, never by a script. One folder
   in the engine keeps a run traceable on the machine. You should now
   see the script's working files, if it has any, under `tmp/`.

7. **Write the test with the script.** A script is changed together
   with its test. The tests live in `tests/`, one file per concern,
   and are run by `/test`. They use what the tests share in
   `tests/conftest.py`: a script with a hyphen in its name is loaded
   through its `load_script` fixture, and `scripts/` is on the import
   path, so the shared modules import by name. Further rules:
   - A script that calls an external tool is tested for its failure
     without the tool. The test checks that the message names the
     tool and how it is installed.
   - A test never runs on a live repository. The tests work on copies
     of the synthetic fixture project in a temporary directory.
   - Tests are kept in proportion: enough to catch what a change of
     the script breaks, never a suite for its own sake.

   What the tests cover and what the fixture is are described in
   [The tests](../about/the-tests.md). You should now see your new
   test pass when you run it.

8. **Write the index again.** A new script, or a changed first
   sentence of a header, is written into the index of the scripts in
   the same round:

   ```
   python scripts/forge-scripts.py --write
   ```

   The index is never edited by hand. Where a header cannot be read,
   nothing is written. You should now see
   `forge-scripts: index written: .claude/reference/scripts.md` and
   your script's row in [Scripts](../reference/scripts.md).

9. **State the governing rule where it has one.** Where the script
   carries out a rule of the forge, that rule stands in `CLAUDE.md` or
   in `.claude/reference/development.md`. The script itself is the one
   place of its own facts: the commands cite its header and do not
   repeat it. You should now see the rule stated once, and the
   commands that use the script pointing to it.

## Prove it

Run the listing of the scripts:

```
python scripts/forge-scripts.py
```

It lists every script and names, below the listing, every header out
of shape with what is wrong. It ends with exit code 1 where a header
is out of shape, missing or unreadable. Whether a first sentence names
every job of its script, and whether a `Writes:` line is true, no
program can say: that stays with you as the reader.

Run the tests:

```
/test
```

Among the tests, one fails where the index and the headers differ,
and one holds the shape of the headers. How to run them, and what you
need installed, is described in [Run the tests](../use/run-the-tests.md).

Run the engine check:

```
/check engine
```

It verifies that every file in `scripts/` has its row in the index or
stands among its modules, and that nothing named in the index is
missing on disk.

## Record and release

The script, its test and the rewritten index are recorded and
released like any change of the forge, as described in
[Make a change to the forge](how-a-change-is-made.md). A release runs
the tests first. Why the scripts are the only door to a write of git
is described in [Persistence in git](../about/persistence-in-git.md).

## A worked example

Suppose you add a made-up script `forge-example.py` that counts the
open items of one project and writes nothing. Its header could read:

```
forge-example.py - count the open items of one project and print the
sum.

SYNOPSIS
    python scripts/forge-example.py <slug | path> [--quiet]

WHAT IT DOES
    Writes: nothing.

    Reads the documents of the project named, by its slug or by the
    path of its directory, and prints how many items are open. With
    --quiet it prints the number alone. Exit code 0; 1 where the
    project is not found; 2 on a usage error.

WHAT IT NEEDS
    Python 3.8 or newer. `forge_repos.py` and `forge_tools.py` beside
    it. Nothing else.

EXAMPLES
    python scripts/forge-example.py <slug>
    python scripts/forge-example.py ./some/project --quiet
```

The first sentence names the job ("count the open items of one
project and print the sum"), and it becomes the row of the index.
`--quiet` is in the parser, so it stands in the `SYNOPSIS`. The
`Writes:` line says `nothing`. The example names `<slug>`, never a
real project. The project is resolved through
`forge_repos.project_path`, and the parser is made by
`forge_tools.parser`.

The test that goes with it is a new file in `tests/` for this one
concern. It loads the script through the `load_script` fixture,
because the name carries a hyphen. It runs the script on a copy of
the fixture project, reached by its path, and checks the printed sum.
It also checks that a project that does not exist ends with exit
code 1. Then `python scripts/forge-scripts.py --write` adds the row,
`/test` passes, and `/check engine` finds the script in the index.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Run the tests](../use/run-the-tests.md): running the tests.
- [The tests](../about/the-tests.md): what the tests cover and what
  the fixture is.
- [Scripts](../reference/scripts.md): the scripts that exist, the
  index made from their headers.
- [How the rules are held](../about/how-the-rules-are-held.md): why a
  script is found through one page made from the headers.
- [Persistence in git](../about/persistence-in-git.md): why the
  scripts are the only door.
- [Add an engine](add-an-engine.md): a row of the engine script, which
  needs no script of its own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
