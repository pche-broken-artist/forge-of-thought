---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 5a9ee17652dbf4a0
inputs:
  - CLAUDE.md#The system's own project
  - CLAUDE.md#Versioning & status
  - .claude/reference/development.md#The system's own project
  - projects/README.md
  - projects/forge/10-intent.md#POS.0720
  - projects/forge/10-intent.md#POS.0900
  - projects/forge/10-intent.md#POS.1440
  - projects/forge/10-intent.md#POS.1780
  - projects/forge/10-intent.md#POS.1930
  - projects/forge/10-intent.md#POS.1980
  - .claude/agents/check-engine.md
  - .claude/agents/check-single-source-of-truth.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/test/SKILL.md
  - .claude/skills/import-project/SKILL.md
  - projects/forge/recipes/contributing.md#Instructions
  - projects/forge/40-solution-design.md#SOL.0450
  - projects/forge/40-solution-design.md#SOL.0930
  - .claude/skills/render/SKILL.md
---

# Make a change to the forge

A change to the forge is a change to its engine (the commands, skills,
agents, templates and scripts that make it run) or to the thinking
behind the engine. This page is for the extender: whoever changes how
the forge behaves, in a clone of their own or as a pull request to
the public engine. It says how such a change is made, proved,
recorded and released, and what a pull request carries. Every term of
the forge used here has its line in the [Glossary](../reference/glossary.md).

## When to use it

Use this page whenever you want the forge to behave differently: a
command, a rule, a convention, or what a reviewer looks for.

The line between the two kinds of change is drawn by what the change
does, never by its size.

- **A change of how the forge behaves** goes through the chain before
  it is built.
- **A change that alters no behaviour** (a wording, a broken path, a
  slip) is made directly. As a pull request it is sent as it is, with
  one sentence saying what it fixes, and nothing else is needed.

Some files are never changed by hand at all:

- `README.md`, `RELEASE-NOTES.md` and `CONTRIBUTING.md` are renders
  (files generated from a recipe). A change goes into their recipe in
  `projects/forge/recipes/` or into what the recipe reads.
- The pages of `docs/` are generated the same way, by `/document`. A
  fix of a page goes into the file the page mirrors, as
  [Change a documentation page](change-a-documentation-page.md) says.

If you only want to say something, report a defect or bring an idea,
`CONTRIBUTING.md` at the root of the engine names the channel for each
kind:

- Discussions, for feedback and ideas;
- Issues, for a defect;
- a private way, for what is not public.

A security problem never goes into an issue. It takes the way
`SECURITY.md` says (see
[The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md)).

## What you do

A change of behaviour starts with a position in the forge's own
intent:

```
/forge intent forge
```

Here `forge` is the slug of the forge's own project. The intent is the
document that says what is wanted and why, item by item. The principal
is the person whose thinking is forged and who decides what it says.
In your own clone that is you.

## What happens

### 1. Bring the forge's own project beside the engine

The intent and the solution design of the forge live in its own
project, `projects/forge`. That project is a git repository of its
own, beside the engine. A user of the engine never needs it. Whoever
develops the engine clones it into `projects/forge`:

```
/import-project <git-url>
```

The address to give is in the engine's `projects/README.md`.
`scripts/forge-clone.py` does the clone and reports the commit
identity git resolves for it. How a project is brought in is said in
[Bring in an existing project](../use/bring-in-an-existing-project.md).
Why the project stands apart from the engine is said in
[Projects and the engine](../about/projects-and-the-engine.md).

You should now see the directory `projects/forge` and the commit
identity the script reports.

### 2. Read the development file

Before a script, a test, a skill, an agent or a template of the
engine is changed, read `.claude/reference/development.md`. Read it
also whenever the forge's own project is worked. It holds what applies
only while the forge itself is developed.

You should now know the rules that hold for the engine's own files
beyond those of `CLAUDE.md`.

### 3. For a larger change, make a branch

For a change of more than a few lines, make a branch first:

```
python scripts/forge-branch.py forge <name>
```

Work and save on it. How a branch is used is said in
[Work on a branch](../use/work-on-a-branch.md).

You should now be on the branch `<name>`.

### 4. Change the intent first, then the design

A change of substance goes into the intent first and propagates down
the chain from there. This holds whichever layer showed the need.

