---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: d19db50d61fd305b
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
  - .claude/skills/github/SKILL.md
  - projects/forge/10-intent.md#POS.2060
---

# Working together on one project

Working together on one project means two people, or two branches,
changing the same project and bringing their work together with git.
This page explains how each kind of file of a project merges, what
the forge promises when work comes together, and how several people
share one project. It is for anyone who uses the forge, extends it or
weighs whether it fits a team. Every term of the forge is also in the
[Glossary](../reference/glossary.md).

## What it is

Every file of a project has one of three ways of merging. The forge
tells git which way through the project's `.gitattributes`, a file
every project carries, copied from the engine's
`templates/gitattributes`. Those attributes travel with the
repository, so every clone of the project knows them.

| Way | Which files | What happens at a merge |
| --- | --- | --- |
| Text | the artefacts, the recipes, the work specifications, the threads, the project file, and the record files | git merges them as text; what git leaves in conflict is settled by a person |
| Derived | the ledger; the documents for a reader | the ledger is never in git; the documents for a reader are made only on `main`, taken as `ours` at a merge and made again |
| Immutable and unique | reviews, challenges, research, sources and closed threads | they never conflict |

The record files of the text way are these:

- the histories: the companion file beside each versioned document,
  one record per change.
- the decisions.
- the resource indexes.
- the documentation map.

They carry no attribute and merge as text like the artefacts.

The derived way has two parts. The first is the ledger (the table of
the state of a project, made from the documents). It is never in git
and is made at read time, as
[The ledger, made from the records](the-ledger.md) explains. The
second is the documents for a reader:

- the renders.
- the README.
- the release notes.
- CONTRIBUTING.
- the documentation.
- the state render.
- the published companions.

These are in git and made only on `main`. At a merge git takes them
as `ours` (the side being merged into) and they are made again. Why
they are made on `main` only is explained in
[Persistence in git](persistence-in-git.md). The published files
themselves, the `.pptx` and `.docx` files, are marked `binary` and are
never merged. The derived way needs a registration on each machine,
once for every repository on it. The status report says when that
registration is missing, because a clone without it silently falls
back to a conflict.

The three files at the root of a project (`README.md`,
`RELEASE-NOTES.md`, `CONTRIBUTING.md`) are written in the attributes
with a leading slash, such as `/README.md`. A bare name matches at
every depth. Where git ignores case, the default on Windows and macOS,
a bare name also matches in every case. So a file such as
`recipes/readme.md` would be taken as `ours` without a conflict, and
the slash keeps the rule to the root.

The immutable and unique way holds the reviews, the challenges, the
research, the sources and the closed threads. They never conflict,
because each is written once and its name is unique across branches
too. That a document is not edited is a rule of how the forge is
worked, not something git enforces: nothing is locked.

## How it works

### What the forge promises

One person on one project saves and pulls, and nothing more is
needed. The save is described in [Save your work](../use/save-your-work.md).

With two people, or two branches, the forge promises this:

- The derived state never conflicts: it is made anew at read time or
  made again after the merge.
- A conflict in a record file is two tails appended after one last
  line. It is settled by keeping both.
- A conflict in an artefact is the same item or sentence changed on
  both sides. It is settled by a person with Claude's help, in the
  step of a conflict.
- IDs stay one sequence per project. A number taken twice is settled
  after the merge.
- A version given twice is found by git and settled in the step of a
  conflict.

The step of a conflict is what holds whenever a rebase or a merge
stands in conflict, whoever started it. The conflict is left standing,
not aborted. Claude lays both sides out as a walkthrough (one
conflict at a time, each put to the principal for a verdict). The
principal (the person whose thinking is being forged, with the final
word on all content) decides. Claude writes the chosen wording into
the file and a record into the artefact's history; in a record file
both tails are kept. The commands of git that finish the step run
only after the principal says yes to each. Then the save runs again.
How it is done is the page [Settle a conflict](../use/settle-a-conflict.md).

### A number or a version taken twice

IDs are taken at the write, one sequence per project, with no blocks
reserved and no reading across branches. Two branches that took the
same number are reported after the merge. The younger item is then
renumbered with a record, in a walkthrough and never by Claude alone.
How that renumbering works is the page [Stable IDs](stable-ids.md).

A version given twice means that two branches both raised one
document to the same number. Git finds it itself. Both sides appended
their records to the end of the document's history, and that
conflicts as text whenever both raised the version. The `version:`
line of the header conflicts only where the two numbers differ; where
they are the same it merges silently. Whoever merges settles it: the
merged document takes the next number and one `changed` record that
names the merge and what was joined. The records of both sides keep
their numbers.

