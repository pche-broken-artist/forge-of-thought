---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: f501c9eb86dd8492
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

A change to the forge is a change to how the engine behaves (a
command, a rule, a convention, what a reviewer looks for), or a fix
that alters no behaviour. This page is for the extender: whoever
changes the engine, as its principal (the person whose thinking the
forge serves and who decides what enters it) or as a visitor sending
a pull request. It says how such a change is made, proved, recorded
and released, and what a pull request carries.

## When to use it

Use it when you want the forge to behave differently. The line
between the two kinds of change is drawn by what the change does,
never by its size.

- **A change of behaviour** goes through the chain of documents
  before it is built. A new or changed command, rule or convention
  is such a change.
- **A change that alters no behaviour** is made directly. A wording,
  a broken path or a slip is such a change, and it is sent with one
  sentence saying what it fixes. The reason it needs nothing more is
  not recorded.

Some files are not edited at all, because they are generated.

- `README.md` and `RELEASE-NOTES.md` are renders (outputs generated
  from a recipe, never edited by hand). A change goes into their
  recipe in `projects/forge/recipes/` or into what the recipe reads.
  Every release regenerates both.
- `CONTRIBUTING.md` is a render too. It is made on `/render
  contributing` and not by a release. The reason it is left out of
  the release is not recorded.
- The pages of `docs/` are generated the same way, so a fix of a page
  goes into the file the page mirrors, as [Change a documentation
  page](change-a-documentation-page.md) says.

A render is used instead of a file written by hand so that the rule
it tells cannot drift from the intent. The cost is that it is current
only after a render. A render is regenerated from its recipe as
[Render an output](../use/render-an-output.md) says, and the pages as
[Generate the documentation](../use/generate-the-documentation.md)
says.

## What you do

A change of behaviour starts as a position in the forge's own intent:

```
/forge intent forge
```

The intent is the document of positions that says what the forge
wants and why. How a round over it runs is [Forge the
intent](../use/forge-the-intent.md). Terms of the forge used below
are each one line in the [Glossary](../reference/glossary.md).

## What happens

1. **Have the forge's own project beside the engine.** The intent
   and the solution design live in the forge's own project,
   `projects/forge`. It is a git repository of its own, public, and
   needed by no user of the engine. Whoever develops the engine
   clones it beside the engine, because the commands of the author
   read it (`/check engine`, `/document`, `/release forge` and the
   renders of the README, the release notes and CONTRIBUTING). Its
   address stands in the engine's `projects/README.md`. You bring it
   in with `/import-project <git-url>`, as [Bring in an existing
   project](../use/bring-in-an-existing-project.md) says. Why the
   project is a repository of its own is [Projects and the
   engine](../about/projects-and-the-engine.md). The engine's own
   files (scripts, tests, skills, agents, templates) stay in the
   engine.
   You should now see the directory `projects/forge` and the commit
   identity the clone resolves, as the clone script reports it.

2. **Read the development file.** Before a script, a test, a skill,
   an agent or a template of the engine is changed, and whenever the
   forge's own project is worked, read
   `.claude/reference/development.md`. It holds what is true only
   while the forge itself is developed.
   You should now see its section on the forge's own project.

3. **Write the position.** Run `/forge intent forge`. A change of
   substance goes into the intent first and then propagates down the
   chain, whichever layer showed the need for it. The intent is the
   source of truth of what holds.
   You should now see the position in `projects/forge/10-intent.md`.

4. **Write the item of the solution design.** Where the change
   solves something, run `/forge solution-design forge`. The solution
   design is the document whose items say how the positions are
   solved.
   You should now see the item in
   `projects/forge/40-solution-design.md`.

5. **Change the operating layer.** The operating layer is
   `CLAUDE.md`, the skills under `.claude/skills/`, the agents under
   `.claude/agents/`, the templates under `templates/` and the
   scripts under `scripts/`. A script is changed with its test in
   `tests/`. Because a tree of scripts without a test is the first
   thing a change breaks, no script is changed without one.
   You should now see the changed files and, for a script, its
   changed or new test.

