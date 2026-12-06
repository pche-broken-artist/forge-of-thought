---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 66cd31b0bbe74a65
inputs:
  - .claude/skills/migrate/SKILL.md
  - scripts/forge-migrate.py
  - templates/project.md
---

# Migrate a project

This page shows how you bring a project to the shape of files a new release expects, with `/migrate`. It is for you, the principal (the person whose thinking is forged), when an upgrade of the engine has changed the shape of files. It belongs to the upgrade described in [Upgrade the engine](upgrade-the-engine.md).

## When to use it

Use it when a release changed the shape of files and your project still has the old one. A project without its project file is of the old shape, and `/migrate` is the one remedy.

A migration runs once per project, on one clone, on `main`. Everyone else pulls the migrated project. Why a shape change comes with a migration, and why it runs once, is explained in [Upgrades and migration](../about/upgrades-and-migration.md).

## The command

```
/migrate my-idea
```

`my-idea` is a placeholder for your project's slug. The slug `forge` is the forge's own project, a repository of its own beside the engine. Without a slug Claude infers the project from the context and asks where it is ambiguous.

Two further forms are steps of their own. They run on your word and are never a condition of a write:

```
/migrate my-idea --comments
/migrate my-idea --blocker
```

## What happens

1. Claude runs the dry run, `python scripts/forge-migrate.py my-idea`, and shows its print as it came. The print holds the marks of the shape, the steps that would run and what each would change. A project already in shape ends here.

   You should now see the marks listed and, for each missing one, what it would change, closed by a line saying nothing changed.

2. A tag is taken before the migration, with `/save my-idea --tag <name>`. The tag is the way back once the migrated project is saved. See [Save your work](save-your-work.md).

   You should now see the tag taken.

3. On your word, and only then, the script runs with `--apply`. It does these things:

   - The fields that change with a round leave the headers.
   - The project file is written.
   - What only the ledger knew becomes records and index fields. The ledger is the file that holds the state of the project, made at read time.
   - The hand-kept ledger is kept as an immutable archive, and the ledger leaves git.
   - The threads file is cut into one file per thread.
   - The `.gitattributes` file is written.

   A library takes fewer steps. The script commits nothing.

   You should now see a closing line that names the steps run and says nothing is committed.

4. Claude walks you through what the script printed, for your judgement. Above all this is the origin the script guessed for each thread. It is a walkthrough (one item at a time, each closed by your verdict), written into the thread files at the round's end. See [Walk through a list](walk-through-a-list.md). Text that was not a thread goes where it belongs.

   You should now see the origins corrected in the thread files.

5. Claude makes the ledger, `python scripts/forge-ledger.py my-idea`, and proposes `/save my-idea`. The migrated shape reaches the remote by that save.

   You should now see the save proposed.

## The step for the comments

`/migrate my-idea --comments` replaces the template's comment with the one line that names the template. It does so in every file made from a template that is not immutable. Closed threads, archives, research and sources are left as they are. See [Templates](../reference/templates.md).

The course is the same:

1. The dry run is shown as it came.
2. `--comments --apply` runs on your word.
3. What the script printed is judged by you: a recipe whose genre the file does not tell, and a comment of a file's own that was left and counted.
4. The ledger is made and `/save my-idea` follows.

## The step for the blocking mark

`/migrate my-idea --blocker` brings an open question that says whether it blocks, in the wording before, to the one mark in its brackets: `blocker: yes` or `blocker: no`. See [Open questions](../about/open-questions.md).

The course is the same:

1. The dry run is shown as it came.
2. `--blocker --apply` runs on your word.
3. The items the script printed and left are put to you one by one, each with the wording Claude would give it, and written on your word.
4. The ledger is made and `/save my-idea` follows.

## What you have afterwards

- A project in the new shape, changed in the working tree and not yet committed.
- The hand-kept ledger as an archive.
- The threads as one file each.
- A tag that is the way back after the save.

## The way back

- Before the save: `python scripts/forge-migrate.py my-idea --undo`.
- After the save: the tag taken before the migration.

## A project outside git

A project outside git is migrated the same way, with none of git's refusals. You take a backup before `--apply`, as the dry run tells you. That backup is its way back, and `--undo` refuses there. A run that stops midway is finished by running it again.

## If something goes wrong

`--apply` refuses, and changes nothing, in these cases.

For a project that is a repository of its own:

- The working tree has unsaved changes to tracked files: save first.
- The branch is behind or diverged from its origin: pull first.
- The origin could not be reached: mend the way to the origin first.
- The branch is any but `main`.

For every project:

- The instance file has no `Author` line: run `/setup`, because the records need the handle.

If the steps ran but a mark still fails, the script says which and names the `--undo` that takes the run back.

For the forms and what the script needs, see [Scripts](../reference/scripts.md). For any term of this page, see [Glossary](../reference/glossary.md).

## A worked example

You have a project `my-idea` made before the release.

1. You type `/migrate my-idea`. Claude shows the dry run: the marks, with the project file missing, and the steps that would run.
2. Claude takes the tag with `/save my-idea --tag before-migration`.
3. You say to go on. Claude runs `python scripts/forge-migrate.py my-idea --apply`. The script prints the origin it guessed for each thread it cut, and the text after the last thread that was not a thread.
4. Claude puts the origins to you as a walkthrough. You correct two. At the round's end Claude writes them into the thread files and puts the stray text where it belongs.
5. Claude makes the ledger and proposes `/save my-idea`. You accept, and the migrated project reaches the remote.

## See also

- [Upgrade the engine](upgrade-the-engine.md): the upgrade a migration belongs to.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a shape change comes with a migration and why it runs once.
- [Save your work](save-your-work.md): the save that takes the tag before and carries the migrated shape to the remote after.
- [Walk through a list](walk-through-a-list.md): how the guessed thread origins are judged.
- [Templates](../reference/templates.md): the templates, and the one line a file made from a template keeps of its comments.
- [Open questions](../about/open-questions.md): the one mark of blocking an open question carries.
- [Scripts](../reference/scripts.md): `forge-migrate.py`, its forms and what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
