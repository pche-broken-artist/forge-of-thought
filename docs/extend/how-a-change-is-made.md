---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 4341afec19207e32
inputs:
  - CLAUDE.md#The system's own project
  - CLAUDE.md#Versioning & status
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

A change to the forge is a change to how the engine behaves or to
one of its documents, made so that it can be proved, recorded and
released. This page is for the extender: whoever develops the
engine, as its author on any machine or as a contributor who sends
a change from a clone of his own. It walks you through where a
change goes first, what proves it, where it is recorded, how it is
released and what a pull request for it carries.

## When to use it

Use this page whenever you want the forge to do something
differently. The forge tells two kinds of change apart by what the
change does, never by its size:

- A change of how the forge behaves: a command, a rule, a
  convention, what a reviewer looks for. It goes through the chain
  before it is built.
- A change that alters no behaviour: a wording, a broken path, a
  slip. It is made directly, with one sentence saying what it
  fixes, and nothing else is needed.

A document that is a render is never edited by hand, whichever kind
the change is. A render is an output generated from a recipe (the
file that says how the output is made). `README.md`,
`RELEASE-NOTES.md` and `CONTRIBUTING.md` are renders: a change to
them goes into their recipe in `projects/forge/recipes/` or into
what the recipe reads. The pages of `docs/` are generated the same
way, and a fix of a page goes into the file the page mirrors, as
[Change a documentation page](change-a-documentation-page.md) shows.

## What you do

A change of behaviour lives in two places. The intent (the
principal's statement of what is wanted and why, where the
principal is the person whose thinking is forged and who decides)
and the solution design (how each wanted thing is solved) live in
the forge's own project, `projects/forge`. The engine's files live
in the engine. The forge's own project is a git repository of its
own, beside the engine; [Projects and the engine](../about/projects-and-the-engine.md)
explains why. A user of the engine never needs it. Whoever develops
the engine clones it beside the engine, because the commands of the
author read it: `/check engine`, `/document`, `/release forge` and
the renders of the README, the release notes and CONTRIBUTING among
them. Its address stands in the engine's `projects/README.md`.

The first command, typed once on a machine where you develop the
engine, brings the project in:

```
/import-project <the address of the forge's own project, or of your fork of it>
```

How a project is cloned beside the engine is on
[Bring in an existing project](../use/bring-in-an-existing-project.md).
Terms you meet below are each said in one line in the
[Glossary](../reference/glossary.md).

## What happens

1. **Bring in the forge's own project.** Run `/import-project` with
   the address above. The project lands in `projects/forge`. If the
   directory already exists, the command stops and reports it.
   You should now see `projects/forge` beside the engine's other
   directories, with its intent `projects/forge/10-intent.md`.

2. **For a larger change, make a branch.** A change of more than a
   few lines is made on a branch, so that your `main` stays clean
   for the upgrades:

   ```
   python scripts/forge-branch.py forge <name>
   ```

   In the commands of git, `forge` names the whole: the engine and
   the project beside it. How a branch is worked is on
   [Work on a branch](../use/work-on-a-branch.md).
   You should now see both repositories on the branch `<name>`.

3. **Put the change through the chain.** A change of substance goes
   into the intent first and travels down the chain from there.
   Write the position (one item of the intent saying what is wanted
   and why) through `/forge intent forge`; how an intent is iterated
   is on [Forge the intent](../use/forge-the-intent.md). Then write
   the item of the solution design through
   `/forge solution-design forge`, where the change solves
   something. Then change the operating layer of the engine:
   `CLAUDE.md`, the skills, the agents, the templates, the scripts.
   You should now see the new position in
   `projects/forge/10-intent.md` and, where it applies, the new item
   in `projects/forge/40-solution-design.md`.

   Where a change of the operating layer needs a test, the order is
   a different one:

   - the brief first, in the principal's words;
   - then the build and its test;
   - then the rounds of the intent and the design, right after the
     build and never across a release.

   The reason given is that a test can change the design, so a
   position written before the test would be rewritten after it.
   Until the intent is brought to the built state, the brief is the
   authority.

4. **Change a script together with its test.** A script in
   `scripts/` is changed with its test in `tests/`. Run the tests:

   ```
   /test
   ```

   `python -m pytest` from the engine root runs the same suite.
   Running them is on [Run the tests](../use/run-the-tests.md).
   You should now see the sum of the tests as pytest prints it, with
   no red test.

5. **Record the change.** Every versioned document keeps its
   history in an append-only companion, `<file>.history.md`, beside
   it. Each record is written in the same step as the change,
   through the record script `scripts/forge-record.py`, never by an
   edit. Why a record is appended by a script is on
   [Versioning and history](../about/versioning-and-history.md).
   You should now see a new record at the end of the history
   companion of each document you changed.

6. **Prove the change.** Run the checks that fit it; how a check is
   run is on [Check conformance](../use/check-conformance.md).

   - `/test`: for a change of a script.
   - `/check engine`: reads the core of the engine (`CLAUDE.md`, the
     templates, the skills, the agents, the scripts) against itself
     and against the forge intent, so that every position is honoured
     and nothing withdrawn is still advertised.
   - `/check single-source-of-truth`: verifies that every rule,
     procedure and file shape is written in one place and cited
     everywhere else. It reads the whole operating layer and is
     expensive by design, so it fits before a major version or after
     a round on the operating layer, not at every release.

   You should now see each check's report, clean or with findings
   (a finding is one result of a reviewer).