1. The position: `/forge intent forge` writes what is wanted and why
   into `projects/forge/10-intent.md`. How an intent is iterated is
   said in [Forge the intent](../use/forge-the-intent.md).
2. The item of the solution design (the document that says how a
   position is solved): `/forge solution-design forge` writes it into
   `projects/forge/40-solution-design.md`, where the change solves
   something.
3. Then the operating layer: the files of the engine (`CLAUDE.md`, the
   skills, the agents, the templates, the scripts) are changed to
   match.

A change of the operating layer that needs a test runs in another
order:

1. The brief first, in the principal's words.
2. Then the build and its test.
3. Then the rounds of the intent and the design, right after the
   build.

These rounds are never left across a release.

You should now see a new version of the intent, and of the design
where it changed, each with a record in its history.

### 5. Record every change in the same step

Every versioned document keeps its history in an append-only companion
`<file>.history.md` beside it. The body is the current state. The
companion is the record. A record is written in the same step as the
change, through `scripts/forge-record.py`, never by an edit. The
author of a record is whoever decided the change. The forge's own
commands write these records for you. What a history companion holds
is said in [Versioning and history](../about/versioning-and-history.md).

You should now see one new record in the companion beside each
document you changed.

### 6. Change a script with its test

A script in `scripts/` is changed together with its test in `tests/`.
Run the tests:

```
/test
```

`/test` runs `python -m pytest -q` from the engine root. You may also
run `python -m pytest` yourself. What is given after `/test` is passed
to pytest as it stands. The tests run on copies of a synthetic fixture
and change nothing of the engine or of a project. How the tests are
run is said in [Run the tests](../use/run-the-tests.md).

You should now see the sum pytest prints, with no failed test.

### 7. Prove the engine against itself

```
/check engine
```

The `engine` check reads `CLAUDE.md`, `.claude/reference/`, the
templates, skills, agents and scripts against each other and against
the forge's intent. It reports, among others:

- a position the engine does not honour;
- something withdrawn or rejected that is still advertised;
- a script missing from the index of the scripts, or listed there and
  missing on disk.

Before a major version, or after a round on the operating layer, also
run:

```
/check single-source-of-truth
```

This check reads the whole operating layer. It finds a rule, a
procedure or a file shape written in more than one place. It also
finds a direct operation where a script, command or agent exists for
it. It is expensive by design. A check is advisory: the principal
settles its findings. How the checks are run and settled is said in
[Check conformance](../use/check-conformance.md).

You should now see each check's report, clean or with its findings.

### 8. Release

Where you release the forge yourself (the author, or you in your own
clone), the release is:

```
/release forge
```

In `/release`, `forge` names the whole: the engine and the forge's own
project beside it. The release does this, in order:

1. It runs the engine's tests first, before any check.
2. It runs the `engine` check on the engine, and the `light` and
   `project` checks on `projects/forge`.
3. It offers `/document` for the pages of `docs/`. It never runs it
   without the principal's word.
4. It regenerates the README and the release notes from their recipes,
   every time.
5. It saves the engine and the project as two commits, under one tag
   of the release, `v<intent version>`, in both repositories.
6. It posts the engine's release on GitHub once the run GitHub started
   on the pushed commit has passed.

`CONTRIBUTING.md` is not made by a release. It is made on
`/render contributing`, as [Render an output](../use/render-an-output.md)
says. The pages of `docs/` are made by `/document`, as
[Generate the documentation](../use/generate-the-documentation.md)
says. The whole release is said in
[Release a version](../use/release-a-version.md).

A process change is complete only once the intent is updated and the
README re-rendered.

You should now see the tag of the release in both repositories and
the two addresses the release on GitHub prints.

### 9. Or send it as a pull request

Where you want the change in the public engine, it goes as a pull
request instead of a release. In your own clone you decide
everything. What is merged into the public engine its author decides.

A pull request carries one matter and whatever that matter needs,
never several unrelated changes. A second matter goes in a second
pull request.

For a change of behaviour the pull request carries:

- **the position** in `projects/forge/10-intent.md`, saying what is
  wanted and why, with its record in the history beside it;
- **the item** in `projects/forge/40-solution-design.md`, where the
  change solves something;
- **the change itself**;
- **a description** in plain words of what it changes and why, item by
  item, and of what you ran.

A pull request without that description is sent back to be described.
It carries no release and no regenerated README, release notes or
documentation. The author makes those at the next release. A brief may
come first and need not.

