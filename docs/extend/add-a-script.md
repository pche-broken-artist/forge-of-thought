---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: b85cbd205b170d3c
inputs:
  - .claude/reference/development.md#Portability
  - .claude/reference/development.md#GitHub
  - CLAUDE.md#The system's own project
  - .claude/reference/repository-layout.md
  - .claude/reference/scripts.md
  - scripts/hook-scripts.py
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
job or a few related jobs for Claude and for the principal (the
person whose thinking is being forged). This page is for an extender
who adds a new script or changes one. It shows how to write the
script so that it runs on more than one system, carries its own
help, comes with its test and is the one place its facts are
written.

## Before you start

- Read how a change of the forge is made, proved, recorded and
  released: [Make a change to the forge](how-a-change-is-made.md).
- A new script is recorded and released as any change of the forge.
- Before a script is changed, read the development file,
  `.claude/reference/development.md`. It holds what applies only
  while the forge itself is developed, the portability of the scripts
  among it.
- Look at the index of the scripts first: [Scripts](../reference/scripts.md).
  A job may already have a script.
- Terms of the forge are each explained in one line in the
  [Glossary](../reference/glossary.md).

## The files

- `scripts/<name>.py`: the new script. Its help is its module
  docstring, called its header.
- `.claude/reference/scripts.md`: the index of the scripts. It is
  made from the headers by a script and never edited by hand.
- `tests/`: the engine's tests, one test file per concern.
  `tests/conftest.py` holds what the tests share.
- `pytest.ini`: tells pytest to take `tests/` as the test path and
  to put `scripts/` on the import path. This is how the shared
  modules are imported by name.
- One of the shared modules, where the new script needs what other
  scripts already share (see step 4).

## Steps

1. **Write it in portable Python.** The script needs Python 3.8 or
   newer and is run as `python scripts/<name>.py`. Keep to these
   rules:
   - nothing Windows-only;
   - paths composed with `pathlib`;
   - processes run through `subprocess` with argument lists, never
     through a shell;
   - external tools (such as `git`, `markitdown`, `pandoc`,
     `claude`) resolved from PATH, never installed by the script;
   - colour only on a terminal;
   - usage examples in the header free of platform-specific paths;
   - no URL and no identity in the script.

   The scripts are written to run unchanged on Linux and macOS. The
   tests run in CI on Linux and Windows at every push. Nothing has run
   on macOS, so for macOS the rules above are all there is: write the
   new script to them.

   You should now see a script that composes no path by hand and
   names no machine, no remote and no person.

2. **Write its header.** The header of a command has one shape:
   - It opens with `<name>.py - <what it is for>`. The first sentence
     names the jobs the script does, not the way it does them. That
     sentence becomes the script's row in the index of the scripts.
   - `SYNOPSIS`: every option the script's parser takes.
   - `WHAT IT DOES`: it opens with the line `Writes:`, followed by
     what the script writes, or `nothing`. This way, whether a script
     only reads or also writes is known before it is run.
   - `WHAT IT NEEDS`: what must be installed and present.
   - `EXAMPLES`: always the last section. Any further section stands
     between `SYNOPSIS` and `EXAMPLES`.

   An example names no project of an instance (one installation of
   the forge): use a placeholder slug. A header carries neither how the
   script came to be nor a state that goes stale. The header of a
   shared module, which is imported and never run, is free in shape.
   `scripts/forge-status.py` is a small model of a command's header.

   You should now see `python scripts/forge-scripts.py <name>` print
   your header.

3. **Make the parser with the shared module.** A command that takes
   arguments gets its parser from the shared module `forge_tools.py`.
   Because of that, `--help` prints the header.

   You should now see `python scripts/<name>.py --help` print the
   same header.

4. **Share, never copy.** What several scripts share lives in one
   module beside them, imported by path. There are five today:
   - `forge_repos.py`: the engine root, running git, the list of
     repositories to visit, the resolver of a project, the requests
     to GitHub;
   - `forge_tools.py`: the parser, a tool found on PATH, the
     resolving of paths;
   - `forge_docs.py`: the front-matter, the records and the other
     parts of a document as the scripts read them;
   - `docs_map.py`: the reader of the documentation map;
   - `forge_check.py`: a finding of a check and its report.

   `scripts/forge_repos.py` is a model of a shared module.

   You should now see no piece of logic in your script that another
   script already holds.

