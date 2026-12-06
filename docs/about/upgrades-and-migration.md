---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: eed53a130fc8aaf6
inputs:
  - projects/forge/10-intent.md#POS.0940
  - projects/forge/10-intent.md#POS.0820
  - projects/forge/10-intent.md#POS.1740
  - projects/forge/10-intent.md#POS.2030
  - projects/forge/40-solution-design.md#SOL.0800
  - CLAUDE.md#Persistence (git)
  - templates/project.md
  - scripts/forge-migrate.py
---

# Upgrades and migration

An upgrade is how a project follows a new release of the engine, and
a migration is the one command that rewrites a project when a release
changes the shape of its files. This page explains both: what they
are, how they run and why they are built so. It is for anyone who
uses the forge, extends it or weighs it up. The principal (the person
whose thinking is being forged, with the final word on every
decision) is the one who starts both.

## What it is

An upgrade is a pull of the engine (`forge-pull`), a fast-forward of
its `main`. Nothing else is installed or converted by the pull
itself.

A project records no engine version. The checks measure it against
the conventions the engine has today. The reason a project carries no
engine version is not recorded. Why the engine knows nothing of its
projects at all is said in
[Projects and the engine](projects-and-the-engine.md).

Every release has release notes, and their Action required lines say
what to do after the pull. After a pull, `/pull` shows the Action
required lines of every release crossed. It then offers `/check
light` and `/check project` on each project, and those checks say
what the changed conventions mean for that project. The steps after a
pull are set out in [Upgrade the engine](../use/upgrade-the-engine.md).

Artefacts do not expire with the conventions. An artefact (a document
of the chain, such as a brief or an intent) stays valid under the
conventions it was written to. A finished or dormant project that no
longer conforms is a fact to report, never a defect to chase.
Bringing a project to newer conventions is the principal's decision,
made project by project and never assumed.

## How it works

### An upgrade of a few lines

Most releases change a convention in a few lines. The checks name
what changed in a project. Claude then brings the project current on
the principal's word.

### A release that changes the shape of files

A release that changes the shape of files comes with a migration. The
migration is one command, `/migrate <slug>`, run always on the
principal's word. Inside it a script does every deterministic step.
Claude, within the same command, does what needs judgement, such as
judging where each thread came from from the script's print. How to
run it is set out in [Migrate a project](../use/migrate-a-project.md).

The script (`scripts/forge-migrate.py`) recognises the shape of a
project from the project itself, never from an engine version in it.
The shape is a set of marks, one per step:

- the project file `project.md` exists;
- no header of an artefact, a work specification, a recipe, an index
  or the documentation map carries a field that changes with a round;
- `threads/` exists, or the project has no threads file;
- `.gitattributes` exists;
- `ledger.md` is out of git's index.

A project without the project file is of the shape before the
migration. For such a project the one remedy is `/migrate`.

