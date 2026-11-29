---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 9a97c006ad04ad3c
inputs:
  - scripts/forge-branch.py
  - .claude/skills/release/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/publish/SKILL.md
  - projects/forge/40-solution-design.md#SOL.0510
---

# Work on a branch

This page shows how to switch a repository of the forge to a branch,
or back to `main`, with one script and without typing git. It is for
anyone who wants a branch of their own. Whoever does not want one
works on `main` and never meets the script.

## When to use it

Use it when you want to work apart from `main` and keep what you do
there until it is merged. Branches are voluntary: nothing in the forge
needs one.

Use it also to learn which branch a repository is on and which
branches it has.

## The command

```
python scripts/forge-branch.py <slug> <branch>
```

The first argument names the repository. It is the slug of a project,
or the word `forge`. The word `forge` means the engine and the forge's
own project, cloned beside it. The two are switched together. There is
no form without a slug, because switching every repository at once is
never what anyone wants.

The second argument is the branch.

- A branch that exists: the repository is switched to it.
- A branch that does not exist: it is created from the state the
  repository is in, and the repository is switched to it.
- `main`: the repository is switched back to `main`.

With the slug alone, the script changes nothing. It reports the branch
the repository is on and lists the branches it has.

```
python scripts/forge-branch.py forge
```

## What happens

1. The script reads the branch each repository is on.

   You should now see, when you gave no branch, a line per repository
   with `on branch` and its name, and a list of branches where there is
   more than one. That is the end of the run.

2. With a branch given, the script checks every repository for unsaved
   changes before it switches any. For `forge` this means both
   repositories are checked first.

   You should now see no message. If a repository has unsaved changes,
   the script stops here (see below) and nothing is switched.

3. The script switches each repository, or creates the branch there.

   You should now see a line per repository: `switched to` the branch,
   `created` the branch from the one it was on and switched to it, or
   `already on` the branch where nothing was to be done.

## What you have afterwards

Every repository named is on the branch. With `forge`, the engine and
the forge's own project are on it together, or neither is: a refusal
before the switch leaves both where they were.

A new branch exists only on your machine. It reaches the remote with
the first save made on it ([Save your work](save-your-work.md)).

## What stays with git

The script switches and reports, and does nothing else. Merging a
branch, deleting it and pushing it stay with git. A merge into `main`
is done by hand or by merge request. How a contributor's branch
reaches the integrator is told in
[Working together on one project](../about/working-together.md), and
why merging is left to git in
[Persistence in git](../about/persistence-in-git.md).

Three commands are made from `main` only, and refuse on any other
branch:

- a release, which stops and says how to get back to `main`;
- a documentation run;
- a publish.

Save, switch to `main` with the script, and run them from there.

## If something goes wrong

- `<name> has unsaved changes (<n> file(s)). Save first, then switch.`
  Unsaved changes stop a switch, so that nothing is carried across or
  lost. Save first ([Save your work](save-your-work.md)), then run the
  script again. Nothing was switched, in any repository.
- `Project '<slug>' not found`: the slug names no project. Check it.
- `'<slug>' is not a repository - nothing to switch.`: the project is
  not a git repository of its own, so there is nothing to switch.
- `Cannot read the current branch of <name>.`, `Could not switch <name>
  to '<branch>'.` or `Could not create branch '<branch>' in <name>.`:
  git refused the step. The script reports it and goes no further.

## A worked example

You want to work on the engine apart from `main`, and later come back.

```
python scripts/forge-branch.py forge <branch>
```

You should now see, for the engine and for the forge's own project, a
line that the branch was created from `main` and switched to, and a
note that the branch reaches the remote with the first save made on it.

Work, then save. The save carries the branch to the remote. Before you
switch back, the script wants nothing unsaved:

```
python scripts/forge-branch.py forge main
```

You should now see a line per repository that it switched to `main`.

## See also

- [Save your work](save-your-work.md): the save that carries a branch to the remote.
- [Persistence in git](../about/persistence-in-git.md): why merging is left to git.
- [Working together on one project](../about/working-together.md): how a contributor's branch reaches the integrator.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
