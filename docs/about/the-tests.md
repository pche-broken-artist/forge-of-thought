---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 6c017e0763771c34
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
  - projects/forge/40-solution-design.md#SOL.1080
  - pytest.ini
  - .github/workflows/tests.yml
  - .claude/skills/release/SKILL.md
  - templates/project.md
---

# The tests

The tests are the checks that run the engine's scripts and say whether
a change of a script broke something. This page is for the extender
who changes a script and for the evaluator who wants to know how far
the engine is tested. It explains what the tests cover, the synthetic
project they run on, where they run and why they are kept in
proportion rather than complete.

## What it is

The engine's scripts have tests.
The tests lie in `tests/` at the engine root, beside the scripts they
test.
No script carries tests of its own: `tests/` is the one place.
They are run by pytest from the engine root.
`pytest.ini` names `tests` as the place to look and puts `scripts` on
the import path, so that the shared modules of the scripts import by
name.

`/test` is the one door to the tests.
It runs `python -m pytest`, with any arguments you give passed
through.
How to run it is on [Run the tests](../use/run-the-tests.md).

pytest is the one thing a contributor installs beyond `python`.
A user of the engine never runs the tests and installs nothing for
them.

The tests are in proportion.
They are enough to catch what a change of a script breaks.
They are never a suite for its own sake.
No coverage figure is a target: the rule says what kind of thing is
tested, never how much.

A script is changed together with its test, and a pull request on a
script carries the test with it.
How that is done is on [Add a script](../extend/add-a-script.md).

## How it works

### What is tested, and in what order

The deterministic cores come first.
These are the parts of the scripts whose answer depends only on what
they are given:

- the front-matter of a document
- the records of a history (the append-only companion file that keeps
  why each item of a document changed)
- the reader of the documentation map
- the git hook's judgement over a command
- the ledger made from the documents (the ledger is the table of
  state, built from the documents at the moment it is read)
- the light check as a program (the mechanical check of a project's
  documents against the templates and conventions; the term is in the
  [Glossary](../reference/glossary.md))

Then come the git scripts, run on the fixture:

- status
- save
- branch
- pull
- the step of a conflict
- the ways of merging

What calls pandoc, markitdown or the model is tested for its failure
alone.
Such a test runs the script without the tool and checks that the
script fails naming the tool and how it is installed.
What the tool itself returns is not tested.

### What is not tested

These are not tested:

- the skills
- the agents
- the text of `CLAUDE.md`, the core of the forge
- the run of the screenplay script

One test does hold the folder of the skills, the agents and the
settings to text and settings alone.
It is a tripwire, not a test of what they say; it is described on
[How the rules are held](how-the-rules-are-held.md).

### The fixture

The fixture is `tests/fixture`.
It is a synthetic thought project of the current shape, with a
made-up subject.
It holds one of each kind of document the scripts read:

- a brief
- an intent of two versions
- a thread open and one closed
- a decision
- a critique and a challenge
- a source with its index
- a recipe and its render

Its project file carries `fixture: true`, which marks it as a
fixture.
Its README says that it is a test fixture and what it is for.
It is never a copy of a real project.
It never lies under `projects/`.

A test never changes the fixture.
Each test works on a copy of it in a temporary directory.
Where the test needs git, the copy is made a repository, with a bare
origin beside it (a repository with no working files that stands in
for the remote).

The fixture conforms to the light check.
So a template the fixture no longer follows turns a test red.
That red test is the signal wanted: the fixture is kept by hand, and
the test says when it must be brought to the template.

What the tests share (the copy of the fixture, the repository and its
origin, the way a script is loaded or run) lives in one file beside
them, `tests/conftest.py`.

### A project by its slug or by its path

A script takes a project by its slug or by the path of its directory.
A bare word is a slug and means `projects/<slug>`.
Anything with a path separator, or an absolute path, is the directory
itself, taken as given.
The commands of the forge still call a project by its slug.
A test reaches its copy of the fixture by the path of the temporary
directory, visible in the command.

