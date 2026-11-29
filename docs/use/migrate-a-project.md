---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 6f3195dd69d07cd6
inputs:
  - .claude/skills/migrate/SKILL.md
  - scripts/forge-migrate.py
  - templates/project.md
---

# Migrate a project

This page is for the principal (the person whose thinking is forged) who
has upgraded the engine and now brings a project to the shape of files
the new release expects, with `/migrate`. The command is the door to
the script `scripts/forge-migrate.py`: the script does every
deterministic step, and Claude adds the judgement and runs nothing
without your word. It is part of an upgrade, described in
[Upgrade the engine](upgrade-the-engine.md).

## When to use it

Use it when a release has changed the shape of files and a command or
a check reports that your project is still of the older shape.

A migration runs once per project, on one clone, on `main`. Everyone
else who works on the project pulls the migrated project instead of
migrating it again. The reason a shape change comes with a migration,
and why it runs once, is given in
[Upgrades and migration](../about/upgrades-and-migration.md).

## The command

```
/migrate my-idea
```

The slug is optional: Claude infers the project from the context and
asks if it is ambiguous. The slug `forge` is the forge's own project, a
repository of its own beside the engine.

## What happens

1. Claude runs the dry run, `python scripts/forge-migrate.py my-idea`,
   and shows its print as it came. The print lists the marks of the
   shape, the steps that would run and what each would change. Nothing
   is changed.
   You should now see the marks, each ticked or empty, and the steps
   that would run. A project already in shape ends here, with the line
   "already in the shape of the first release - nothing to do".
2. Before the migration a tag is taken with
   `/save my-idea --tag <name>`. The tag is the way back once the
   migrated project has been saved. See [Save your work](save-your-work.md).
   You should now see the tag named in the save's report.
3. On your word, and only then, Claude runs
   `python scripts/forge-migrate.py my-idea --apply`. The script does
   these things:
   - The fields that change with a round leave the headers.
   - The project file is written.
   - What only the ledger knew becomes records and index fields. (The
     ledger is the file that holds the state of the project, made at
     read time from the documents.)
   - The hand-kept ledger is kept as an immutable archive, and the
     ledger leaves git.
   - The threads file is cut into one file per thread.
   - The `.gitattributes` file is written.

   A library takes fewer steps. The script commits nothing.
   You should now see the line "migrated", with the steps that ran and
   the note that nothing was committed and `/save` follows.
4. Claude walks through what the script printed, for your judgement.
   Above all this is the origin the script guessed for each thread it
   cut. The origins are judged as a walkthrough (a list worked one item
   at a time, each closed with a verdict) and are written into the
   thread files at the round's end. See
   [Walk through a list](walk-through-a-list.md). Text after the last
   thread that was not a thread goes where it belongs, and so do the
   waiting lines that had no ID.
   You should now see each guess put to you, and the thread files
   corrected where you said so.
5. Claude makes the ledger and proposes `/save my-idea`. The migrated
   shape reaches the remote by that save.
   You should now see the save proposed.

### The way back

Before the save, the way back is
`python scripts/forge-migrate.py my-idea --undo`. After the save, the
way back is the tag taken before the migration.

### A project outside git

A project outside git is migrated the same way, with none of git's
refusals. The dry run tells you to take a backup before `--apply`.
That backup is the way back, because `--undo` refuses there. A run that
stops midway is finished by running it again.

## The other two forms

Each of these is a step of its own, run on your word and never a
condition of a write. Each takes the same course: the dry run shown as
it came, then `--apply` on your word, then what the script printed
judged by you, then the ledger and `/save my-idea`.

### Comments of the templates

```
/migrate my-idea --comments
```

In every file made from a template that is not immutable, the
template's comment is replaced by the one line that names the
template. Closed threads, archives, research and sources are left as
they are. The apply form is `--comments --apply`. After it you judge
what the script printed: a recipe whose genre the file does not tell,
and a comment of a file's own that was left and counted. See
[Templates](../reference/templates.md) for the templates and for the
one line a file keeps.

### The mark of blocking

```
/migrate my-idea --blocker
```

An open question that says whether it blocks in the wording before is
brought to the one mark in its brackets, `blocker: yes` or
`blocker: no`. See [Open questions](../about/open-questions.md). The
apply form is `--blocker --apply`. After it the script prints the
items it left. Claude puts each to you with the wording it would
give it, and writes the wording on your word.

## What you have afterwards

- A project of the new shape, with its project file, records,
  one file per thread and its `.gitattributes`.
- The hand-kept ledger kept as an immutable archive, and a ledger
  that is no longer in git.
- Thread origins you have judged.
- Changes that exist on your clone only until the save reaches the
  remote.

## If something goes wrong

For a project that is a repository of its own, `--apply` refuses, and
changes nothing, in these cases:

- The working tree has unsaved changes to tracked files. Save first.
- The branch is behind or diverged from its origin. Pull first.
- The origin could not be reached. Mend the way to the origin first,
  because a clone that cannot see the origin cannot know it is the
  one clone the migration runs on.
- The branch is not `main`.

For every project, the script refuses when the instance file has no
`Author` line, because the records need the handle. Run `/setup`.

If the steps ran but a mark still fails, the script says so and names
`--undo`. If a project is outside git, `--undo` refuses and you finish
a stopped run by running it again.

The dry run also prints a yellow line, "`--apply` would refuse", when
a refusal would hold, so that you meet it before the apply.

## A worked example

You have upgraded the engine and your project `my-idea` is of the
older shape.

1. You type `/migrate my-idea`. Claude shows the dry run: the marks
   are mostly empty, and the steps would change the headers, write the
   project file, cut the threads file and write `.gitattributes`.
2. You say yes to the tag. Claude runs `/save my-idea --tag before-migration`.
3. You say yes to the migration. Claude runs the script with
   `--apply`, and it prints "migrated".
4. Claude lays out one table of the origins it guessed for the
   threads. You correct two, and they are written into the thread
   files at the round's end.
5. Claude makes the ledger and proposes `/save my-idea`. You accept,
   and the migrated shape reaches the remote.

## See also

- [Upgrade the engine](upgrade-the-engine.md): the upgrade a migration belongs to.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a shape change comes with a migration and why it runs once.
- [Save your work](save-your-work.md): the save that takes the tag before and carries the migrated shape to the remote after.
- [Walk through a list](walk-through-a-list.md): how the guessed thread origins are judged.
- [Templates](../reference/templates.md): the templates, and the one line a file made from a template keeps of its comments.
- [Open questions](../about/open-questions.md): the one mark of blocking an open question carries.
- [Scripts](../reference/scripts.md): `forge-migrate.py`, its forms and what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
