---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: fe2167fe880299d9
inputs:
  - .claude/skills/pull/SKILL.md
  - .claude/skills/migrate/SKILL.md
  - projects/forge/10-intent.md#POS.0940
  - projects/forge/10-intent.md#POS.0820
  - projects/forge/recipes/release-notes.md#Instructions
---

# Upgrade the engine

Upgrading the engine is the job that follows a pull of a new version
of the engine: you read what the new releases ask of you and bring
your projects to the current conventions, one project at a time.
This page is for anyone who keeps projects on an instance of the
forge (one installation of it) and has just pulled the engine. You
are the principal here, the person whose thinking is forged and who
decides every change.

## When to use it

Use it right after a pull of the engine has brought new releases.
The pull itself is described on
[Pull from the remote](pull-from-the-remote.md).

A project records no engine version. The pull of the engine does not
touch your projects. Each project is measured against the current
conventions by the checks, which is how you learn what a new release
means for it.

## What you do

```
/pull
```

After the pull, the steps below run on your word, project by project.

## What happens

1. **Read the Action required lines.** After a pull of the engine,
   Claude reads `RELEASE-NOTES.md` and shows the Action required
   lines of every release the pull crossed. In every section of the
   release notes, Action required stands first among the groups. It
   carries the Action of a record word for word.
   You should now see the Action required lines of each release
   between your old engine and the new one.
2. **Check each project.** Claude offers two checks on each project
   you keep and runs them only on your word:

   ```
   /check light my-project
   /check project my-project
   ```

   They measure the project against the current conventions and say
   what the conventions changed. Running a check and settling its
   findings is described on [Check conformance](check-conformance.md).
   You should now see, for each project, what does not match the
   current conventions.
3. **Bring the project current.** Where an Action required line
   asks for a change of a few lines, Claude makes it on your word.
   You should now see the project matching the current conventions
   when the checks run again.
4. **Migrate where the shape of files changed.** Where an Action
   required line names a migration, Claude offers `/migrate
   my-project` for each project you keep that is still of the shape
   before the migration. The migration runs once per project, on one
   clone, on `main`. It starts with a dry run that shows what would
   change, and changes the files only on your word. It ends with
   Claude proposing `/save my-project`, and the migrated shape
   reaches the remote by that save. Everyone else who works on the
   project pulls the migrated project instead of migrating it again.
   The migration is described in full on
   [Migrate a project](migrate-a-project.md).
   You should now see the project saved in its new shape.

## What you have afterwards

Each project you brought current matches the conventions of the
engine you pulled.

A project you leave as it is stays valid under the conventions it
was written to. Its nonconformance is a fact the checks report, not
a defect you must chase. One exception holds: a project of the old
shape of files is read and not written until it is migrated. Why
projects carry no engine version and when a release comes with a
migration is explained on
[Upgrades and migration](../about/upgrades-and-migration.md).

## If something goes wrong

- **A repository has unsaved changes or a diverged history.** The
  pull stops there and pulls nothing from it. The offer is `/save`
  first, or a merge by hand or by `/save`.
- **The origin of a repository could not be reached.** The pull
  stops for that repository with git's reason. The offer is to mend
  git's way to the origin and look again; the other repositories go
  on.
- **The dry run of `/migrate` says the project is already in
  shape.** The migration ends there; nothing needs doing.
- **Something is wrong after a migration.** The way back is given in
  the header of `scripts/forge-migrate.py`.

## A worked example

You pull the engine and Claude shows the Action required lines of
the releases crossed. One of them names a migration.

1. You say yes to the checks on your project `my-project`. Claude
   runs `/check light my-project` and `/check project my-project`
   and reports two places where the project lags the conventions.
2. On your word, Claude brings those two places current.
3. Because the project is of the shape before the migration, Claude
   offers `/migrate my-project`. On your one clone, on `main`, it
   shows the dry run; on your word it migrates the project.
4. Claude proposes `/save my-project`. You accept, and the migrated
   project reaches the remote.
5. A colleague who works on `my-project` pulls it and has the
   migrated shape without migrating.

## See also

- [Pull from the remote](pull-from-the-remote.md): the pull itself.
- [Check conformance](check-conformance.md): running a check and
  settling its findings.
- [Migrate a project](migrate-a-project.md): the migration of a
  project to a new shape of files.
- [Upgrades and migration](../about/upgrades-and-migration.md): why
  a project records no engine version and when a migration comes
  with a release.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
