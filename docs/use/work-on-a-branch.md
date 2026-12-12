---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 7997d2e727fcde52
inputs:
  - scripts/forge-branch.py
  - scripts/forge-status.py
  - .claude/skills/release/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/publish/SKILL.md
  - projects/forge/40-solution-design.md#SOL.0510
---

# Work on a branch

This page shows how you switch a repository to a git branch, or back to `main`, without typing git. It is for anyone who wants a branch of their own for a stretch of work. Branches are voluntary: whoever does not want one works on `main` and never meets this page.

## When to use it

- You want to work on a line of change apart from `main`.
- You want to know which branch a repository is on and which branches it has.
- You want to go back to `main`, for example to make a release.

## The command

```
python scripts/forge-branch.py <slug> <branch>
```

`<slug>` names the repository: a project's slug, or the path of its directory. The word `forge` names the engine and the forge's own project cloned beside it. Both are switched together. There is no form without a slug, because switching every repository at once is never what anyone wants.

Three other forms are in use:

- `python scripts/forge-branch.py <slug> main` switches back to `main`.
- `python scripts/forge-branch.py <slug>` changes nothing. It reports the branch the repository is on and lists the branches it has.
- `python scripts/forge-branch.py forge` does the same for the engine and the forge's own project.

## What happens

1. The script reads the branch each repository is on.
   You should now see nothing yet, unless you gave no branch: then each repository is reported as `on branch ...`, with a line `branches: ...` where it has more than one.
2. With a branch named, the script checks every repository for unsaved changes before it switches any.
   You should now see no message; a repository with unsaved changes stops the whole switch (see below).
3. A branch that exists is switched to. A branch that does not exist is created from the state the repository is in and switched to.
   You should now see `switched to <branch>` or `created <branch> from <current branch> and switched to it` for each repository. A repository already on the branch says `already on <branch>`.
4. After a creation the script adds a line: the branch reaches the remote with the first save made on it.
   You should now see that line in grey under the creation message.

## What you have afterwards

- Each named repository is on the branch you gave.
- A new branch exists only on your machine. It reaches the remote (the shared copy of the repository) by the first save made on it. How a save works is on [Save your work](save-your-work.md).
- Nothing is carried across the switch and nothing is lost, because a switch happens only with every change saved.

## How far a branch is from main

Where a repository is on a branch other than `main`, the command

```
python scripts/forge-status.py --remote
```

adds a line `to main:` under it. The line says how many commits the branch has that the origin's `main` lacks, and how many commits `main` has that the branch lacks, as `ahead N, behind M`. That is what a merge into `main` will meet. Where the origin's `main` could not be read, the line says `could not be read` with git's reason. On `main` the line is left out.

## What stays with git

The script does two things: it switches and it reports. These stay with git:

- Merging a branch into `main`. It is done by hand or by merge request. The reason for leaving it to git is on [Persistence in git](../about/persistence-in-git.md), and how a contributor's branch reaches the integrator is on [Working together on one project](../about/working-together.md).
- Deleting a branch.
- Pushing a branch. A new branch reaches the remote by the first save made on it.

A release, a documentation run and a publish are made from `main` only. On any other branch they stop. Save, then switch back with `python scripts/forge-branch.py <slug> main`.

## If something goes wrong

- `<name> has unsaved changes (N file(s)). Save first (forge-save <slug>), then switch.` Unsaved changes stop a switch, in any repository of the set. Save first, as described on [Save your work](save-your-work.md), then switch again.
- `Project '<slug>' not found (<path> does not exist).` The slug names no project. Check it.
- `'<slug>' is not a repository - nothing to switch.` The project is not a git repository of its own.
- `Cannot read the current branch of <name>.` git did not give the branch of that repository.
- `Could not switch <name> to '<branch>'.` and `Could not create branch '<branch>' in <name>.` git refused the switch or the creation.

## A worked example

You want a branch for a stretch of work in one project.

```
python scripts/forge-branch.py <slug>
```

You should now see `on branch main`.

```
python scripts/forge-branch.py <slug> <branch>
```

You should now see `created <branch> from main and switched to it`, and the line saying the branch reaches the remote with the first save.

You work and save. The first save carries `<branch>` to the remote. To go back:

```
python scripts/forge-branch.py <slug> main
```

You should now see `switched to main`. A release, a documentation run or a publish can be made from here.

## See also

- [Save your work](save-your-work.md): the save that carries a branch to the remote.
- [Persistence in git](../about/persistence-in-git.md): why merging is left to git.
- [Working together on one project](../about/working-together.md): how a contributor's branch reaches the integrator.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
