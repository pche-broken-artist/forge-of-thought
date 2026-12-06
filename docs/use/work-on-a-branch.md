---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 9e56107a896d4563
inputs:
  - scripts/forge-branch.py
  - .claude/skills/release/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/publish/SKILL.md
  - projects/forge/40-solution-design.md#SOL.0510
---

# Work on a branch

This page shows how to switch a repository to a git branch, or back to
`main`, with one script and without typing git. It is for anyone who
wants a branch of their own. Branches are voluntary: whoever does not
want one works on `main` and never meets this page.

## When to use it

- You want to work apart from `main` and keep the change on a branch.
- You want to know which branch a repository is on.
- You are on a branch and want to return to `main`, for instance
  because a release, a documentation run or a publish refuses to run
  anywhere else.

## The command

```
python scripts/forge-branch.py <slug> <branch>
```

The slug names the repository: a project's slug (its short directory
name) or the path of its directory. There is no form without a slug,
because switching every repository at once is never what anyone wants.

Three forms of the command exist:

- `python scripts/forge-branch.py <slug> <branch>` switches the
  repository to the branch and creates the branch when it does not
  exist yet.
- `python scripts/forge-branch.py <slug> main` switches it back to
  `main`.
- `python scripts/forge-branch.py <slug>` changes nothing. It reports
  the branch the repository is on and lists the branches it has.

The slug `forge` means the engine and the forge's own project cloned
beside it. Both are switched together, or not at all. For example,
`python scripts/forge-branch.py forge` reports the branch of each of
the two.

## What happens

1. The script reads the current branch of every repository the slug
   names. You should now see no error; a repository it cannot read stops
   the run with "Cannot read the current branch".
2. Where a branch is named, the script checks every repository for
   unsaved changes before it switches any of them. You should now see
   no message about unsaved changes; with `forge`, this check covers
   both repositories.
3. The script switches each repository. A branch that exists is
   switched to. A branch that does not exist is created from the
   current state and switched to. You should now see a line "switched
   to" or "created ... from ... and switched to it" for each
   repository, and "already on" for one that was there already.
4. Without a branch name, the script only prints. You should now see
   "on branch" for each repository and, where there is more than one,
   a line "branches:" with their names.

## What you have afterwards

- The repository (or, with `forge`, both repositories) stands on the
  branch you named.
- A new branch exists only on your machine. It reaches the remote with
  the first save made on it; see [Save your work](save-your-work.md).

## What stays with git

The script switches and reports, nothing more. Merging, deleting and
pushing branches stay with git:

- A merge into `main` is done by hand or by merge request. See
  [Persistence in git](../about/persistence-in-git.md) for why merging
  is left to git, and [Working together on one project](../about/working-together.md)
  for how a contributor's branch reaches the integrator.
- A release, a documentation run and a publish are made from `main`
  only. Release stops on any other branch, reports the branch the
  repository is on and names the way back, which is this script with
  `main`, after saving.

## If something goes wrong

- "<name> has unsaved changes (N file(s)). Save first, then switch."
  Unsaved changes stop a switch, so that nothing is carried across or
  lost. Save the repository (see [Save your work](save-your-work.md)),
  then run the command again. With `forge`, nothing is switched until
  both repositories are clean.
- "Project '<slug>' not found". The slug or the path names no
  directory.
- "'<slug>' is not a repository - nothing to switch." The project is
  not under git of its own.
- "Could not switch ... to '<branch>'" or "Could not create branch
  '<branch>' in ...". git refused; the script reports it and does
  nothing further.

## A worked example

You want to work on a project apart from `main`, then come back.

```
python scripts/forge-branch.py <slug>
python scripts/forge-branch.py <slug> <branch>
python scripts/forge-branch.py <slug> main
```

1. The first command prints "on branch main". You should now see that
   `main` is the branch you start from.
2. The second command creates `<branch>` from `main` and switches to
   it. You should now see "created <branch> from main and switched to
   it" and a grey line saying the branch reaches the remote with the
   first save made on it.
3. You work and save as usual. The first save on the branch sends it to
   the remote.
4. The third command switches back, once the work is saved. You should
   now see "switched to main".

## See also

- [Save your work](save-your-work.md): the save that carries a branch
  to the remote.
- [Persistence in git](../about/persistence-in-git.md): why merging is
  left to git.
- [Working together on one project](../about/working-together.md): how
  a contributor's branch reaches the integrator.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
