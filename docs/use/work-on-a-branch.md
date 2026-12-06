---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 0254d8805e2dd268
inputs:
  - scripts/forge-branch.py
  - .claude/skills/release/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/publish/SKILL.md
  - projects/forge/40-solution-design.md#SOL.0510
---

# Work on a branch

This page shows how you switch a repository to a branch, or back to
`main`, without typing git, and it is for anyone who wants a branch of
their own. Branches are voluntary: whoever does not want one works on
`main` and never meets this. The terms of the forge are one line each
in the [Glossary](../reference/glossary.md).

## When to use it

- You want your work on a branch instead of on `main`.
- You want to go back to `main`.
- You want to know which branch a repository is on and which branches
  it has.

## The command

```
python scripts/forge-branch.py <slug> <branch>
```

The slug names the repository: the slug of a project, or `forge`. The
word `forge` means the engine and the forge's own project cloned beside
it, and the script switches both together. There is no form without a
slug, because switching every repository at once is never what anyone
wants.

With a branch name the script switches the repository to that branch,
and it creates the branch from the current state when the branch does
not exist yet. The name `main` switches back.

With the slug alone the script switches nothing:

```
python scripts/forge-branch.py forge
```

It reports the branch the repository is on and lists the branches the
repository has.

## What happens

1. The script reads the branch each repository is on.
   You should now see nothing yet, unless you gave no branch name. In
   that case you see one line per repository, `on branch <name>`, and
   the list of branches where there is more than one.
2. The script checks every repository for unsaved changes before it
   switches any. If one has unsaved changes, nothing is switched.
   You should now see no error. If you do, see "If something goes
   wrong".
3. The script switches each repository. An existing branch is switched
   to. A missing branch is created and switched to.
   You should now see `switched to <branch>`, or `created <branch> from
   <previous branch> and switched to it`. A repository already on the
   branch says `already on <branch>`.

## What you have afterwards

- The repository, or both repositories under `forge`, stand on the
  branch you named. The whole moves together or not at all.
- A new branch exists only on your machine. It reaches the remote with
  the first save made on it, as [Save your work](save-your-work.md)
  describes. The script prints this after it creates a branch.

## What stays with git

The script switches and reports, and does nothing else. Merging,
deleting and pushing branches stay with git. A merge into `main` is
done by hand or by merge request: [Persistence in
git](../about/persistence-in-git.md) gives the reason, and [Working
together on one project](../about/working-together.md) shows how a
contributor's branch reaches the integrator.

Some commands run from `main` only:

- a release
- a documentation run
- a publish

On another branch they stop. A release reports the branch the
repository is on and how to get back: save, then switch to `main` with
the command above.

## If something goes wrong

- **"<name> has unsaved changes (N file(s)). Save first, then
  switch."** Save your work first, with the save command of [Save your
  work](save-your-work.md), then run the switch again. Nothing is
  carried across and nothing is lost.
- **"Project '<slug>' not found."** The slug names no project on this
  machine. Check the slug.
- **"'<slug>' is not a repository - nothing to switch."** The project
  is not a repository of its own, so there is nothing to switch.
- **"Could not switch ... to '<branch>'"** or **"Could not create
  branch '<branch>' in ..."**: git refused the switch or the creation.
  The repository is left as it was.
- **"Cannot read the current branch of ..."**: git could not tell which
  branch the repository is on, and the script stops.

## A worked example

You are the principal (the person whose thinking is being forged) and
you want to work on a branch in one project.

1. Report where the project stands:

   ```
   python scripts/forge-branch.py <slug>
   ```

   You should now see `on branch main`.

2. Switch to a new branch:

   ```
   python scripts/forge-branch.py <slug> <branch>
   ```

   You should now see `created <branch> from main and switched to it`,
   and a line saying the branch reaches the remote with the first save
   made on it.

3. Work, and save as usual. The first save on the branch carries it to
   the remote.

4. To go back, save first, then:

   ```
   python scripts/forge-branch.py <slug> main
   ```

   You should now see `switched to main`.

## See also

- [Save your work](save-your-work.md): the save that carries a branch to the remote.
- [Persistence in git](../about/persistence-in-git.md): why merging is left to git.
- [Working together on one project](../about/working-together.md): how a contributor's branch reaches the integrator.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