The script runs only the steps whose marks are missing. Each step
verifies its own mark afterwards, and an unfinished project is
reported. For a project of the old shape the ledger (the file of a
project's state, made from its documents) moves out of git: the
hand-kept ledger is copied as it stands into an immutable archive.
What that means for the ledger is told in
[The ledger, made from the records](the-ledger.md).

The script has three forms that matter here:

- the dry run, the default: it prints the marks and, for every step
  still missing, what it would change, and writes nothing;
- `--apply`: it runs the missing steps;
- `--undo`: it takes back the last `--apply` from the script's own
  record of what it changed and created.

The migration commits nothing. `/save` follows it. Until that save a
run can be undone, with nothing it did left behind and nothing it did
not make removed. After the migration, `/check light` and `/check
project` run on the project.

### Once per project, on one clone

A migration runs once per project, on one clone, on `main`. Everyone
else pulls the migrated project before working on. The script
refuses `--apply` where the project is a repository of its own and
any of these holds:

- the working tree has unsaved changes to tracked files;
- the branch is behind or diverged from its origin;
- the origin could not be reached;
- the branch is not `main`.

The migration is one large change. A clone that cannot see its
origin cannot know it is the one clone that should run it.

After a pull of the engine, Action required says what to do with
every project the clone keeps. A project already migrated elsewhere
is pulled by `/pull`. A project not yet migrated is run through
`/migrate` on that one clone and saved. Whose machine the clone is
on makes no difference: every user of the engine migrates his own
projects.

### A project outside git

A project outside git is migrated the same way. Being outside git is
a property of a project, not a defect. None of the refusals above
applies there, and Claude runs no git on it. The way back is the
backup the principal is told to take before `--apply`, and `--undo`
refuses there. A run that stops midway is finished by running it
again, because the marks are its memory: the steps already done are
not run twice.

### Nothing writes into a project of the old shape

Until a project is migrated, nothing writes into it. The state map,
`/check project` and every command that would write into it say
"shape before the migration, run `/migrate`" and do not write. A
check reports the old shape as one finding with that fix, and raises
nothing else of the new shape against the project. The project is
still read.

Whatever migrates a project runs on `main` only. It refuses a
repository behind or diverged from its origin and offers `/pull`.

### What needs no migration

A file made from a template keeps of the template's comments only
the one line that names it, `<!-- Shape: templates/<name>.md -->`.
The comment itself stays in the template, where whoever makes or
checks a file reads it. As a result, a change of a template's wording
changes no file of any project. The templates and that line are
listed in [Templates](../reference/templates.md).

A file made before this rule may keep the comment it was born with.
Nothing reads that comment, no check reports it, and only the
template's wording holds. Its owner may have the comment replaced by
the line, through `/migrate` with its form for the comments; nobody is
made to, and an immutable file keeps its comment.

A document written before the one mark of blocking of an open
question may be brought to that mark the same way, through `/migrate`
with its form for the blocking mark. That mark is explained in
[Open questions](open-questions.md).

Neither of these forms is a mark of the shape, and neither is a
condition of any write.

## Why

The ordinary path of an upgrade was made for changes of a few lines,
which Claude brings in by hand on the principal's word. A release
that changes the shape of files rewrites files of every project, in
every clone of every colleague. Such a rewrite must come out the same
everywhere, and a hand migration cannot promise that. So the
deterministic steps are a script, and one command holds the script and
Claude's judgement together.

The migration runs on one clone because it is one large change. A
clone that cannot see its origin cannot know whether it is the one
that should run it.

Nothing writes into a project of the old shape because the engine
cannot write two shapes. The migration itself stays the principal's
decision for each project.

The way back from a migration is always the engine and every project
together. The engine refuses the old shape once a release has made
the new one.

A template's comment stays in the template so that a rule the
comment owns stands in one place.

Why a project records no engine version is not recorded.

## A worked example

A project `example-project` was made by an older engine. Its
artefacts carry a date in their headers, its threads sit in one file,
it has no project file and no `.gitattributes`, and its ledger is
kept in git. The principal pulls the engine.

1. `/pull` shows the Action required lines of the release crossed.
   They say to run `/migrate` on every project, on one clone, then
   `/save`.
2. Until then, the state map and `/check project` on `example-project`
   say "shape before the migration, run `/migrate`", and no command
   writes into it.
3. On `main`, with a clean working tree and an origin it can reach,
   the principal runs `/migrate example-project`. The dry run prints
   the five marks, all missing, and what each step would change.
4. On the principal's word the steps run. The project file is made.
   The changing fields leave the headers. The ledger's knowledge
   becomes records, the old ledger is archived and taken out of git.
   The threads file is cut into one file per thread. The attributes
   file is added. Claude judges where each thread came from, from the
   script's print.
5. `/check light` and `/check project` run on the project. Every mark
   is now present.
6. The principal saves with `/save`. Colleagues working on the same
   project pull it rather than migrate it again.

```
before                         after
------                         -----
headers with a date            headers without changing fields
threads in one file            threads/<one file per thread>
no project.md                  project.md
no .gitattributes              .gitattributes
ledger.md in git               ledger.md out of git, archive kept
```

## See also

- [Upgrade the engine](../use/upgrade-the-engine.md): the steps after
  a pull of the engine.
- [Migrate a project](../use/migrate-a-project.md): running
  `/migrate`, and its two further forms.
- [Projects and the engine](projects-and-the-engine.md): why the
  engine does not know the projects.
- [The ledger, made from the records](the-ledger.md): what the first
  migration made of the hand-kept ledger.
- [Open questions](open-questions.md): the one mark of blocking.
- [Templates](../reference/templates.md): the templates and the line
  that names one in a file made from it.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
