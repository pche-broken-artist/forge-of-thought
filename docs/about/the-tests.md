---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: db13e289815de674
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

The engine's tests are a suite that checks the forge's scripts, run
on a made-up project called the fixture. This page explains what the
tests cover, what the fixture is, how a test uses it and why the
suite is kept in proportion rather than complete. It is written for
someone who extends the engine and for someone who evaluates it.
Every term of the forge used here is defined in one line in the
[Glossary](../reference/glossary.md).

## What it is

The engine's scripts have tests.
The tests lie in `tests/` at the engine root, beside the scripts they
test.
They are run by pytest from the engine root.
`pytest.ini` names `tests` as the place of the tests and puts
`scripts` on the import path, so that the shared modules of the
scripts import by name.

`/test` is the one door to the tests.
The command it runs is `python -m pytest`, with any arguments you
give passed through.
How to run it is on [Run the tests](../use/run-the-tests.md).

Pytest is the one thing a contributor installs beyond `python`.
A user of the engine never runs the tests and installs nothing for
them.

The suite is in proportion.
It holds enough to catch what a change of a script breaks.
It is never a suite for its own sake, and no coverage figure is its
target.
What counts is the kind of thing a test catches, not how many tests
there are.

A script is changed together with its test, and a pull request on a
script carries the test.
How such a change is made is on [Add a script](../extend/add-a-script.md).

## How it works

### What is tested

The tests were built in an order, and they cover the scripts in that
order.

First the deterministic cores, the parts whose answer depends on
their input alone:

- the front-matter of a document;
- the records of a history (the append-only companion that says what
  changed in a versioned document, and why);
- the reader of the documentation map (the file the pages of the
  documentation are made from);
- the git hook's judgement over a command (whether a git command
  Claude wants to run is allowed, denied or put to the principal, the
  person whose thinking is forged);
- the ledger made from the documents (the ledger is the single source
  of truth for the state of a project, built at read time);
- the light check as a program (the mechanical check of conformance
  with the conventions).

Then the git scripts, run on a copy of the fixture made a repository:

- status, save, branch and pull;
- the step of a conflict, both standing and finished;
- a standing rebase, which is refused;
- a derived file (a file generated from others) taken as ours where
  the merge driver is registered, and left in conflict where it is
  not;
- a merge made by hand, pushed as it stands;
- what the word `forge` names in the commands of git: the engine and
  the forge's own project beside it.
  This runs on a throwaway engine, both before the forge's own
  project became a repository of its own and after.

A script that calls pandoc, markitdown or the model is tested for its
failure without the tool alone.
The test runs it with an empty search path and checks that the script
fails naming the tool it lacks.
What the tool returns is not tested.

Some things are not tested at all:

- the skills;
- the agents;
- the text of the core instructions (`CLAUDE.md`);
- the run of the script that makes a video from a screenplay.

The reason these are left out is not recorded.

### The fixture

The fixture is `tests/fixture`.
It is a synthetic thought project of the current shape, with a
made-up subject.
It holds one of each kind of document the scripts read:

- the project file, carrying `fixture: true`;
- a brief and an intent, each with its history companion, the intent
  at its second draft version;
- a thread open and one closed;
- a decisions file with one verdict;
- a critique with two findings and a challenge with one open
  challenge;
- a source with its index, and an empty research index;
- a recipe with its companion, and a README rendered from it.

It has no ledger, because a test makes one.
Its own README says that it is a test fixture and what it is for.

The fixture is never a copy of a real project.
It never lies under `projects/`.

A test never changes the fixture.
It works on a copy of it in a temporary directory.
Where the test needs git, the copy is made a repository on `main`,
with a local identity, one commit and a bare origin beside it.
Some tests add a second clone of it, as another person's.

The fixture conforms to the light check.
A template the fixture no longer follows therefore turns a test red,
and that is the signal wanted.
The cost is a fixture kept to the templates by hand.

### What the tests share

What the tests share lives in one file beside them,
`tests/conftest.py`:

- a script loaded as a module without running its main (needed for a
  script with a hyphen in its name);
- a script run as the forge runs it, `python scripts/<name>.py` from
  the engine root;
