---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 90bc1990c93aa0b4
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

The tests are the checks in code that the engine's scripts are held
to. The engine is the forge's own repository: its scripts, skills,
agents and templates. This page explains what the tests cover, the
synthetic project they run on and why they are kept in proportion
rather than complete. It is for the extender who changes a script and
for the evaluator who wants to know how far the scripts can be
trusted. Terms of the forge are explained in one line each in the
[Glossary](../reference/glossary.md).

## What it is

The engine's scripts have tests. They lie in `tests/` at the engine
root, beside the scripts they test. No script carries tests of its
own: `tests/` is the one place for them.

They are run by pytest from the engine root. `pytest.ini` names
`tests` as the place of the tests and puts `scripts` on the import
path, so that the shared modules of the scripts import by their name.

`/test` is the one door to the tests. The command it runs is
`python -m pytest`, with any arguments passed through. How you run it
is the subject of [Run the tests](../use/run-the-tests.md).

pytest is the one thing a contributor installs beyond `python`. A
user of the engine never runs the tests and installs nothing for
them.

The tests are kept in proportion. They are enough to catch what a
change of a script breaks. They are never a suite for its own sake,
and a coverage figure is never their target. A script is changed
together with its test, and a pull request on a script carries the
test with it. How that is done is the subject of
[Add a script](../extend/add-a-script.md).

## How it works

### What is tested

What is tested comes in this order:

1. The deterministic cores, the parts of the scripts that give the
   same result from the same input:
   - the front-matter of a document;
   - the records of a history;
   - the reader of the documentation map;
   - the git hook's judgement over a command;
   - the ledger made from the documents (the ledger is the one
     overview of a project's state, built at read time);
   - the light check, run as a program.
2. The git scripts, run on the fixture described below:
   - status;
   - save;
   - branch;
   - pull;
   - the step of a conflict;
   - the ways of merging.
3. What calls pandoc, markitdown or the model. These are tested only
   for their failure without the tool. Such a test checks that the
   script fails and names the tool it lacks, and how that tool is
   installed.

What pandoc, markitdown and the model return is not tested. The
skills, the agents, the text of `CLAUDE.md` and the run of the
screenplay script (`md2video`) are not tested either. The reason
these are left out is not recorded. One test does hold the folder
`.claude/` to text and settings alone. It is a tripwire, not a test
of what the skills and agents say; it is explained in
[How the rules are held](how-the-rules-are-held.md).

A test never runs on a live repository.

### What the tests share

What the tests share lives in one file beside them,
`tests/conftest.py`. It holds, among other things:

- a way to load a script with a hyphen in its name as a module,
  without running its main part;
- a way to run a script as the forge runs it, `python
  scripts/<name>.py` from the engine root;
- a copy of the fixture;
- a git environment with an empty global configuration and no system
  one;
- the copy of the fixture made a repository with a bare origin beside
  it, and a second clone of it as another person's.

The scripts are run as separate processes rather than imported. That
way what is tested is the command as the forge calls it.

### The fixture

The fixture is `tests/fixture`. It is a synthetic thought project: a
project of the current shape, with a made-up subject. It holds one of
each kind of document the scripts read:

- the project file, carrying `fixture: true`;
- a brief, and an intent of two versions, each with its history;
- a thread open and one closed;
- a decision;
- a critique and a challenge;
- a source with its index;
- a recipe and its render.

It has no ledger, because a test makes one. Its README says that it
is a test fixture and what it is for.

The flag `fixture: true` is a field of the project file. The project
file template names it as the mark of a fixture project.

The fixture is never a copy of a real project. It never lies under
`projects/`.

A test works on a copy of the fixture in a temporary directory. Where
the test needs git, the copy is made a repository on `main`, with one
commit and a bare origin beside it. The fixture itself is never
changed by a test.

The fixture conforms to the light check (the mechanical check of a
project's conventions). A test runs that check over the fixture. When
a template changes and the fixture no longer follows it, that test
turns red. That red test is the signal wanted, because the fixture is
kept to the templates by hand.

### A script takes a slug or a path

A script takes a project either by its slug or by the path of its
directory. A bare word is a slug and means `projects/<slug>`.
Anything with a separator, or an absolute path, is the directory
itself, taken as given. The project's name is then the `project`
field of its project file, or the directory's name where the field is
missing. Every script works this way. The commands of the forge still
call the scripts by slug.

A test reaches its copy of the fixture by that path. The path is
visible in the command the test runs.

### CI and the machine

CI (the service that runs the tests on its own machines) runs the
same suite at every push and every pull request of the engine. The
workflow is `.github/workflows/tests.yml`. It runs on:

- Linux with Python 3.8;
- Linux with the newest stable Python;
- Windows with Python 3.8;
- Windows with the newest stable Python.

Each run installs pytest and runs `python -m pytest`. macOS is left
out until someone asks for it. The reason it is left out is not
recorded.

A test reads nothing of the git configuration of the machine it runs
on. The git tests run with an empty global configuration and no
system one. So a user's guard, his stanzas and his registration of
the merge driver change nothing, and CI, which has none of them, sees
the same. The registration of the merge driver is itself tested
twice: once present and once absent.

How the result of a CI run is read after every push is described in
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md).

### The tests in a release and a save

A release of the engine runs the tests first, through `/test`, before
any check or agent. A red test stops the release. The failures are
reported, and the release does not run. Where pytest is not
installed, Claude says that the tests did not run. The release then
goes on only on the principal's word (the principal is the person
whose thinking is forged, and the final authority on it). A release
of a project runs no tests, because the tests are the engine's. The
release itself is the subject of
[Release a version](../use/release-a-version.md).

