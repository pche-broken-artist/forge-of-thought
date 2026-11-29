---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 06f7aa2bf191728c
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

The tests are test code in `tests/` at the root of the engine (the
repository that holds the forge's scripts): they run the scripts on a
made-up project and show whether a change broke one of them. This
page says what the tests cover, what the fixture they run on is, and
why they are in proportion rather than complete. It is for a reader
who extends the engine and for one who evaluates it. The terms of the
forge are in the [Glossary](../reference/glossary.md).

## What it is

The engine's scripts have tests, kept beside the scripts they test.
They are run by pytest, a test runner for Python, from the engine
root. `/test` is the one door to them, and `python -m pytest` is the
command it runs ([Run the tests](../use/run-the-tests.md)).

Pytest is the one thing a contributor installs beyond `python`. A
user of the engine never runs the tests and installs nothing for
them.

The tests are in proportion. There are enough of them to catch what a
change of a script breaks. They are never a suite for its own sake,
and no coverage figure is a target.

The tests have one place: no script carries tests of its own. A
script is changed with its test, and a pull request on a script
carries the test ([Add a script](../extend/add-a-script.md)).

## How it works

### What is tested

The tests were built in this order:

1. The deterministic cores, which read or judge without git:
   - the front-matter (the fields at the head of a document);
   - the records of a history (the log of a document's changes);
   - the reader of the documentation map (the plan the pages are
     made from);
   - the judgement of the git hook over a command (the hook decides
     which commands of git Claude may run);
   - the ledger (the state of a project) made from the documents;
   - the light check (the mechanical check of the documents), run as
     a program.
2. The git scripts, on the fixture described below:
   - status, save, branch and pull;
   - the step of a conflict, standing and finished;
   - a standing rebase, which is refused;
   - a derived file at a merge: taken as ours where the merge driver
     is registered, in conflict where it is not;
   - a merge made by hand, pushed as it stands;
   - what the word `forge` names in the commands of git, before the
     forge's own project was made a repository of its own and after
     it, with the engine and that project beside it, tested on a
     throwaway engine.
3. The conversions that call pandoc, markitdown (the converters of
   documents) or the model. They are tested for their failure without
   the tool alone: the failure must name the tool.

Not tested:

- what pandoc, markitdown and the model return;
- the skills;
- the agents;
- the text of the core (`CLAUDE.md`);
- the run of the screenplay script `md2video`;
- the migration of a project. The fixture has the current shape, so
  it gives the migration nothing to migrate.

### The fixture

The fixture, `tests/fixture`, is a synthetic thought project of the
current shape with a made-up subject. It is marked by `fixture: true`
in its project file, and its README says that it is a test fixture.
It is never a copy of a real project and never lies under `projects/`.

It holds one of each kind of document the scripts read:

- a project file, with the attributes and the ignore file;
- a brief and an intent with their histories, the intent of two
  versions;
- a thread (a matter set aside) open and one closed;
- a file of decisions with one verdict;
- a critique and a challenge;
- a source with its index, and an empty index of research;
- a recipe with its history, and its render, the README.

It holds no ledger: a test makes it.

A test works on a copy of the fixture in a temporary directory. Where
the test needs git, the copy is made a repository with a bare origin
beside it (a repository without working files, which stands in for
the remote). The fixture itself is never changed by a test, and no
test runs on a live repository.

The fixture conforms to the light check, and a test says so. A
template the fixture no longer follows therefore turns that test red.
This is the signal wanted. Its cost is that the fixture is kept by
hand in step with the templates.

### What the tests share

The tests are in one file per concern. What they share is in one file
beside them, `tests/conftest.py`:

- a script loaded as a module, without its main being run;
- a script run as the forge runs it, as a command from the engine
  root;
- the copy of the fixture;
- git with an empty global configuration;
- the copy as a repository with a bare origin, and a second clone as
  another person's;
- a throwaway engine as a repository with a bare origin.

### How a script reaches the copy

A script takes a project by its slug or by the path of its directory.
A bare word is a slug and means `projects/<slug>`. Anything with a
separator, or an absolute path, is the directory itself. The word
`forge` stays the engine's own project by name. A copy in a temporary
directory is thus reached by a path, which is visible in the command.

### Where and when the tests run

CI (the runs GitHub starts on its own) runs the same suite at every
push and at every pull request of the engine:

| System | Python 3.8 | The newest Python |
|---|---|---|
| Linux | yes | yes |
| Windows | yes | yes |

macOS is not among them until someone asks for it. How a run ended is
read after the push
([What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md)).

The git tests run with an empty global configuration and no system
one. The identity is set in the throwaway repository alone. The
guard, the stanzas and the registration of the merge driver on a
user's machine therefore change nothing, and CI without them sees the
same. The registration itself is tested by its presence and by its
absence.

A release of the engine runs the tests before any check or agent, and
a red test stops it
([Release a version](../use/release-a-version.md)). Where pytest is
not installed, the release says that the tests did not run. It then
goes on only on the word of the principal (the person whose thinking
is forged). A release of a project runs no tests, because the tests
belong to the engine. A save never runs them: every push runs them in
CI.

## Why

- **Why tests at all.** A tree of scripts without one test is the
  first thing a contributor looks for and the first thing a change
  breaks.
- **Why in proportion.** A test is there to catch what a change of a
  script breaks. A coverage figure would measure a count, where the
  forge asks for the kind.
- **Why before the checks of a release.** A script that broke stops
  the release before it costs anything.
- **Why pytest.** It is the convention of the language, and it is the
  one install.
- **Why a script is run as a command.** What is tested is then the
  command as the forge calls it.
- **Why a synthetic fixture.** Real content does not belong in the
  public engine.
- **Why not under `projects/`.** That directory is ignored by git. A
  fixture there would reach neither a contributor nor CI.
- **Why a copy in a temporary directory.** The git tests change what
  they run on, so a copy is needed wherever the fixture lies. A copy
  for each test makes a full run slower. The time is the price of
  correctness.
- **Why a path.** A path is an argument everyone sees. An environment
  variable naming the projects' root would be a setting hidden from
  the command. A branch in the scripts for a test project would be
  production code with a path only the tests take. The copy does not
  even lie in `tests/`, so the branch would be that variable in
  another form.
- **Why CI on several systems.** The portability rule (the scripts
  run unchanged beyond Windows) becomes a run instead of a writing
  rule ([Persistence in git](persistence-in-git.md)).
- **Why nothing of the machine is read.** A test that depends on the
  machine it runs on tests the machine.

## A worked example

Take a test that a script which reads a project still says the right
thing after a change:

1. The test asks for the copy of the fixture and gets a fresh one in
   a temporary directory.
2. It changes one thing in the copy, such as a line of a document
   that is then missing.
3. It runs the script as the forge runs it, with the path of the copy
   as the project.
4. It compares what the script said with what it must say: the
   missing line is reported.
5. It ends. The next test gets a copy of its own, and the fixture in
   `tests/fixture` is as it was.

Had the change of the script broken the reading of that line, step 4
would fail and the test would be red. Nothing in the steps depends on
the machine, so the result is the same for a contributor and in CI.

## See also

- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md):
  how the result of a run is read after every push.
- [Run the tests](../use/run-the-tests.md): running `/test`.
- [Add a script](../extend/add-a-script.md): changing a script with
  its test.
- [Persistence in git](persistence-in-git.md): the portability rule
  the tests make a run.
- [Release a version](../use/release-a-version.md): the release that
  runs the tests first.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