Where the change touches both repositories, it is two pull requests:

- one on the engine, with the change itself;
- one on the forge's own project, with the position and the design
  item.

Each names the other. The two are merged both or neither, in one
sitting, the project first and the engine second. No release stands
between them. If one is declined, both are closed with the reason.

Everything that enters the forge's own project is written in English,
a brief included. Try your change yourself before you send it. A
change written with an AI is welcome on the same rule, and the pull
request says what was run. If you are unsure, open a discussion first.

You should now see one pull request on each repository the change
touches, each naming the other.

## What you have afterwards

- A position in the forge's intent and, where the change solves
  something, an item in its solution design, each with its record.
- The change in the operating layer, and for a script its test.
- The reports of the checks you ran.
- Either a release (two commits under one tag and a release on
  GitHub), or one pull request per repository the change touches.

## If something goes wrong

- **`projects/forge` already exists.** `/import-project` stops and
  reports it. It clones only into a directory that does not exist.
- **git resolves no identity after the clone.** git has no name and
  e-mail to sign commits on this machine. The login that cloned the
  repository is a different thing. Nothing is committed until git
  resolves one. The ways out are given by the identity step of
  `/setup`.
- **`No module named pytest`.** The tests did not run. Install the one
  thing a contributor needs beyond `python`:
  `python -m pip install pytest`.
- **A red test.** `/test` reports it word for word as pytest printed
  it and fixes nothing. The fix is a round of its own: the script
  changed with its test. At a release a red test stops the release.
- **The release refuses to start.** A release runs on `main` only. On
  another branch it reports the branch and how to get back, after
  saving: `python scripts/forge-branch.py <slug> main`. A repository
  behind or diverged from its origin is refused with the offer of
  `/pull`. A repository whose origin could not be reached is refused
  as well.
- **The run on GitHub failed.** A failing head stops the release, said
  as the script printed it. The release goes on only on the
  principal's word. The release on GitHub is made once the run is
  mended.
- **A check has findings.** The release settles them one by one with
  the principal. A finding may be parked, and the release goes on.

## A worked example

This change is invented. Suppose you want a script of the engine,
called here `scripts/forge-example.py`, to refuse an empty argument
instead of going on.

1. It changes behaviour, so it goes through the chain. It needs a
   test, so the brief comes first, in the principal's words.
2. You bring in the forge's own project with
   `/import-project <git-url>`, the address taken from
   `projects/README.md`. You read `.claude/reference/development.md`.
3. It is more than a few lines, so you make a branch:
   `python scripts/forge-branch.py forge refuse-empty`.
4. You change `scripts/forge-example.py` and add its test in `tests/`.
   `/test` prints its sum with no failed test.
5. Right after the build, `/forge intent forge` writes the position:
   the script refuses an empty argument, and why. Then
   `/forge solution-design forge` writes the item that says how. Each
   change gets its record in the history companion beside it.
6. `/check engine` reports the engine against the new position.
7. In your own clone you release with `/release forge`. To send the
   change to the public engine, you open two pull requests instead:
   - one on the project, with the position and the design item;
   - one on the engine, with the script and its test.

   Each names the other. Each says in plain words what it changes and
   why, and that `/test` and `/check engine` were run.

## See also

- [Forge the intent](../use/forge-the-intent.md): iterating an intent.
- [Bring in an existing project](../use/bring-in-an-existing-project.md):
  cloning the forge's own project beside the engine with
  `/import-project`.
- [Check conformance](../use/check-conformance.md): running the checks.
- [Run the tests](../use/run-the-tests.md): running the tests.
- [Release a version](../use/release-a-version.md): the release.
- [Work on a branch](../use/work-on-a-branch.md): the branch a larger
  change is made on.
- [Render an output](../use/render-an-output.md): regenerating a render
  such as CONTRIBUTING from its recipe.
- [Generate the documentation](../use/generate-the-documentation.md):
  regenerating the pages.
- [Change a documentation page](change-a-documentation-page.md): how a
  fix of a page is made through the file the page mirrors.
- [Versioning and history](../about/versioning-and-history.md): the
  history companion a change is recorded in, and why a record is
  appended by a script.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  the forge's own project is a repository of its own beside the engine.
- [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md):
  the two fixed files the contributing file points at.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
