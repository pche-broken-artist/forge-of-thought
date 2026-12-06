---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: b5767bf1a4775791
inputs:
  - scripts/forge-branch.py
  - scripts/forge-status.py
  - .claude/skills/release/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/publish/SKILL.md
  - projects/forge/40-solution-design.md#SOL.0510
---

# Work on a branch

This page shows how you switch a repository to a branch, or back to `main`, without typing git. It is for anyone who wants a branch: branches are voluntary, and whoever does not want one works on `main` and never meets this.

## When to use it

Use it when you want your work on a line of its own, apart from `main`. Use it again to go back to `main`, or to see which branch a repository is on and which branches it has.

## The command

```
python scripts/forge-branch.py <slug> <branch>
```

The slug names the repository: a project's slug, or `forge`. `forge` means the engine and the forge's own project cloned beside it, switched together. There is no form without a slug, because switching every repository at once is never wanted.

Two other forms:

- `python scripts/forge-branch.py <slug> main` switches the repository back to `main`.
- `python scripts/forge-branch.py <slug>` switches nothing: it reports the branch and lists the branches the repository has.

## What happens

1. The script reads the branch each named repository is on.
   You should now see, when you gave no branch, a line "on branch ..." for each repository and a line "branches: ..." where there is more than one.
2. Where you gave a branch, the script checks every repository for unsaved changes before it switches any. With `forge`, either both are switched or none is.
   You should now see no message about unsaved changes.
3. A branch that exists is switched to. A branch that does not exist is created from the current state and switched to.
   You should now see "switched to ..." or "created ... from ... and switched to it", and where it was already the current branch, "already on ...".

## What you have afterwards

The repository stands on the branch you named. A new branch exists only on your machine. It reaches the remote by the first save made on it, and the script says so when it creates the branch. The save is described in [Save your work](save-your-work.md).

## Where the branch stands to main

Where a repository is on a branch other than `main`, `python scripts/forge-status.py --remote` adds a line `to main:` under it. The line gives two numbers:

- how many commits the branch has that the origin's `main` lacks;
- how many commits `main` has that the branch lacks.

These are what a merge into `main` will meet. Where the origin's `main` could not be reached, the line says it could not be read and gives git's reason. On `main` the line is left out.

## What stays with git

The script switches and reports. Merging, deleting and pushing branches stay with git. A merge into `main` is done by hand or by merge request, and why merging is left to git is explained in [Persistence in git](../about/persistence-in-git.md). How a contributor's branch reaches the integrator is explained in [Working together on one project](../about/working-together.md).

A release, a documentation run and a publish are made from `main` only. Switch back to `main` after saving, before you start one.

## If something goes wrong

- "... has unsaved changes (N file(s)). Save first, then switch." Unsaved changes stop a switch. Save, then run the command again, so that nothing is carried across or lost.
- "Project '<slug>' not found" means the slug names no project. Check the slug.
- "'<slug>' is not a repository - nothing to switch." means the project is not a repository of its own, so it has no branches.
- "Could not switch ..." or "Could not create branch ..." means git refused the switch. The message names the repository.
- A release, a documentation run or a publish that stops because you are on another branch: switch back to `main` after saving.

## A worked example

You want a branch `<branch>` in the project `<slug>`.

```
python scripts/forge-branch.py <slug>
python scripts/forge-branch.py <slug> <branch>
python scripts/forge-save.py <slug>
python scripts/forge-branch.py <slug> main
```

1. The first line reports "on branch main". You should now see the branch the project is on.
2. The second creates `<branch>` from `main` and switches to it. You should now see "created <branch> from main and switched to it".
3. The third is your save on the branch (the arguments of the save are those of [Save your work](save-your-work.md)). It carries the new branch to the remote.
4. The fourth switches back to `main`. You should now see "switched to main".

## See also

- [Save your work](save-your-work.md): the save that carries a branch to the remote.
- [Persistence in git](../about/persistence-in-git.md): why merging is left to git.
- [Working together on one project](../about/working-together.md): how a contributor's branch reaches the integrator.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
