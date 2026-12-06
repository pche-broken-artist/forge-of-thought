---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: bd91985bc1330151
inputs:
  - CLAUDE.md#Persistence (git)
  - .claude/skills/save/SKILL.md#The step of a conflict
  - templates/gitattributes
  - projects/forge/10-intent.md#POS.1560
  - projects/forge/10-intent.md#POS.1690
  - projects/forge/10-intent.md#POS.1700
  - projects/forge/10-intent.md#POS.1750
  - projects/forge/10-intent.md#POS.1770
  - projects/forge/10-intent.md#POS.1790
  - projects/forge/40-solution-design.md#SOL.0730
  - projects/forge/40-solution-design.md#SOL.0780
  - projects/forge/40-solution-design.md#SOL.0840
  - projects/forge/10-intent.md#REJ.0280
  - projects/forge/10-intent.md#REJ.0340
  - projects/forge/10-intent.md#REJ.0350
---

# Working together on one project

Every file of a project merges in one of three ways, and the forge
tells git which way each file takes. This page explains those three
ways, what the forge promises when two people or two branches work
on one project, and how a contributor's work reaches the main line.
It is for anyone who uses the forge with others, extends it, or
weighs whether it fits a team. Terms of the forge are explained in
one line each in the [Glossary](../reference/glossary.md).

## What it is

A project is a git repository of its own. When two lines of work
meet in a merge, each file of the project is handled in one of three
ways:

| Way | Files | At a merge |
|---|---|---|
| Text | the artefacts, the recipes, the work specifications, the threads, the project file, and the record files (the histories, the decisions, the resource indexes, the documentation map) | git merges them as text; what git leaves in conflict is settled by a person |
| Derived | the ledger; the documents for a reader (the renders, the README, the release notes, CONTRIBUTING, the documentation, the state render, the published companions); the published files | the ledger is never in git; the documents for a reader are taken as `ours` and made again; the published files are binary and never merged |
| Immutable and unique | reviews, challenges, research, sources and closed threads | they never conflict; a report's name is unique across branches too |

An artefact is a document of the chain, such as the intent. The
ledger is the single source of truth for a project's state. It is
made from the documents each time it is read
([The ledger, made from the records](the-ledger.md)). A record file
is a file that is only ever appended to, such as the history beside
a versioned document.

The forge still never merges, pulls or rebases on its own judgement.
It tells git the way of each file, and the merge stays git's.

## How it works

### The attributes of a project

Every project carries a `.gitattributes` file, copied from the
engine's template `templates/gitattributes` when the project is made.
It holds these lines:

- `* text=auto`: line endings are normalised, so files do not fight
  between machines.
- `merge=ours` on `renders/**`, `/README.md`, `/RELEASE-NOTES.md`,
  `/CONTRIBUTING.md`, `docs/**` and `published/*.md`: the derived
  documents for a reader.
- `binary` on `published/*.pptx` and `published/*.docx`: the
  published files, never merged.

The record files carry no attribute and merge as text.

The three root files are written with a leading slash. A bare name
matches at every depth, so `README.md` alone would also match a file
such as `recipes/readme.md`. With `core.ignorecase` (the default on
Windows and macOS) it would match in every case as well. The slash
anchors the line to the root of the project.

Each project also carries a `.gitignore`. It keeps out of git what
never belongs there: the ledger, the lock files an office program
leaves beside an open document, and the files an operating system
leaves in a folder by itself.

The way of the derived files also needs a registration on each
machine, once for every repository. The status report says when it
is missing. Because a clone without it silently falls back to a
conflict, the status report watches for it.

### Derived files are made on main

The documents for a reader are made only on `main`. Two branches
that made the same one conflict on the server, and the conflict is
settled by making the document again. Why they are made on `main`
only, and which commands refuse otherwise, is explained in
[Persistence in git](persistence-in-git.md).

### What the forge promises

- **One person on one project:** `/save` and `/pull`, nothing more.
- **Two people, or two branches:**
  - The derived state is made anew at read time and never conflicts.
  - A conflict in a record file (a history, the decisions, an index)
    is two tails appended after one last line. It is settled by
    keeping both.
  - A conflict in an artefact is the same item or sentence changed on
    both sides. It is settled by a person, with Claude's help, in the
    step of a conflict.
  - IDs stay one sequence. A number taken twice is settled after the
    merge.
  - A version given twice is settled in the step of a conflict.
- **Two windows of one person on one project:** not solved by the
  forge.

### The step of a conflict

The step of a conflict holds whenever a rebase or a merge stands in
conflict, whoever started it: `/save`, a merge made by hand, or a
session (one run of Claude) that found it standing. The conflict is
left standing, not aborted. Claude lays both sides out as a
walkthrough: one conflict per question, each closed by the
principal's verdict. The principal (the person whose thinking is
forged) decides. Claude writes the chosen wording into the file, and
for an artefact a `changed` record into its history, as for any
change. For a record file both tails are kept. The git commands that
finish the step run only on the principal's yes. Then `/save` runs
again. How to do it is [Settle a conflict](../use/settle-a-conflict.md).

### An ID or a version taken twice