7. **Release the change.** The author releases the engine:

   ```
   /release forge
   ```

   The release runs on `main` only. It runs the tests first, then
   the checks, whose findings are settled by walkthrough (one item
   at a time, each answered with a verdict). It offers `/document`
   and runs it only on the principal's word; a release by hand never
   regenerates the documentation on its own. It then regenerates the
   README and the release notes from their recipes and saves the
   engine and the project as two commits. The release is on
   [Release a version](../use/release-a-version.md), and regenerating
   the pages on
   [Generate the documentation](../use/generate-the-documentation.md).
   You should now see one commit in the engine and one in
   `projects/forge`, each with the release message.

A process change is complete only once the intent is updated and the
README re-rendered.

## Sending a change as a contributor

`CONTRIBUTING.md` is a visitor's way to send feedback, an idea or a
change, with the channels for each kind named there. It also points
at the two fixed files of the root, the security policy and the code
of conduct, which
[The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md)
describes. `CONTRIBUTING.md` is regenerated on `/render contributing`
and not by a release; regenerating a render from its recipe is on
[Render an output](../use/render-an-output.md).

A pull request carries one matter and whatever that matter needs. A
second matter goes in a second pull request, so that each can be
judged, merged or declined on its own.

For a change of behaviour the pull request carries:

- the position in `projects/forge/10-intent.md`, with its record in
  the history beside it;
- the item in `projects/forge/40-solution-design.md`, where the
  change solves something;
- the change itself;
- a description in plain words of what it changes and why, item by
  item, and of what you ran, a script's test among it.

A pull request without that description is sent back to be
described.

Where the change touches both repositories, it is two pull
requests:

- one on the engine, with the change itself;
- one on the forge's own project, with the position and the design
  item.

Each names the other. They are merged both or neither, in one
sitting: the project first, the engine second, and no release
between them. This is so because git merges no two repositories as
one.

For a change of more than a few lines, make the branch of step 2
first, save there and send the pull request from the branch. Your
fork's `main` then stays clean for the upgrades.

Everything that enters the forge's own project is written in
English, a brief included.

In your own clone you decide everything. What is merged into the
public engine its author decides.

## What you have afterwards

- A position in the forge intent and, where the change solves
  something, an item of the solution design, each with its record in
  its history companion.
- The changed files of the engine, a changed script with its changed
  test beside it.
- After the release: a regenerated README and release notes, and one
  commit in each of the two repositories.

## If something goes wrong

- **`/import-project` stops because the directory exists.** The
  project is already in `projects/forge`; nothing is cloned over it.
- **pytest is not installed.** `/test` says the tests did not run.
  Install the one thing a contributor needs beyond `python`:
  `python -m pip install pytest`.
- **A test is red.** `/test` reports it word for word as pytest
  printed it and fixes nothing. The fix is a round of its own: the
  script changed with its test. At a release a red test stops the
  release.
- **The release refuses to run.** A release runs on `main` only. On
  another branch it stops and names the way back,
  `python scripts/forge-branch.py <slug> main`, after saving. A
  repository behind or diverged from its origin is refused with the
  offer of `/pull`.
- **The pull request is sent back.** It lacked the description of
  what it changes and why, item by item, and of what was run.
- **One of two pull requests is declined.** Both are closed, with
  the reason.

## A worked example

This change is invented. Suppose you want a script of the engine,
`scripts/<script>.py`, to print a warning it does not print today.
That is a change of behaviour, it needs a test, and it touches both
repositories.

1. In your clone of the engine, you run
   `/import-project <the address of your fork of the forge's own project>`.
2. The change is more than a few lines, so you make a branch:
   `python scripts/forge-branch.py forge <name>`.
3. You write the brief first, in English, in the words of what you
   want.
4. You change `scripts/<script>.py` and its test in `tests/`, and run
   `/test` until no test is red.
5. Right after, you run `/forge intent forge` for the position and
   `/forge solution-design forge` for the design item. Each record is
   written through `scripts/forge-record.py` in the same step as its
   change.
6. You run `/check engine` and settle what it finds.
7. You save on the branch and open two pull requests from it: one on
   the engine with the script and its test, one on the forge's own
   project with the brief, the position and the design item. Each
   names the other, and each describes item by item what changes,
   why, and that `/test` ran.
8. The author merges the project first and the engine second, in one
   sitting, and releases later with `/release forge`.

## See also

- [Forge the intent](../use/forge-the-intent.md): iterating an
  intent.
- [Bring in an existing project](../use/bring-in-an-existing-project.md):
  cloning the forge's own project beside the engine with
  `/import-project`.
- [Check conformance](../use/check-conformance.md): running the
  checks.
- [Run the tests](../use/run-the-tests.md): running the tests.
- [Release a version](../use/release-a-version.md): the release.
- [Work on a branch](../use/work-on-a-branch.md): the branch a larger
  change is made on.
- [Render an output](../use/render-an-output.md): regenerating a
  render such as CONTRIBUTING from its recipe.
- [Generate the documentation](../use/generate-the-documentation.md):
  regenerating the pages.
- [Change a documentation page](change-a-documentation-page.md): how
  a fix of a page is made through the file the page mirrors.
- [Versioning and history](../about/versioning-and-history.md): the
  history companion a change is recorded in, and why a record is
  appended by a script.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  the forge's own project is a repository of its own beside the
  engine.
- [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md):
  the two fixed files the contributing file points at.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
