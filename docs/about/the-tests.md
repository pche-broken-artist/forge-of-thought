---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 7056c1956f88e869
inputs:
  - projects/forge/10-intent.md#POS.1930
  - projects/forge/10-intent.md#POS.1940
  - projects/forge/10-intent.md#POS.1950
  - projects/forge/10-intent.md#POS.1960
  - projects/forge/10-intent.md#REJ.0510
  - projects/forge/10-intent.md#REJ.0520
  - projects/forge/10-intent.md#REJ.0530
  - projects/forge/40-solution-design.md#SOL.0900
  - projects/forge/40-solution-design.md#SOL.0830
  - pytest.ini
  - .github/workflows/tests.yml
  - .claude/skills/release/SKILL.md
  - templates/project.md
---

# The tests

The engine's tests are the automated checks of its scripts: they
catch what a change to a script breaks, before it reaches anyone
else. This page explains what they cover, the synthetic project they
run on and why they are kept in proportion rather than complete. It
is written for the extender who changes a script and for the
evaluator who wants to know how far the engine is tested.

## What it is

The scripts of the engine (the Python programs in `scripts/` that
Claude runs for the forge) have tests. The tests lie in `tests/` at
the engine root, beside the scripts they test. No script carries
tests of its own: `tests/` is the one place for them.

They are run by pytest from the engine root. The file `pytest.ini`
names `tests` as the place of the tests and puts `scripts` on the
import path, so that the shared modules of the scripts import by
name.

`/test` is the one door to them. It runs `python -m pytest`, with
any arguments you give passed through. How to run it is on
[Run the tests](../use/run-the-tests.md).

Pytest is the one thing a contributor installs beyond `python`. A
user of the engine never runs the tests and installs nothing for
them.

The tests are kept in proportion. They are enough to catch what a
change of a script breaks. They are never a suite for its own sake,
and no coverage figure is a target. A script is changed together
with its test, and a pull request on a script carries its test; how
that is done is on [Add a script](../extend/add-a-script.md).

## How it works

### What is tested

The tests cover, in this order:

- the deterministic cores, first:
  - the reading of front-matter;
  - the records of a history;
  - the reader of the documentation map (the generated file each
    page of the documentation is made from);
  - the judgement of the git hook over a command (the hook that lets
    Claude read git freely but sends every write through a script);
  - the ledger (the state of a project, made at read time from its
    documents);
  - the light check as a program;
- then the git scripts, on a copy of the fixture:
  - status, save, branch and pull;
  - the step of a conflict;
  - the ways of merging;
- the scripts that call pandoc, markitdown or the model, tested for
  their failure without the tool alone: such a test checks that the
  script fails and names the missing tool and how it is installed.

The scripts are run in the tests as subprocesses, the way Claude
runs them, rather than by importing their main function. The reason
given is that what is tested is then the command as the forge calls
it. Pytest was chosen over Python's built-in `unittest` because it is
the convention of the language and the one install.

### What is not tested

- what pandoc, markitdown and the model return;
- the skills;
- the agents;
- the text of `CLAUDE.md` (the core of the forge's rules);
- the run of the screenplay script that makes a video.

The reason these are left out is not recorded. The migration of a
project is not tested either, because a fixture of the current shape
gives it nothing to migrate.

### The fixture

`tests/fixture` is a synthetic thought project of the current shape,
with a made-up subject. It holds one of each kind of document the
scripts read:

- a brief;
- an intent of two versions, with their history companions;
- a thread open and one closed (a thread is one matter of a project
  set aside to be taken up later);
- a decision;
- a critique and a challenge;
- a source with its index;
- a recipe and its render.

Its project file carries `fixture: true`, the flag the template of a
project file names for a fixture. Its README says that it is a test
fixture and what it is for. It holds no ledger, because a test makes
one.

The fixture is never a copy of a real project. It never lies under
`projects/`.

A test never changes the fixture. It works on a copy of it in a
temporary directory. Where the test needs git, the copy is made a
repository with a bare origin beside it, and a second clone can stand
for another person's.

The fixture conforms to the light check. When a template changes and
the fixture no longer follows it, a test turns red. That red is the
signal wanted. The cost is a fixture kept by hand to the templates,
and this test enforces it.

### What the tests share

What the tests share lives in one file beside them,
`tests/conftest.py`. It holds the helpers every test uses, such as
loading a script, running a script as Claude runs it, copying the
fixture and turning the copy into a repository.

### A project by its slug or by its path

Every script takes a project in one of two ways:

- a bare word is a slug and means `projects/<slug>`;
- anything with a path separator, or an absolute path, is the
  project's directory itself, taken as given.

The commands of the forge still call the scripts by slug. A test
calls them by the path of its copy in the temporary directory, and
that path stands visibly in the command.

### Continuous integration

The same suite runs in CI (a service that runs the tests on its own
machines) at every push and every pull request of the engine. The
workflow is `.github/workflows/tests.yml`, and it runs these
combinations:

| System | Python |
|---|---|
| Linux | 3.8 |
| Linux | the newest stable |
| Windows | 3.8 |
| Windows | the newest stable |

macOS is not in the run, and stays out until someone asks for it.
Why it is left out is not recorded.

A test reads nothing of the git configuration of the machine it runs
on. The git tests run with an empty global configuration and no
system one. A user's machine may carry its own git settings for the
forge, such as a guard, stanzas or the registration of a merge
driver; none of them changes a result, and CI, which has none of
them, sees the same. The registration of the merge driver is tested
both present and absent.

How a run in CI ended is read after every push, as
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md)
describes.

