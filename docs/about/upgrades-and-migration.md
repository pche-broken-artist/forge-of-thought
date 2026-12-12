---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: e9b0ee6415752683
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

An upgrade is how an installation of the forge follows a new release
of the engine, and a migration is how a project follows a release
that changes the shape of its files. This page explains both: what
they are, how they work and why they are built this way. It is for
anyone who uses the forge, extends it or weighs it. Every term of the
forge is also explained in one line in the
[Glossary](../reference/glossary.md).

## What it is

An upgrade is a pull of the engine: a fast-forward of its `main`
branch (the released line of the engine). The steps you take after
such a pull are on [Upgrade the engine](../use/upgrade-the-engine.md).

The engine does not know the projects. Each project is a repository
of its own beside the engine, or a folder outside git. Why the engine
is kept apart from them is explained on
[Projects and the engine](projects-and-the-engine.md).

A project records no engine version. The checks measure a project
against the conventions of the engine as it stands today. The reason
a project records no engine version is not recorded.

After a pull, the release notes say in their Action required lines
what to do. `/pull` shows those lines for every release the pull
crossed. It then offers the light check and the project check on each
project, which say what the changed conventions mean for that
project.

Artefacts (the versioned documents of the chain, such as the intent)
do not expire with the conventions. An artefact stays valid under the
conventions it was written to. A finished or dormant project that no
longer conforms is a fact to report, never a defect to chase.
Bringing a project to newer conventions is a decision of the
principal (whoever's thinking the project forges). The principal
makes it per project, and it is never assumed.

## How it works

### An upgrade of a few lines

Most releases change little. The checks name what changed for a
project. Claude then brings the project in line on the principal's
word.

### A release that changes the shape of files

A release that changes the shape of files comes with a migration.
The migration is one command, `/migrate`, run on the principal's
word. Within it, a script does every step that is deterministic, and
Claude does what needs judgement. For example, the script guesses
where each thread (an open line of thought of the project) came from
and prints its guess, and Claude judges the guess. How to run the
command is on [Migrate a project](../use/migrate-a-project.md).

### The shape as a set of marks

The script recognises the shape of a project from the project itself,
never from an engine version. The shape is a set of marks, one per
step of the migration:

- the project file exists: the small file that names the project, its
  kind and its language;
- no header of a versioned document carries a field that changes with
  every operation, such as a date;
- the folder of threads exists, or the project has no threads file at
  all;
- the file of git attributes exists;
- the ledger (the table of the project's state) is out of git.

A project without the project file is of the shape before the
migration. Its one remedy is `/migrate`.

The script runs only the steps whose mark is missing. Each step checks
its own mark afterwards, and an unfinished project is reported. A
library (a project that holds material rather than one thought) takes
the same steps but the one on threads.

### A dry run, then the run, and a way to undo it

By default the script makes a dry run. It writes nothing and prints
the marks and, for each missing step, what it would change. With
`--apply` it runs the missing steps. With `--undo` it takes back its
last run. It restores every changed file from git and removes every
file it made, from a list of its own work it keeps for this purpose.

The script commits nothing. The save follows the migration, so a run
can be undone before the save.

One step concerns the ledger. Earlier, that table was kept by hand
and stored in git. The first migration turned what only the hand-kept
ledger knew into records and froze the old table as an archive. What
the ledger is now is explained on
[The ledger, made from the records](the-ledger.md).

### Once per project, on one clone, on main

A migration runs once per project, on one clone (one copy of the
repository on one machine), and everyone else pulls the result.

Where the project is a repository of its own, `--apply` refuses in
four cases:

- the working tree has unsaved changes to tracked files;
- the branch is behind its origin or diverged from it;
- the origin could not be reached;
- the branch is not `main`.

Whatever migrates a project runs on `main` only. A command that is
refused this way offers `/pull`.

### A project outside git

A project outside git is migrated the same way. None of the refusals
above applies to it, because the forge runs no git on it. Its way back
is the backup the principal is told to take before `--apply`. `--undo`
refuses there. A run that stops midway is finished by running it
again. The marks are the memory of how far it got.

### Nothing writes into a project of the old shape

Until a project is migrated, nothing writes into it. The map, the
checks and every command that writes say that the project has the
shape before the migration, point to `/migrate` and stop. A project
of the old shape is read, not written.

The way back from a migration that has been saved is always the
engine and every project together. The engine of the new release
refuses the old shape.

### What needs no migration

A file made from a template keeps none of the template's comments. It
keeps only one line that names its template:

```
<!-- Shape: templates/<name>.md -->
```

A change of a template's wording therefore changes no file of any
project. The templates and that line are listed on
[Templates](../reference/templates.md).

A file made before this rule may keep the comment it was born with.
Nothing reads that comment and no check reports it. What holds is the
template's wording alone. The owner of a project may have the old
comments replaced by the line, through the form `--comments` of the
migration, and nobody is made to. An immutable file keeps its
comment.

An open question may carry one mark saying what it blocks. A document
written before that mark existed may be brought to it the same way,
through the form `--blocker`, on its owner's word. The mark itself is
explained on [Open questions](open-questions.md).

Neither form has a mark of its own, and neither is a condition of any
write.

## Why

An upgrade of a few lines can be brought in by hand. A migration
rewrites files of every project, here and in every other clone. It
must come out the same everywhere, which a migration by hand cannot
promise. So every deterministic step is a script.

The migration is one large change and runs once. A clone that cannot
see its origin cannot know whether it is the one clone that should
run it. That is why the script refuses where the origin could not be
reached, and why everyone else pulls.

A project outside git is migrated the same, because being outside git
is a property of a project, not a defect.

Nothing writes into a project of the old shape because the engine
cannot write two shapes. The migration still stays the principal's
decision for each project.

A file names its template in one line instead of carrying the
template's comment, so that a rule a comment owns stands in one place
only.

## A worked example

A project `<slug>` was made before a release that changes the shape
of files. After the pull of the engine, the Action required lines say
to run the migration on every project, on one clone, and then save.

1. Before any change, the checks and the map read the project and say
   it has the shape before the migration. Nothing writes into it.
2. On the principal's word, `/migrate <slug>` starts with a dry run.
   It finds, for example, that the project file is missing, that the
   headers still carry dates, that the threads still stand in one
   threads file, that the file of git attributes is missing and that
   the ledger is still in git. It says what each missing step would
   change.
3. With the principal's yes, the steps run. The project file is made,
   the changing fields leave the headers, the threads file is cut into
   one file per thread, the attributes file is made and the ledger
   leaves git. Claude judges the guessed origin of each thread. Each
   step checks its mark.
4. The light check and the project check run on the result.
5. If something is wrong, `--undo` takes the run back. If not, the
   principal saves, and the project now has every mark of the new
   shape.
6. Every other clone of `<slug>` pulls the migrated project and does
   not run the migration again.

| Mark                                 | Before    | After     |
|--------------------------------------|-----------|-----------|
| The project file exists              | missing   | present   |
| No changing field in the headers     | missing   | present   |
| The folder of threads exists         | missing   | present   |
| The file of git attributes exists    | missing   | present   |
| The ledger is out of git             | missing   | present   |

## See also

- [Upgrade the engine](../use/upgrade-the-engine.md): the steps after a
  pull of the engine.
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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