- the copy of the fixture in a temporary directory;
- git with an empty global configuration, no system one and no
  terminal prompt;
- the copy made a repository with a bare origin, and a second clone;
- a throwaway engine as a repository with a bare origin.

The tests themselves are one file per concern.
No script carries tests of its own.
The scripts are run as separate processes rather than imported, so
that what is tested is the command as the forge calls it.
Each test gets its own copy of the fixture rather than sharing one
repository.
Correctness is bought with a longer run.

### A project by its slug or by its path

Every script takes a project in one of two ways.
A bare word is a slug and means `projects/<slug>`.
Anything with a path separator, or an absolute path, is the project's
directory itself, taken as given.
The project's name is the `project` field of its project file, or the
directory's name where the field is missing.
`forge` always means the engine's own project.

The commands of the forge call the scripts by slug.
A test reaches its copy of the fixture by the path of the temporary
directory, written in the command.

### CI

CI runs the same suite at every push and every pull request of the
engine.
The workflow is `.github/workflows/tests.yml`.
It runs on Linux and on Windows, each with Python 3.8 and with the
newest Python.
It installs pytest and runs `python -m pytest`.
macOS is not in the matrix until someone asks for it.

The git tests read nothing of the git configuration of the machine
they run on.
They run with an empty global configuration and no system one.
The identity is set in the throwaway repository alone.
The user's guard, his stanzas and his registration of the merge
driver therefore change nothing, and CI, which has none of them, sees
the same.
The registration is tested both present and absent.

How a run in CI ended is read after every push, as
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md)
describes.

### Tests and the release

A release of the engine runs the tests through `/test` before any
check or agent runs.
This is so that a script that broke stops the release before the
release costs anything.
A red test stops the release.
Where pytest is not installed, the release says that the tests did
not run and goes on only on the principal's word.
A release of a project runs no tests, because the tests belong to the
engine.
How a release runs is on [Release a version](../use/release-a-version.md).

A save never runs the tests.
Every push runs them in CI instead.

## Why

A tree of scripts without one test is the first thing a contributor
looks for.
It is also the first thing a change breaks.

The fixture is synthetic because real content does not belong in the
public engine.
It lies in the engine's tree because `projects/` is gitignored.
A fixture there would reach neither a contributor nor CI.
A test works on a copy in a temporary directory because the git tests
change what they run on, wherever the fixture lies.

CI on Linux and Windows makes the portability rule a run instead of a
writing rule.
The rule itself is described on
[Persistence in git](persistence-in-git.md).
A test reads nothing of the machine because a test that depends on
the machine it runs on tests the machine.

A script takes a project by its path because a copy in a temporary
directory is reached by a path and by nothing else.
A path is an argument like any other, visible in the command.
Two other ways were weighed and dropped:

- An environment variable naming the projects' root, read by the
  scripts for the tests.
  It would be a setting hidden from the command, where a path is an
  argument everyone sees.
- A branch in the scripts for a test project lying in `tests/`.
  It would be production code with a path only the tests take.
  The copy the tests work on lies in a temporary directory, not in
  `tests/`, so the branch would be the environment variable in
  another form.

Pytest was chosen over unittest because it is the convention of the
language and the one install.

## A worked example

A test of the ledger script asks for a copy of the fixture.
The shared file copies `tests/fixture` into a fresh temporary
directory, and the fixture itself stays as it was.
The test runs the ledger script as the forge runs it, from the engine
root, and gives it the path of that temporary directory instead of a
slug.
Because the argument has a separator, the script takes it as the
project's directory.
The script builds the ledger from the copy's documents.
The test then reads the ledger and checks what it says about the
fixture's documents, such as the states it takes from the records and
the verdicts.
When the test ends, the fixture is unchanged, whatever the test did to
its copy.

## See also

- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md):
  how the result of a run is read after every push.
- [Run the tests](../use/run-the-tests.md): running `/test`.
- [Add a script](../extend/add-a-script.md): changing a script with its
  test.
- [Persistence in git](persistence-in-git.md): the portability rule the
  tests make a run.
- [Release a version](../use/release-a-version.md): the release that
  runs the tests first.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