6. **Prove it.** Each kind of change has its proof.
   - For a script, run `/test` (or `python -m pytest`), as [Run the
     tests](../use/run-the-tests.md) says. The tests run on copies of
     a fixture in a temporary directory, never on a repository of the
     forge.
   - For the engine as a whole, run `/check engine`. It verifies the
     engine against itself and against the forge's intent: every
     position honoured, nothing withdrawn still advertised.
   - Before a major version, or after a round on the operating
     layer, run `/check single-source-of-truth`. It verifies that
     every rule is written in one place and cited everywhere else.
     It reads the whole operating layer and is expensive by design,
     so it is not run at every release.
   How the checks run is [Check conformance](../use/check-conformance.md).
   You should now see the sum of the tests as pytest prints it, and
   the report of each check, clean or with its findings.

7. **Record it.** Every versioned document keeps its history in a
   companion file beside it, `<file>.history.md`, which is only ever
   appended to. Each record is written in the same step as the
   change, through `scripts/forge-record.py`, never by an edit. What
   a history companion is, and why a record is appended by a script,
   is [Versioning and history](../about/versioning-and-history.md).
   You should now see a new record at the end of the companion of
   each document that changed.

8. **Release it.** Run `/release forge`, as [Release a
   version](../use/release-a-version.md) says. The release runs the
   engine's tests first, so that a broken script stops it before it
   costs anything. It then runs the checks and regenerates the README
   and the release notes. It offers `/document` and regenerates the
   pages only on your word. It saves the engine and the forge's own
   project as two commits. A change of behaviour is complete only
   once the intent is updated and the README re-rendered.
   You should now see two commits, one in the engine and one in
   `projects/forge`.

### When the change needs a test

Where a change of the operating layer needs a test, the order is
fixed:

1. The brief first, in the principal's words.
2. The build and its test.
3. The rounds of the intent and the solution design, right after the
   build, never across a release.

The reason is that a test can change the design of a mechanism. A
position written before the test would be rewritten after it. The
intent is brought to the built state before anything is released,
and until then the brief is the authority.

### When you send it as a pull request

A visitor's way to send feedback, an idea or a change is
`CONTRIBUTING.md`, which names the channels by kind. The easiest way
is to open a discussion first. A pull request follows these rules.

- **One matter.** A pull request carries one matter and what it
  needs, never several unrelated changes. A second matter goes in a
  second pull request, so that each can be judged, merged or declined
  on its own.
- **What a change of behaviour carries.**
  - The position in `projects/forge/10-intent.md`, saying what is
    wanted and why, with its record in the history beside it.
  - The item in `projects/forge/40-solution-design.md`, where the
    change solves something.
  - The change itself.
  - A description in plain words of what it changes and why, item by
    item, and of what you ran.
- **The description.** It lets the change be judged without reading
  it line by line. A pull request without it is sent back to be
  described.
- **Two repositories, two pull requests.** Where the change touches
  both repositories, it is two pull requests: one on the engine with
  the change itself, one on the forge's own project with the position
  and the design item, each naming the other.
- **How the two are merged.** Both or neither, in one sitting, the
  project first and the engine second, and no release between them.
  If one is declined, both are closed with the reason. Git cannot
  merge two repositories as one, and the release is where the engine
  and the intent are read together.
- **What it does not carry.** No release, and no regenerated README,
  release notes or documentation. Those are made at the next release.
- **A branch for a larger change.** For a change of more than a few
  lines, make a branch first with `python scripts/forge-branch.py
  forge <name>`, as [Work on a branch](../use/work-on-a-branch.md)
  says. Your fork's `main` then carries no commits of your own, and
  the branch goes away with the merge.
- **English.** Everything that enters the forge's own project is
  written in English, a brief included, because the project is
  public and read by everyone.
- **Who decides.** In your own clone you decide everything. What is
  merged into the public engine its author decides.

