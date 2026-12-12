---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 17e425bc7f0a2f7c
inputs:
  - .claude/skills/pull/SKILL.md
  - .claude/skills/migrate/SKILL.md
  - projects/forge/10-intent.md#POS.0940
  - projects/forge/10-intent.md#POS.0820
  - projects/forge/recipes/release-notes.md#Instructions
---

# Upgrade the engine

Upgrading the engine is the job that follows a pull of the engine:
you read what the new releases ask of you and bring each of your
projects to the current conventions. This page is for the principal
(the person whose thinking is forged, who decides on everything
written) who has just pulled a new version of the engine and keeps
one or more projects beside it. Any term of the forge used here is
explained in one line in the [Glossary](../reference/glossary.md).

## When to use it

Use it right after `/pull` has brought the engine forward.
The pull itself is described in
[Pull from the remote](pull-from-the-remote.md).

A pull of the engine does not touch your projects. A project records
no engine version, so nothing in it changes until you act. Why it is
so, and when a release comes with a migration, is explained in
[Upgrades and migration](../about/upgrades-and-migration.md).

## The command

After the pull, for each project you keep, with your project's slug
in place of `my-project`:

```
/check light my-project
```

## What happens

1. **Read the Action required lines.** After a pull of the engine,
   `/pull` reads the release notes and shows the Action required
   lines of every release the pull crossed. Action required stands
   first in every section of the release notes. Each of its lines
   carries the Action of a record word for word: it says what you
   are to do.
   You should now see the Action required lines of the releases
   crossed, and an offer of the two checks for each project you keep.

2. **Measure each project.** Project by project, run
   `/check light <slug>` and `/check project <slug>`. `/pull` offers
   them and runs them only on your word. They measure the project
   against the current conventions and say what the conventions
   changed for it. How a check runs and how its findings (a
   reviewer's results) are settled is described in
   [Check conformance](check-conformance.md).
   You should now see the findings of both checks for the project.

3. **Bring the project current.** Where the upgrade asks for a few
   lines, Claude brings the project to the current conventions on
   your word.
   You should now see the project conforming where the checks found
   it did not.

4. **Migrate where the shape of files changed.** Where a release
   changed the shape of files, its Action required line says so, and
   `/pull` offers `/migrate <slug>` for each project you keep that is
   of the old shape. Each such project is migrated once:
   - on one clone only;
   - on `main`;
   - then saved with `/save <slug>`, which `/migrate` proposes at its
     end.

   The migrated shape reaches the remote by that save. Everyone else
   who works on the project pulls the migrated project and does not
   migrate it again. The migration itself, its dry run and what you
   judge in it, is described in [Migrate a project](migrate-a-project.md).
   You should now see the project in the new shape and saved.

## What you have afterwards

The engine at its new version, and each project you worked brought to
its current conventions, migrated where a release changed the shape
of files.

A project you leave as it is stays valid under the conventions it was
written to. Its nonconformance is a fact the checks report, not a
defect to chase. One exception holds for a project of the old shape
after a release that changed the shape of files: Claude reads it but
does not write into it until you migrate it. Whether and when a
project is brought current is your decision, project by project.

## If something goes wrong

- **A repository has unsaved changes or a diverged history.** `/pull`
  stops on it and pulls nothing from it. It offers `/save` first, or a
  merge by hand or by `/save`.
- **The origin could not be reached.** `/pull` stops on that
  repository, gives git's reason, and offers to mend git's way to the
  origin and look again. The other repositories go on.
- **`/migrate` finds the project already in shape.** Its dry run ends
  there, and there is nothing to migrate.
- **Something is wrong after a migration.** The way back is given by
  the migration script, `scripts/forge-migrate.py`, as its header
  says. See [Migrate a project](migrate-a-project.md).

## A worked example

You keep two projects, `project-a` and `project-b`, and run `/pull`.
The engine moves forward by two releases.

1. `/pull` shows the Action required lines of both releases. One line
   says that the shape of files changed and a migration is needed.
2. You accept the checks. `/check light project-a` and
   `/check project project-a` report two findings, and Claude fixes
   them on your word. You do the same for `project-b`.
3. `/pull` offers `/migrate project-a` and `/migrate project-b`, since
   both are of the old shape. You migrate `project-a` now, on `main`,
   on your one clone, and save it with `/save project-a`.
4. You leave `project-b` for later. Claude still reads it but writes
   nothing into it until you migrate it.
5. A colleague who works on `project-a` pulls it and gets the migrated
   shape without running `/migrate`.

## See also

- [Pull from the remote](pull-from-the-remote.md): the pull itself.
- [Check conformance](check-conformance.md): running a check and
  settling its findings.
- [Migrate a project](migrate-a-project.md): the migration of a
  project to a new shape of files.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a
  project records no engine version and when a migration comes with a
  release.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
