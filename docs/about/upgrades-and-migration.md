---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 023cbbeae341e0af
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

An upgrade is how an installation of Forge of Thought takes in a new
release of the engine, and a migration is how one project is brought
to a new shape of files when a release changes that shape. This page
explains both for whoever uses the forge, extends it or weighs it up:
what each is, how it runs, and why a change of shape is handled by
one command rather than by hand. The principal (the person whose
thinking is being forged, with final authority over every document)
decides every step on this page; Claude proposes and carries out.

## What it is

An upgrade is a pull of the engine: a fast-forward of its `main`
branch to the released line. Nothing more is needed to have the new
engine.

A project records no engine version. The checks measure a project
against the conventions the engine holds today, and they say what the
conventions changed. The release notes say what to do in their lines
headed "Action required". After a pull, the steps the user takes are
described in [Upgrade the engine](../use/upgrade-the-engine.md).

Artefacts do not expire with the conventions. An artefact (a document
of the chain, such as a brief or an intent) stays valid under the
conventions it was written to. A finished or dormant project that no
longer conforms is a fact to report. It is never a defect to chase.
Bringing a project to newer conventions is the principal's decision,
made project by project and never assumed.

## How it works

### An upgrade of a few lines

Most releases change conventions in small ways. The checks name what
changed in a project, the release notes say what to do, and Claude
brings the change in on the user's word.

### A release that changes the shape of files

A release that changes the shape of files comes with a migration.
The migration is one command, `/migrate`, described in
[Migrate a project](../use/migrate-a-project.md). Inside it, a script
does every deterministic step, and Claude handles what needs
judgement, such as the origin the script guesses for each thread (a
matter of a project set aside to be taken up later).

The script recognises the shape of a project as a set of marks, one
per step. It never reads an engine version in the project. The marks
of the present shape are these:

- the project file `project.md` exists;
- no header carries a field that changes with an operation;
- a `threads/` folder exists, or the project has no threads file;
- a `.gitattributes` file exists;
- `ledger.md` (the file that shows where a project stands, made at
  read time) is out of git.

Only the steps whose mark is missing run, and each step verifies its
own mark afterwards. A plain run is a dry run: it prints the marks
and, for every missing step, what it would change. With `--apply` it
performs the missing steps. It commits nothing, so `/save` follows.
Before the save, `--undo` takes the run back: what it changed is
restored, what it created is removed, and nothing it did not make is
touched. What the first migration made of the hand-kept ledger is
told in [The ledger, made from the records](the-ledger.md).

### Once per project, on one clone

A migration runs once per project, on one clone, on `main`. The
command refuses to apply when any of these holds for a project that
is a repository of its own:

- the working tree has unsaved changes to tracked files;
- the branch is behind or diverged from its origin;
- the origin could not be reached;
- the branch is not `main`.

Everyone else pulls the migrated project before working on. Whose
machine the clone is on makes no difference: every user of the engine
migrates his own projects. Why the engine leaves each project to
itself is explained in
[Projects and the engine](projects-and-the-engine.md).

A project outside git is migrated the same way. Being outside git is a
property of a project, not a defect. None of the refusals of git
applies to it. Its way back is the backup the user is told to take
before `--apply`, and `--undo` refuses there. A run that stops midway
is finished by running it again, because the marks remember which
steps are done.

### Until a project is migrated

Until a project is migrated, nothing writes into it. A project without
its project file is of the shape before the migration. The documentation
map, the checks and every writing command report that as a fact,
"shape before the migration, run `/migrate`", and stop. A check raises
it as one finding with that fix and raises nothing else of the new
shape against the project. The project is still read.

### What needs no migration

A file made from a template keeps of the template's comments only the
one line that names it, `<!-- Shape: templates/<name>.md -->`. The
comment that says how such a file is made and kept stays in the
template. A change of a template's wording therefore changes no file of
any project. The templates and that line are listed in
[Templates](../reference/templates.md).

A file made before this rule may keep the comment it was born with.
Nothing reads that comment, no check reports it, and only the
template's wording holds. The owner of a project may have such comments
replaced by the line through a further form of `/migrate` (described in
[Migrate a project](../use/migrate-a-project.md)), and nobody is made
to. An immutable file keeps its comment.

A document written before the one mark of blocking of an open question
may be brought to that mark the same way, through another further form
of `/migrate`. The mark itself is explained in
[Open questions](open-questions.md). Neither further form is a mark of
the shape, and neither is a condition of a write.

## Why

A change of shape rewrites files of every project, in the principal's
clone and in every colleague's. It must come out the same everywhere,
and a migration by hand cannot promise that. One script and one command
can, so the deterministic steps belong to the script.

A migration is one large change. It runs once, on one clone, and a
clone that cannot see its origin cannot know that it is the one. For
that reason the command refuses an unclean, behind or unreachable
repository.

Nothing writes into a project of the old shape because the engine
cannot write two shapes. The migration still stays the principal's
decision, project by project.

A file made from a template names its template in one line so that
whoever writes into it knows it has a shape and where that shape is
written. The rule a template's comment owns then stands in one place.

Why a project records no engine version is not recorded. The shape is
recognised by marks instead.

## A worked example

A project with the placeholder slug `example-project` was made under
an older engine. After a pull of the engine, the release notes say in
Action required to run `/migrate` on every project, on one clone, and
then save.

1. The user runs the dry run:
   `python scripts/forge-migrate.py example-project`. It prints the
   marks. Say the project file and `threads/` are missing and the
   other marks are present. For those two steps it prints what it
   would change.
2. The user takes a backup only if the project is outside git. Here it
   is a repository of its own, clean, on `main` and level with its
   origin, so `--apply` is allowed.
3. Through `/migrate example-project`, the script creates the project
   file and cuts the threads file into one file per thread. It prints
   the origin it guessed for each thread, and Claude judges those
   origins with the principal. The checks then run on the project.
4. If the result is wrong, `--undo` takes the run back. If it is
   right, `/save` commits it.
5. On every other clone, the project is pulled. Nobody migrates it a
   second time.

## See also

- [Upgrade the engine](../use/upgrade-the-engine.md): the steps after a pull of the engine.
- [Migrate a project](../use/migrate-a-project.md): running `/migrate`, and its two further forms.
- [Projects and the engine](projects-and-the-engine.md): why the engine does not know the projects.
- [The ledger, made from the records](the-ledger.md): what the first migration made of the hand-kept ledger.
- [Open questions](open-questions.md): the one mark of blocking.
- [Templates](../reference/templates.md): the templates and the line that names one in a file made from it.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
