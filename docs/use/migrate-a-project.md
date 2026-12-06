---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 9ee44164bbbeebfc
inputs:
  - .claude/skills/migrate/SKILL.md
  - scripts/forge-migrate.py
  - templates/project.md
---

# Migrate a project

This page shows how you bring a project to the shape of files a new release expects, with `/migrate`. It is for the principal (whoever's thinking is being forged) who has upgraded the engine and now has a project in the older shape. The upgrade itself is described in [Upgrade the engine](upgrade-the-engine.md).

## When to use it

Use it when a release changed the shape of files and a project is still in the older one. The slug `forge` is the forge's own project, a repository of its own beside the engine.

A migration runs once per project, on one clone, on `main`. Everyone else pulls the migrated project. Why a shape change comes with a migration and why it runs once is explained in [Upgrades and migration](../about/upgrades-and-migration.md).

## The command

```
/migrate my-idea
```

Two further forms are steps of their own. Each runs on your word and is never a condition of a write.

```
/migrate my-idea --comments
/migrate my-idea --blocker
```

## What happens

1. Claude runs the dry run, `python scripts/forge-migrate.py <slug>`, and shows its print as it came. The print lists the marks of the shape, the steps that would run and what each would change. You should now see the marks, each checked or open. A project already in shape ends here, and the print says there is nothing to do.
2. Before the migration you take a tag with `/save <slug> --tag <name>` (see [Save your work](save-your-work.md)). The tag is the way back once the migrated project is saved. You should now see the tag named in the save's report.
3. On your word, and only then, the script runs with `--apply`. It commits nothing. These changes are made:
   - The fields that change with a round leave the headers.
   - The project file is written.
   - What only the ledger knew becomes records and index fields. The ledger is the file that states the current state of a project, made when it is read.
   - The hand-kept ledger is kept as an immutable archive, and the ledger leaves git.
   - The threads file is cut into one file per thread.
   - The `.gitattributes` file is written.

   A library takes fewer steps. You should now see the line that the project is migrated and that nothing is committed.
4. Claude goes through what the script printed, for your judgement. Above all it puts the origin the script guessed for each thread. This is a walkthrough (a list worked one item per message, see [Walk through a list](walk-through-a-list.md)). The verdicts are written into the thread files at the round's end. Text that was not a thread goes where it belongs. You should now see each guessed origin confirmed or corrected.
5. Claude makes the ledger and proposes `/save <slug>`. The migrated shape reaches the remote by that save. You should now see the saved project.

## The comments form

`/migrate <slug> --comments` replaces, in every file made from a template that is not immutable, the template's comment by the one line that names the template. Closed threads, archives, research and sources are left as they are. The templates and that one line are described in [Templates](../reference/templates.md).

The course is the same:

1. Claude shows the dry run as it came.
2. On your word it runs `--comments --apply`.
3. You judge what the script printed.
4. Claude makes the ledger and proposes `/save <slug>`.

## The blocker form

`/migrate <slug> --blocker` brings an open question that says whether it blocks, in the wording before, to the one mark in its brackets: `blocker: yes` or `blocker: no`. The mark is described in [Open questions](../about/open-questions.md).

The course:

1. Claude shows the dry run as it came.
2. On your word it runs `--blocker --apply`.
3. The script prints the items it left. Claude puts each to you with the wording it would give it, and writes it on your word.
4. Claude makes the ledger and proposes `/save <slug>`.

## What you have afterwards

- The project in the shape the release expects, saved and on the remote after the save.
- One file per thread, each with its origin judged.
- The hand-kept ledger as an archive.
- The tag taken before the migration.

## The way back

Before the save, run `python scripts/forge-migrate.py <slug> --undo`. After the save, the way back is the tag taken before the migration.

## A project outside git

A project outside git is migrated the same way, with none of git's refusals. Before `--apply` you take a backup, as the dry run tells you. That backup is its way back: `--undo` refuses there. A run that stops midway is finished by running it again.

## If something goes wrong

The script refuses `--apply` and changes nothing in these cases, for a project that is a repository of its own:

- There are unsaved changes to tracked files. Save first.
- The branch is behind or diverged from its origin. Pull first.
- The origin could not be reached. Mend the way to the origin first.
- The branch is not `main`.

For every project, it also refuses when the instance file has no `Author` line. Run `/setup`, because the records need the handle.

If the steps ran but a mark still fails, the script says which and names the `--undo` command.

The script's forms and what it needs are listed in [Scripts](../reference/scripts.md).

## A worked example

A project `my-idea` was made before the release.

1. You type `/migrate my-idea`. Claude runs the dry run and shows the print: the project file is missing, the threads are still in one file, the ledger is still in git. It says three steps would run.
2. You answer `/save my-idea --tag before-migration`. The tag is taken.
3. You tell Claude to go on. It runs `python scripts/forge-migrate.py my-idea --apply`. The print ends with the migrated line and "nothing committed".
4. Claude shows a table of the threads with the origin it guessed for each. You correct one. Claude writes the verdicts into the thread files.
5. Claude makes the ledger and proposes `/save my-idea`. You accept, and the migrated shape reaches the remote.

## See also

- [Upgrade the engine](upgrade-the-engine.md): the upgrade a migration belongs to.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a shape change comes with a migration and why it runs once.
- [Save your work](save-your-work.md): the save that takes the tag before and carries the migrated shape to the remote after.
- [Walk through a list](walk-through-a-list.md): how the guessed thread origins are judged.
- [Templates](../reference/templates.md): the templates, and the one line a file made from a template keeps of its comments.
- [Open questions](../about/open-questions.md): the one mark of blocking an open question carries.
- [Scripts](../reference/scripts.md): `forge-migrate.py`, its forms and what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