### Several people: one integrator and contributors

Several people on one project work in two roles:

- a contributor: works on a branch and saves it, the save pushing the
  branch.
- the integrator: typically the principal, who merges the
  contributors' branches.

How a repository is switched to a branch is the page
[Work on a branch](../use/work-on-a-branch.md).

The integrator merges a branch in one of two places:

- on the server, where the merge request has no conflict.
- on his own clone, with git itself and outside the forge's scripts,
  where it has a conflict. What git leaves standing is settled in the
  step of a conflict.

The server merges with no attribute of the forge's. Two people who
both append to a history or to the decisions therefore have a
conflicting merge request there. A merge request on the server is for
reading and for the merge that needs no hand.

A pull request on GitHub is read through `/github <number>`, which
brings its head here under a ref that is no branch and says whether a
merge into the base as it stands here would be clean; see
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).

The save rebases one's own commits onto the remote only where both
sides moved on, so that the histories diverged. A branch merely ahead
of the remote is pushed as it stands, even with a merge commit among
its commits. So the integrator's merge of a branch, and a
contributor's merge of the upstream, keep their merge commit, and
nothing of the other side is replayed.

### Two windows of one person

Two windows of one person on one project are not solved by the
forge. The person arranges it through git: a branch, or a second
clone where a branch in one working tree is not enough, since a
branch switched in one working tree is seen by both windows. The
reason the forge leaves this to git is not recorded. On two
different projects the windows collide nowhere, because each project
is a repository of its own.

## Why

The ledger and the record files are the files present on both sides
of a merge. Making the ledger at read time, and keeping threads as
files of their own, takes most of that away. Two people on one
project are the exception, and the exception is handled with git.

The attributes live in each project rather than only in a global
configuration of git, because the attributes travel with the
repository and a machine's configuration does not.

The model of one integrator and contributors exists because a hosted
project's `main` is protected by default and refuses a push from
everyone. The model is consistent with a forge built around the
principal. It also removes every need to write to `main` from a
branch.

The save rebases only a diverged branch, rather than before every
push, because a rebase drops a merge commit and replays what it
brought in. A contributor's branch meets exactly that.

A number or a version taken twice is settled after the fact rather
than prevented. A clash happens a few times a year on a project of
one or two people, and detection with the existing remedy costs
nothing. Reserving blocks of IDs or allocating numbers across
branches would have cost the most code.

Three other mechanisms were considered and let go:

- A merge driver of the forge's own for the record files: the record
  files are text and a conflict in them is two tails kept both. A
  driver fails where the merge happens on the server and for a
  contributor without the registration. It would also be the most
  code for a case of a few times a year.
- A union merge for the record files: by git's own documentation it
  duplicates lines and does not order them.
- A merge command of the forge: the same help is given without a new
  mechanism by the step of a conflict, run from the save or after a
  merge made by hand. The merge stays git's.

## A worked example

A project `example-project` has one integrator and one contributor.

1. The contributor makes a branch `add-scope` and works on the
   intent there. The intent goes from version 0.3 to 0.4 and gains a
   new item. The save pushes the branch.
2. Meanwhile the integrator, on `main`, also raises the intent to 0.4
   and adds an item of his own, which takes the same number. He
   renders the README.
3. The contributor's merge request conflicts on the server: both
   sides appended records to the intent's history, and the server
   merges with no attribute of the forge's.
4. The integrator brings the branch to his own clone and merges it
   with git itself. Git takes the README as `ours`. The `version:`
   line of the intent merges silently, since both say 0.4. The
   history conflicts: two tails after one last line. The two new
   items may also conflict where they stand.
5. In the step of a conflict Claude lays out each conflict and the
   principal decides. Both tails of the history are kept. The merged
   intent takes version 0.5 with one `changed` record that names the
   merge and what was joined; the records of both sides keep 0.4.
6. The integrator saves. The branch is ahead of the remote with a
   merge commit among its commits, so it is pushed as it stands.
7. After the merge the item number taken twice is reported, and the
   younger item is renumbered with a record in a walkthrough. The
   ledger is made anew when it is next read, and the README is made
   again on `main`.

## See also

- [Settle a conflict](../use/settle-a-conflict.md): the step of a
  conflict, done.
- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md):
  `/github`, which reads a pull request and brings its change here
  before the merge.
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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