5. **Take a project by its slug or its path.** A script that works on
   a project takes it in one of two forms. A bare word is a slug and
   means `projects/<slug>`. Anything with a separator, or an absolute
   path, is the project's directory, taken as given. The word `forge`
   stays the engine's own project. Resolve the argument through the
   one resolver in `forge_repos.py`, never on your own. A path is
   accepted because a copy of a project in a temporary directory, as
   the tests make it, can be reached by a path and by nothing else.

   You should now see the script accept both `my-project` and the
   path of a project directory.

6. **Put working files in `tmp/`.** Files a script makes while it
   works go to `tmp/` at the engine root, the forge's one working
   folder. They never go to the system's temporary directory. Make
   the subfolder you need. The folder is in git, its contents never.
   Nothing in it is a source of truth, and a script never deletes a
   run from it. One folder is used so that a run can be traced on the
   machine and the deny rules of a profile have one path to name.

   You should now see the script's working files under `tmp/` and
   nowhere else.

7. **Keep GitHub apart from git.** What calls `git` serves any remote.
   What calls GitHub's own tool `gh` serves GitHub alone and belongs to
   the development of the forge. Its requests go through the one module
   that asks GitHub, `forge_repos.py`.

   You should now see no call of `gh` in your script outside that
   module.

8. **Write its test.** A script is changed with its test. Put the
   test in `tests/`, one test file per concern, and use what
   `tests/conftest.py` shares, such as:
   - loading a script whose name has a hyphen, without running it;
   - running a script as the forge runs it, from the engine root;
   - a copy of the synthetic fixture project in a temporary
     directory, as a repository with a bare origin where git is
     needed.

   A script that calls an external tool is tested for its failure
   without the tool: it must name the tool and say how it is
   installed. Never test on a live repository. What the tests cover
   and what the fixture is: [The tests](../about/the-tests.md).

   You should now see your test pass in `/test`.

9. **Write the index again.** A new script, or a changed first
   sentence, is written into the index in the same round:

   ```
   python scripts/forge-scripts.py --write
   ```

   Never edit the index by hand. Where the script has a governing
   rule, that rule stands in `CLAUDE.md` or in the development file.

   You should now see the script's row in
   `.claude/reference/scripts.md`.

### Running it before it is saved

Claude Code runs a hook (a program started before each command
Claude sends) on the scripts. Only a script whose content git has as
the last commit runs without asking. A new or changed script, and one
that resolves outside the engine's `scripts/` folder, is put to the
principal at every run until it is saved. Why the forge asks: [How the rules are held](../about/how-the-rules-are-held.md).
Why the scripts are the only door to a write of git:
[Persistence in git](../about/persistence-in-git.md).

## Prove it

```
python scripts/forge-scripts.py
```

This lists the scripts, each with the first sentence of its header,
and names below the list every header out of shape, with what is
wrong.

```
python scripts/forge-scripts.py <name>
```

This prints the whole header of one script without running it.

```
/test
```

This runs the engine's tests. Among them, one fails where the index
and the headers differ, and one holds the shape of the headers.
Where pytest is missing, install it with
`python -m pip install pytest`. How to run them:
[Run the tests](../use/run-the-tests.md).

```
/check engine
```

This check verifies, among other things, that every file in
`scripts/` has its row in the index or stands among its modules, and
that nothing named in the index is missing on disk.

## Record and release

The new script is recorded and released as any change of the forge:
[Make a change to the forge](how-a-change-is-made.md). A release of
the engine runs the tests first.

## A worked example

Say you add a script that counts the open items of one project. Its
header could read:

```
count-items.py - count the open items of one project and print the
sum by kind.

SYNOPSIS
    python scripts/count-items.py <slug | path> [--kind KIND]

WHAT IT DOES
    Writes: nothing.

    Reads the documents of the project named and prints one line per
    kind of item with the number that is open. With --kind only that
    kind.

WHAT IT NEEDS
    Python 3.8 or newer. forge_repos.py and forge_tools.py beside it.

EXAMPLES
    python scripts/count-items.py my-project
    python scripts/count-items.py my-project --kind THR
```

The first sentence names the job, not the way. `--kind` is the one
option the parser takes, and it stands in the `SYNOPSIS`. `Writes:`
opens `WHAT IT DOES`. The example uses the placeholder slug
`my-project`.

The test that goes with it, in words: in its own test file, the test
takes a copy of the fixture project in a temporary directory, runs
the script on it by the path of that copy, as the forge runs a
script, and checks that the printed sums match the fixture. Then you
write the index again with `python scripts/forge-scripts.py --write`,
and `/test` passes.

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

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