The contributing file also points at two fixed files, the code of
conduct and the security policy: [The security policy and the code
of conduct](../about/the-security-policy-and-the-code-of-conduct.md).

## What you have afterwards

The position in the intent, the item of the solution design where
there is one, the changed operating layer with its test, a record in
the history companion of every document that changed, and a release
in two commits. The README and the release notes say the new
behaviour, because the release regenerated them from the updated
sources.

## If something goes wrong

- **`/import-project` stops at once.** The directory
  `projects/<repository name>` already exists. Nothing is cloned.
- **The clone resolves no commit identity.** Git has no name and
  e-mail to sign commits on this machine, and saving commits nothing
  until git resolves one. The identity step of `/setup` gives the
  usual causes and the ways out.
- **A test is red.** `/test` reports it word for word as pytest
  printed it and fixes nothing. The fix is a round of its own: the
  script changed with its test.
- **`No module named pytest`.** The tests did not run. Install the
  one thing a contributor needs beyond `python`: `python -m pip
  install pytest`.
- **The release stops on a branch.** A release runs on `main` only.
  Save, then go back with `python scripts/forge-branch.py forge
  main`.
- **The release is refused as behind or diverged.** It offers `/pull`.
  A release also refuses a repository whose origin could not be
  reached.
- **The release stops on a failing CI head.** What GitHub ran on the
  origin's head failed. The release goes on only on the principal's
  word.
- **The release stops at a red test.** The failures are reported as
  `/test` reports them, and the release does not run until the fix.
- **A check reports findings.** They are settled by walkthrough (one
  finding at a time, each closed with the principal's verdict). A
  check is advisory: the principal may order the release to go on,
  and the findings he has not settled are parked by that word.
- **Your pull request is sent back.** It lacked the description of
  what it changes and why and of what was run.

## A worked example

An invented change: you want the script `scripts/<name>.py` to warn
when a project named `<slug>` has no project file.

1. You clone the forge's own project beside the engine with
   `/import-project <git-url>`, the address taken from
   `projects/README.md`.
2. You read `.claude/reference/development.md`.
3. The change needs a test, so the brief comes first, in the
   principal's words.
4. You make a branch, `python scripts/forge-branch.py forge
   warn-missing-project-file`, since the change is more than a few
   lines.
5. You change `scripts/<name>.py` and its test in `tests/`, and run
   `/test`. You see the sum as pytest prints it, nothing red.
6. Right after the build, you run `/forge intent forge` for the
   position that a missing project file is warned of, then `/forge
   solution-design forge` for the item that says the script does it.
   Each write appends its record to the companion beside the
   document.
7. You run `/check engine`. Since the round touched the operating
   layer, you also run `/check single-source-of-truth`.
8. Sent as a contribution, it becomes two pull requests: one on the
   engine with the script and its test, one on the forge's own
   project with the position and the item, each naming the other.
   Each describes what it changes and why and that `/test` and the
   two checks were run. The project's is merged first, the engine's
   second, in one sitting.
9. At the next release, `/release forge` runs the tests, the checks,
   and regenerates the README and the release notes, and lands in two
   commits.

## See also

- [Forge the intent](../use/forge-the-intent.md): iterating an intent.
- [Bring in an existing project](../use/bring-in-an-existing-project.md): cloning the forge's own project beside the engine with `/import-project`.
- [Check conformance](../use/check-conformance.md): running the checks.
- [Run the tests](../use/run-the-tests.md): running the tests.
- [Release a version](../use/release-a-version.md): the release.
- [Work on a branch](../use/work-on-a-branch.md): the branch a larger change is made on.
- [Render an output](../use/render-an-output.md): regenerating a render such as CONTRIBUTING from its recipe.
- [Generate the documentation](../use/generate-the-documentation.md): regenerating the pages.
- [Change a documentation page](change-a-documentation-page.md): how a fix of a page is made through the file the page mirrors.
- [Versioning and history](../about/versioning-and-history.md): the history companion a change is recorded in, and why a record is appended by a script.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own beside the engine.
- [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md): the two fixed files the contributing file points at.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