### When the tests run

A release of the engine runs the tests first, before any check or
agent runs. A red test stops the release: the failures are reported
and the release does not run. Where pytest is not installed, the
release says that the tests did not run and goes on only on the word
of the principal (the person whose thinking is forged, who has the
final say). A release of a project other than the engine runs no
tests, because the tests are the engine's. The release is described
on [Release a version](../use/release-a-version.md).

A save never runs the tests. Every push runs them in CI instead. The
reason a save does not run them itself is not recorded.

## Why

- **A tree of scripts without one test** is the first thing a
  contributor looks for and the first thing a change breaks.
- **The release runs the tests first** so that a script that broke
  stops the release before it costs anything.
- **The fixture is synthetic** because real content does not belong
  in the public engine.
- **The fixture is not under `projects/`** because that directory is
  ignored by git: a fixture there would reach neither a contributor
  nor CI.
- **The tests work on a copy** because the git tests change what they
  run on, so a copy in a temporary directory is needed wherever the
  fixture lies.
- **The tests run in CI on more than one system** because the
  portability rule (the scripts run unchanged on Linux, macOS and
  Windows) then becomes a run instead of a writing rule. The rule
  itself is on [Persistence in git](persistence-in-git.md).
- **A test reads nothing of the machine** because a test that depends
  on the machine it runs on tests the machine.
- **A project is reached by a path** because a copy in a temporary
  directory is reached by a path and by nothing else, and a path is
  an argument like any other, visible in the command.

Two other ways of reaching a test project were weighed and dropped:

- **An environment variable naming the root of the projects**, read
  by the scripts for the tests. It was dropped because it is a
  setting hidden from the command, where a path is an argument
  everyone sees.
- **A branch in the scripts for a test project lying in `tests/`.**
  It was dropped because it puts into production code a path only
  the tests take. The copy the tests work on lies in a temporary
  directory, not in `tests/`, so the branch would be the hidden
  setting again in another form.

A copy of a real project as the fixture was dropped for the reasons
the fixture itself gives above.

## A worked example

A generic test of one git script, told in words:

1. The test asks for a copy of the fixture. The copy is placed in a
   fresh temporary directory; `tests/fixture` itself is untouched.
2. The test turns the copy into a git repository on `main`, with a
   local identity, one commit and a bare origin beside it. Git runs
   with an empty global configuration and no system one, so nothing
   of the machine's own settings takes part.
3. The test changes a document in the copy, then runs the script as
   Claude runs it, `python scripts/<name>.py`, giving the project as
   the path of the copy rather than a slug.
4. The test looks at what the script did to the copy and to its
   origin, and compares it with what the script promises.
5. When the test ends, the temporary directory goes with it. The
   next test starts again from a clean copy of the fixture.

The same test runs on your machine through `/test` and in CI on
Linux and Windows after every push.

For any term of the forge in one line, see the
[Glossary](../reference/glossary.md).

## See also

- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md): how the result of a run is read after every push.
- [Run the tests](../use/run-the-tests.md): running `/test`.
- [Add a script](../extend/add-a-script.md): changing a script with its test.
- [Persistence in git](persistence-in-git.md): the portability rule the tests make a run.
- [Release a version](../use/release-a-version.md): the release that runs the tests first.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
