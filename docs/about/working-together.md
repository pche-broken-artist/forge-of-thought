---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: dc9c4362d4b8aabe
inputs:
  - CLAUDE.md#Persistence (git)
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

Working together on one project means two people, or two branches,
changing the same project and bringing their work into one line
again. This page explains what the forge promises in that case, how
each kind of file of a project merges, and why it is built that way.
It is for anyone who works on a project with someone else, for
whoever extends the forge, and for whoever judges whether its way of
merging will hold.

## What it is

Every file of a project has one of three ways of merging. The forge
tells git which way each file takes through the project's
`.gitattributes`. Every project carries this file, copied from the
template `templates/gitattributes`. The forge itself still never
merges, pulls or rebases on its own judgement.

### Way 1: text

These files merge with git's ordinary text merge:

- the artefacts (the documents of the chain, such as the brief and
  the intent);
- the recipes;
- the work specifications;
- the threads (matters of a project set aside to be taken up later);
- the project file;
- the record files: the histories, the decisions, the resource
  indexes and the documentation map.

The record files carry no attribute. What git leaves in conflict in
any of these files is settled by a person in the step of a conflict
([Settle a conflict](../use/settle-a-conflict.md)).

### Way 2: derived

Derived files are made from other files, so they are never merged
by hand.

- The ledger (the one source of truth for a project's state) is
  never in git. It is made at read time, so it never conflicts
  ([The ledger, made from the records](the-ledger.md)).
- The documents for a reader are in git but are made only on `main`.
  At a merge they are taken as `ours` and then made again.
- The published files themselves are `binary` and never merged.

The documents for a reader are these:

- the renders (outputs made from the chain for one audience);
- the README;
- the release notes;
- CONTRIBUTING;
- the documentation;
- the state render;
- the published companions.

### Way 3: immutable and unique

Reviews, challenges, research, sources and closed threads never
conflict. Each is written once and never changed. The name of a
report is unique across branches too. Immutability is a rule of the
process. Nothing is locked.

### What the forge promises

One person on one project uses `/save` and `/pull`, and nothing more
is needed.

With two people, or two branches, the forge promises this:

- The derived state is made anew at read time and never conflicts.
- A conflict in a record file is two tails appended after one last
  line. It is settled by keeping both.
- A conflict in an artefact is the same item or sentence changed on
  both sides. It is settled by a person with Claude's help, in the
  step of a conflict.
- IDs stay one sequence per project. A number taken twice is settled
  after the merge ([Stable IDs](stable-ids.md)).
- A version given twice is settled in the same step of a conflict.

Two windows of one person on one project are not solved by the
forge.

## How it works

### The attributes

The template `templates/gitattributes` holds these lines:

| Pattern | Attribute | Way |
|---|---|---|
| `*` | `text=auto` | line endings normalised, so files do not fight between machines |
| `renders/**` | `merge=ours` | derived |
| `/README.md` | `merge=ours` | derived |
| `/RELEASE-NOTES.md` | `merge=ours` | derived |
| `/CONTRIBUTING.md` | `merge=ours` | derived |
| `docs/**` | `merge=ours` | derived |
| `published/*.md` | `merge=ours` | derived |
| `published/*.pptx` | `binary` | never merged |
| `published/*.docx` | `binary` | never merged |

The three root files are anchored with a leading slash. A bare name
would match at every depth. Where the file system ignores case (the
default on Windows and macOS), it would also match in every case.
Without the slash, a recipe named `recipes/readme.md` would be taken
as `ours` at a merge without any conflict.

The engine keeps a list of its own in its root `.gitattributes`:
`merge=ours` on `README.md`, `RELEASE-NOTES.md`, `CONTRIBUTING.md`
and `docs/**`.

The way of the derived files needs a registration on each machine,
once for every repository on it. The status report says when the
registration is missing. An unregistered clone silently falls back
to a conflict on the derived files.

### The integrator and the contributors

Work by several people on one project has one model: one integrator
and any number of contributors.

1. A contributor works on a branch and saves it. `/save` pushes the
   branch ([Work on a branch](../use/work-on-a-branch.md)).
2. The integrator merges the branch. The integrator is a maintainer
   of the repository and typically the principal (the person whose
   thinking is being forged).
3. Where the merge request has no conflict, the integrator merges it
   on the server.
4. Where it has a conflict, the integrator merges it on his own
   clone with git itself, outside the forge's scripts. What git
   leaves standing is settled in the step of a conflict.

The server merges with no attribute of the forge's. Two people who
both append to any history or to the decisions therefore have a
conflicting merge request on the server. A merge request on the
server is for reading and for the merge that needs no hand.

### The save after a merge

`/save` rebases one's own commits onto the remote only where both
sides moved on, that is, where the histories diverged. A branch that
is merely ahead of the remote is pushed as it stands, even with a
merge commit among its commits ([Save your work](../use/save-your-work.md)).
So the integrator's merge of a branch keeps its merge commit. A
contributor's merge of the upstream keeps its merge commit too.
Nothing of the other side is replayed. Where the histories have
diverged, `/pull` offers the merge.

### The step of a conflict

A conflicting rebase met by `/save` is left standing, not aborted.
The step of a conflict then runs as a walkthrough (one item per
message, each closed with the principal's verdict):

1. Claude lays both sides out, one conflict one question.
2. The principal decides.
3. Claude writes the chosen wording into the file. For an artefact
   it also writes a `changed` record into the artefact's history.
   For a record file, both tails are kept.
4. The git commands that finish the step run only after the
   principal's yes. A hook (a check Claude Code runs before each git
   command) puts each of them to him.
5. `/save` then pushes the clean repository.

The same step serves a merge the integrator makes by hand. The
mechanics and the doors to git are explained in
[Persistence in git](persistence-in-git.md).

### A number or a version taken twice

IDs are taken at the write, with no block of numbers and no reading
over the branches. Two branches that took the same number are
reported after the merge. The younger item is renumbered with a
record, in a walkthrough, never by Claude alone.

A version given twice means two branches both raised a document to
the same number. Git itself finds it. Both sides appended their
records to the end of the document's history, so the two tails
conflict as text. The header's `version:` line conflicts only where
the two numbers differ. Where both sides wrote the same number, that
line merges silently, and the history tails are where the clash
shows.

Whoever merges settles it in the step of a conflict:

- the merged document takes the next number;
- one `changed` record names the merge and what was joined;
- the records of both sides keep their numbers.

### Two windows of one person

A bare `/save` is for one window. It commits every repository with
changes, the other window's half-written work included. On two
projects the windows collide nowhere, because each project is a
repository of its own. On one project the person either does work
the two windows can merge afterwards, or arranges it through git: a
branch, or a second clone. A branch alone is not always enough,
because a branch switched in one working tree is seen by both
windows. Why the forge leaves this to git rather than solving it,
the reason is not recorded.

## Why

The files present on both sides of a merge are the ledger and the
record files. Making the ledger at read time takes most of the
trouble away. Keeping the threads as files of their own takes away
more.

Two people on one project are the exception. The exception is
handled with git. For that reason the forge has no merge driver of
its own for the record files, no union merge and no merge command:

- A driver of the forge's own for the record files was let go. It
  fails where the merge happens on the server, and for a contributor
  whose machine lacks the registration. It would also be the most
  code of the plan, for a case that comes a few times a year.
- Git's union merge was let go. By git's own documentation it
  duplicates lines and does not order them.
- A merge command of the forge's own was let go. The step of a
  conflict in `/save` and on the hook's ask gives the same help
  without a new mechanism. The merge stays git's.

The record files therefore merge as text, and a conflict in them is
two tails kept both.

A number or a version taken twice is settled after the fact. A clash
comes a few times a year on a project of one or two people.
Detection with the existing remedy costs nothing. Preventing the
clash in advance would cost the most code of the plan.

The integrator model exists because a hosted project's `main` is
protected by default. A design in which everyone pushes to `main` is
refused by that protection. The model fits a forge built around the
principal. It also removes every need to write to `main` from a
branch.

The documents for a reader are made only on `main`. Two branches
making the same one would conflict on the server. Such a conflict is
settled by making the document again.

## A worked example

A contributor and the integrator work on the project `<slug>`.

1. The contributor creates the branch `add-risks`, adds an item to
   the intent, and saves. `/save` pushes the branch.
2. Meanwhile the integrator also changed the intent on `main`. Both
   sides appended a record to the intent's history, and both raised
   the intent to the same version.
3. The contributor opens a merge request. The server shows a
   conflict, because it merges with no attribute of the forge's.
4. The integrator fetches the branch onto his own clone and merges
   it with git. Git takes `docs/**`, the renders and the README as
   `ours` through the attributes. The ledger is not in git at all.
5. Git leaves the intent's history in conflict: two tails after one
   last line. The header's `version:` line merged silently, because
   both sides wrote the same number.
6. In the step of a conflict, Claude lays out each conflict as a
   walkthrough. The history keeps both tails. The intent takes the
   next version, with one `changed` record naming the merge and what
   was joined. If both sides had changed the same item, the
   principal chooses its wording and Claude writes it.
7. The finishing git commands run on the integrator's yes. `/save`
   on `main` pushes the merge as it stands, merge commit included,
   because the branch is merely ahead of the remote.
8. The documents for a reader are made again on `main`. If an item
   number was taken on both sides, it is reported after the merge
   and renumbered in a walkthrough.

For any term of the forge on this page, see the
[Glossary](../reference/glossary.md).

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

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