### In CI and on any machine

CI (the service that runs the suite on every change pushed to the
public repository) runs the same suite at every push and every pull
request.
It runs on Linux and on Windows.
It runs on Python 3.8 and on the newest Python.
macOS is not in it until someone asks for it.
The workflow is `.github/workflows/tests.yml`.
How the result of such a run is read after every push is on
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md).

A test reads nothing of the git configuration of the machine it runs
on.
The git tests run with an empty global configuration and no system
one.
So the user's own guard, his stanzas and his registration of the merge
driver change nothing.
CI, which has none of them, sees the same as a contributor's machine.

### When the tests run

A release of the engine runs the tests before any check or agent.
A red test stops the release: the failures are reported, and the
release does not run.
Where pytest is not installed, the release says the tests did not run
and goes on only on the principal's word (the principal is the person
whose thinking is forged and who decides).
A release of a project runs no tests, because the tests are the
engine's.
The release is described on [Release a version](../use/release-a-version.md).

A save never runs the tests.
Every push runs them in CI.

## Why

The tests exist because a tree of scripts without one test is the
first thing a contributor looks for.
It is also the first thing a change breaks.

A release runs them first so that a script that broke stops the
release before the release costs anything.

The fixture is synthetic because real content does not belong in the
public engine.
It does not lie under `projects/` because that directory is
gitignored.
A fixture there would reach neither a contributor nor CI.
A copy of the fixture is used in a temporary directory because the git
tests change what they run on.

The tests run in CI on two systems and two versions of Python because
that turns the portability rule into a run instead of a writing rule.
The portability rule is on [Persistence in git](persistence-in-git.md).
A test reads nothing of the machine's git configuration because a test
that depends on the machine it runs on tests the machine.

A script takes a path because a path is an argument everyone sees in
the command.
Two other ways were weighed and dropped:

- An environment variable naming the projects' root: a setting hidden
  from the command.
- A branch in the scripts for a test project: production code with a
  path only the tests take, and the variable in another coat, since
  the copy the tests work on lies in a temporary directory anyway.

pytest was chosen over unittest because it is the convention of the
language and one install.
The scripts are run as the forge runs them, as separate processes, so
that what is tested is the command as the forge calls it.
Each test takes its own copy of the fixture rather than sharing one
repository: correctness is bought with a slower full run.

Why the skills, the agents and the core are not tested: the reason is
not recorded.
Why a save runs no tests: the reason is not recorded.
Why macOS is left out: the reason is not recorded.

## A worked example

A test of the save script, told in words.

1. The test asks for a copy of the fixture.
   The copy is made in pytest's temporary directory; the fixture in
   `tests/fixture` stays as it is.
2. The test makes the copy a repository on `main`, with one commit and
   a bare origin beside it.
   Git runs with an empty global configuration and no system one, so
   nothing of the machine's own settings takes part.
3. The test changes a document in the copy.
4. The test runs the save script as the forge runs it, from the engine
   root, giving the project as the path of the copy rather than a
   slug (in the shape `python scripts/<script>.py <path-of-the-copy>`).
5. The test reads the copy and its origin and checks that the script
   did what a save is meant to do.

The next test starts from a fresh copy of its own.
The same test runs on Linux and Windows, on Python 3.8 and the newest,
at every push.

## See also

- [Run the tests](../use/run-the-tests.md): running `/test`.
- [Add a script](../extend/add-a-script.md): changing a script with
  its test.
- [Persistence in git](persistence-in-git.md): the portability rule
  the tests make a run.
- [Release a version](../use/release-a-version.md): the release that
  runs the tests first.
- [How the rules are held](how-the-rules-are-held.md): what runs
  without asking, and the test that holds the folder of the skills and
  agents to text.
- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md):
  how the result of a run is read after every push.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
