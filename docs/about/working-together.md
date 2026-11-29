---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: ee7252d4e9d63b5c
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

Working together on one project means that two people, or two branches,
change the same repository and their work is merged by git. This page
is for anyone who shares a project, extends the forge or judges it. It
says how each kind of file merges, what the forge promises, and who
merges what.

## What it is

Every file of a project has one of three ways of merging. The forge
tells git which one through the project's `.gitattributes`, a file that
every project carries from the engine. The forge itself never merges or
pulls on its own judgement.

| Way | Files | At a merge |
|---|---|---|
| Text | artefacts (the documents of the chain), recipes (how an output is made), work specifications, threads (matters set aside), the project file, and the record files: the histories, the decisions, the resource indexes, the documentation map | merged by git as text; what git leaves in conflict is settled by a person |
| Derived: state | the ledger (the state of the project, computed from its documents) | never in git, made at read time |
| Derived: documents for a reader | the renders, the README, the release notes, CONTRIBUTING, the documentation, the state render, the companions of published files | made only on `main`, taken as `ours` at a merge and made again |
| Derived: published files | `.pptx` and `.docx` files in `published/` | binary, never merged |
| Immutable and unique | reviews, challenges, research, sources and closed threads | never conflict; a report's name is unique across branches too |

Immutability is a rule of the process, not a mechanism of git. Nothing
is locked. Every term of the forge has its line in the
[Glossary](../reference/glossary.md).

## How it works

### The attributes

The attributes of a project are few:

| Path | Attribute |
|---|---|
| `renders/**` | `merge=ours` |
| `/README.md` | `merge=ours` |
| `/RELEASE-NOTES.md` | `merge=ours` |
| `/CONTRIBUTING.md` | `merge=ours` |
| `docs/**` | `merge=ours` |
| `published/*.md` | `merge=ours` |
| `published/*.pptx` | `binary` |
| `published/*.docx` | `binary` |

The three root files are anchored with a leading slash. A bare name
would match at every depth. Where the file system ignores case, it
would match in every case too, and `recipes/readme.md` would be taken
for the README. The record files carry no attribute and merge as text.

The `ours` of the derived files needs a registration on each machine,
made once for every repository on it. A clone without it silently falls
back to a conflict on the derived files. For this reason the status
report says when the registration is missing.

### What the forge promises

One person on one project saves and pulls. With two people, or two
branches, this holds:

- **Derived state** never conflicts. [The ledger, made from the
  records](the-ledger.md) is not in git and is made anew at read time.
- **A record file** conflicts when both sides appended after one last
  line. The conflict is two tails and is settled by keeping both.
- **An artefact** conflicts when the same item or sentence changed on
  both sides. A person settles it with Claude's help, in the step of a
  conflict: see [Settle a conflict](../use/settle-a-conflict.md).
- **The IDs** of items stay one sequence per project. A number taken on
  two branches is reported after the merge. It is settled one item at a
  time with the principal (the person whose thinking is forged), never
  by Claude alone: the younger item is renumbered with a record. See
  [Stable IDs](stable-ids.md).
- **A version given twice** (two branches raised one document to the
  same number) is found by git at the merge. Both sides appended to the
  end of the document's history, so the two tails conflict. The
  version line of the header merges silently, because both sides wrote
  the same number. Whoever merges settles it in the same step.
- **A derived document** that two branches both made conflicts on the
  server. It is settled by making it again. The files for a reader are
  made on `main` only: see [Persistence in git](persistence-in-git.md).

When a version was given twice, the merged document takes the next
number. One record names the merge and what was joined. The records of
both sides keep their numbers.

### Several people

The work of several people has two roles.

- **A contributor** works on a branch and saves it, and the save pushes
  the branch. See [Work on a branch](../use/work-on-a-branch.md).
- **The integrator** merges the branch. This is typically the
  principal.

Where the merge request has no conflict, the integrator merges it on
the server. Where it has one, the integrator fetches the branch and
merges it on their own clone, with git itself and outside the forge's
scripts. What git leaves standing there is settled in the step of a
conflict.

The server merges with no attribute of the forge's. Two people who both
append to one history, or to the decisions, therefore have a
conflicting merge request there. A merge request is for reading and for
the merge that needs no hand.

### What the save does with a merge

The save rebases one's own commits onto the remote only where both
sides moved on. A branch that is merely ahead of the remote is pushed as
it stands, a merge commit included: see
[Save your work](../use/save-your-work.md). The integrator's merge of a
branch thus keeps its merge commit, and so does a contributor's merge
of the upstream. Nothing of the other side is replayed.

### Two windows of one person

Two windows on two projects collide nowhere, since each project is a
repository of its own. Two windows of one person on one project are not
solved by the forge. The person either does work in them that can be
merged afterwards, or arranges it through git: a branch, or a second
clone. A branch alone may not be enough. A branch switched in one
working tree is seen by both windows. The reason why this case is left
to git is not recorded.

## Why

The ledger and the record files are the files present on both sides of
a merge. The ledger made at read time and the threads kept as files of
their own take most of that away. Two people on one project are the
exception, and the exception is handled with git.

**Why the attributes travel with the project.** The registration on a
machine does not travel with a repository. A file in the repository
does.

**Why the save does not always rebase.** A rebase drops a merge commit
and replays what the merge brought in, and a contributor's branch meets
this.

**Why an integrator and contributors.** On a hosted project `main` is
protected by default, so not everyone can push to it. The model fits a
forge built around the principal. It removes every need to write to
`main` from a branch.

**Why a number or a version taken twice is settled afterwards.** A
clash comes a few times a year on a project of one or two people.
Detecting it and using the existing remedy costs nothing.

Three mechanisms are deliberately absent:

- **A merge driver of the forge's own for the record files.** It fails
  where the merge happens on the server and for a contributor without
  the registration. It would also be much code for a case of a few times
  a year.
- **A union merge of the record files.** It duplicates lines and does
  not order them.
- **A merge command of the forge.** The step of a conflict gives the
  same help without a new mechanism, and the merge stays with git.

## A worked example

A contributor and the integrator work on a project `my-idea`. Both
start from version 0.4 of its intent.

1. The contributor switches to a branch, changes one item of the
   intent, raises it to 0.5 and adds a record to its history. The save
   pushes the branch.
2. Meanwhile the integrator changes another item on `main`, also raises
   the intent to 0.5 and adds a record.
3. The merge request conflicts on the server, so the integrator merges
   the branch on their own clone.
4. The two items merge as text, being changed on one side each. The
   version line merges silently, since both sides wrote 0.5. The history
   conflicts: two tails after one last line.
5. In the step of a conflict Claude lays out both sides. The integrator
   decides, and both tails are kept.
6. The version was given twice, so the merged intent becomes 0.6, with
   one record that names the merge and what was joined.
7. The integrator saves. `main` is merely ahead of the remote, so it is
   pushed as it stands and the merge commit is kept.

The ledger took no part in the merge. The next reading makes it from
the merged documents.

## See also

- [Settle a conflict](../use/settle-a-conflict.md): the step of a
  conflict, done.
- [Persistence in git](persistence-in-git.md): the doors to git and why
  the files for a reader are made on `main` only.
- [Work on a branch](../use/work-on-a-branch.md): switching a repository
  to a branch.
- [Save your work](../use/save-your-work.md): the save, which pushes a
  merge made by hand as it stands.
- [The ledger, made from the records](the-ledger.md): why the ledger is
  made at read time.
- [Stable IDs](stable-ids.md): how an item number taken twice is
  settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