A save never runs the tests. Every push runs them in CI. The reason a
save leaves them out is not recorded.

## Why

A tree of scripts without one test is the first thing a contributor
looks for. It is also the first thing a change breaks.

The tests run before anything else in a release so that a script that
broke stops the release before it costs anything.

pytest was chosen over unittest. It is the convention of the language
and the one install.

The fixture is synthetic because real content does not belong in the
public engine. It lies in the engine's tree, not under `projects/`,
because `projects/` is gitignored. A fixture there would reach
neither a contributor nor CI.

A test works on a copy because the git tests change what they run on.
A copy in a temporary directory is needed wherever the fixture lies.
Each test gets a copy of its own rather than one shared repository.
That buys correctness with some time of a full run.

A script takes a path because a copy in a temporary directory is
reached by a path and by nothing else. A path is an argument like any
other, visible in the command. Two other ways were weighed and
dropped:

- an environment variable naming the projects' root, read by the
  scripts for the tests: a setting hidden from the command, where a
  path is an argument everyone sees;
- a branch in the scripts for a test project lying in `tests/`:
  production code with a path only the tests take. The copy the tests
  work on lies in a temporary directory anyway, so the branch would be
  the variable in another coat.

The tests run in CI on Linux and Windows because the portability rule
then becomes a run instead of a writing rule. That rule is explained
in [Persistence in git](persistence-in-git.md).

The tests read nothing of the machine because a test that depends on
the machine it runs on tests the machine.

## A worked example

Take a test of the ledger script. The test asks for a copy of the
fixture. The copy is made in pytest's temporary directory, so the
fixture in `tests/fixture` stays as it is. The test then runs the
ledger script as the forge would, from the engine root, and passes it
the path of the copy instead of a slug. The script reads the copy's
documents and writes its ledger. The test reads that ledger and
compares what it says (the state of the thread that is open, the one
that is closed, the findings of the critique) with what the fixture's
documents hold. When the test ends, the temporary directory goes with
it. A test of a git script takes the same copy one step further: it
makes it a repository with a bare origin beside it, runs the script
with the empty git configuration, and reads the result from the
repository and its origin.

## See also

- [Run the tests](../use/run-the-tests.md): running `/test`.
- [Add a script](../extend/add-a-script.md): changing a script with
  its test.
- [Persistence in git](persistence-in-git.md): the portability rule
  the tests make a run.
- [Release a version](../use/release-a-version.md): the release that
  runs the tests first.
- [How the rules are held](how-the-rules-are-held.md): what runs
  without asking, and the test that holds the folder of the skills
  and agents to text.
- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md):
  how the result of a run is read after every push.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