IDs are taken at the write, one sequence per project, with no blocks
reserved and no reading across branches. Two branches that took the
same number are reported after the merge. The younger item is then
renumbered with a record, in a walkthrough, never by Claude alone
([Stable IDs](stable-ids.md)).

A version given twice means two branches both raised one document to
the same number. Git itself finds it. Both sides appended their
records to the end of the document's history, and those two tails
conflict as text whenever both raised it. The header's `version:`
line conflicts only where the two numbers differ. Where they are the
same, it merges silently. The person who merges settles it: the
merged document takes the next number and one `changed` record that
names the merge and what was joined. The records of both sides keep
their numbers.

### One integrator and contributors

Several people on one project work in two roles:

- **Contributor:** works on a branch and saves it; `/save` pushes the
  branch ([Work on a branch](../use/work-on-a-branch.md)).
- **Integrator:** a maintainer, typically the principal, who merges
  the branch.

Where the merge request has no conflict, the integrator merges it on
the server. Where it has one, the integrator merges on his own clone
with git itself, outside the forge's scripts, and settles what git
leaves standing in the step of a conflict. The server merges with no
attribute of the forge's. So two people who both appended to any
history or to the decisions have a conflicting merge request there.
A merge request on the server is for reading and for the merge that
needs no hand.

After the merge, `/save` pushes the result
([Save your work](../use/save-your-work.md)). The save rebases one's
own commits onto the remote only where both sides moved on. A branch
merely ahead of the remote, a merge commit among its commits, is
pushed as it stands. So the integrator's merge of a branch and a
contributor's merge of the upstream keep their merge commit, and
nothing of the other side is replayed.

### Two windows of one person

A bare `/save` is for one window. Because it commits every
repository with changes, it would take the other window's
half-written work too. On two projects the windows collide nowhere,
since each project is a repository of its own. On one project the
forge solves nothing: the person either does work the two windows
can merge afterwards, or arranges it through git. That means a
branch, or a second clone where a branch is not enough. A branch
switched in one working tree is seen by both windows.

## Why

- **Why three ways.** The ledger and the record files are the files
  present on both sides of a merge. Making the ledger at read time
  and keeping each thread as a file of its own take most of that
  away.
- **Why the record files merge as plain text.** Two people on one
  project are the exception, and the exception is handled with git.
- **Why no merge driver of the forge's own for the record files.** A
  driver fails where the merge happens on the server, and for a
  contributor without the registration on his machine. It would also
  be the most code for a case of a few times a year.
- **Why no union merge.** By git's own documentation, a union merge
  duplicates lines and does not order them.
- **Why no merge command of the forge.** The step of a conflict gives
  the same help without a new mechanism. The merge stays git's.
- **Why the attributes live in each project.** The attributes travel
  with the repository; a configuration of the machine does not.
- **Why the save rebases only where both sides moved on.** A rebase
  drops a merge commit and replays what it brought in, which a
  contributor's branch meets.
- **Why an integrator and contributors.** A hosted main is protected
  by default, so not everyone can push to it. The model fits a forge
  built around the principal, and it removes every need to write to
  `main` from a branch.
- **Why IDs and versions are settled after the merge.** A clash comes
  a few times a year on a project of one or two people. Finding it
  and using the existing remedy costs nothing.
- **Why two windows on one project are left to git.** The reason is
  not recorded.

## A worked example

A contributor and an integrator work on the project `example`.

1. The contributor switches the project to the branch `new-scope`.
   In a round of work he changes an item of the intent and raises the
   intent from 0.4 to 0.5. The record of the change is appended to
   the intent's history.
2. He runs `/save example`. The branch is new, so it is pushed as
   new.
3. Meanwhile the principal, on `main`, changed another sentence of
   the same item, raised the intent to 0.5 as well, and rendered the
   README.
4. The merge request conflicts on the server, so the integrator
   merges the branch on his own clone with git itself.
5. Git leaves two files in conflict:
   - the intent's history: two tails after one last line, kept both;
   - the item of the intent: changed on both sides, laid out by
     Claude as one question and settled by the integrator's verdict.
6. The header's `version:` line does not conflict, since both sides
   say 0.5. The two tails of the history already show the version
   given twice.
7. In the same step the merged intent takes 0.6, with one `changed`
   record naming the merge and what was joined. Both 0.5 records
   keep their number.
8. The README is not in conflict: it is taken as `ours` and made
   again on `main`.
9. The integrator runs `/save example`. The repository is merely
   ahead of its origin, so it is pushed as it stands and the merge
   commit is kept.

## See also

- [Settle a conflict](../use/settle-a-conflict.md): the step of a
  conflict, done.
- [Persistence in git](persistence-in-git.md): the doors to git and
  why the files for a reader are made on `main` only.
- [Work on a branch](../use/work-on-a-branch.md): switching a
  repository to a branch.
- [Save your work](../use/save-your-work.md): the save, which pushes
  a merge made by hand as it stands.
- [The ledger, made from the records](the-ledger.md): why the ledger
  is made at read time.
- [Stable IDs](stable-ids.md): how an item number taken twice is
  settled.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
