---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 78935bc0b14a01af
inputs:
  - .claude/skills/save/SKILL.md
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - projects/forge/40-solution-design.md#SOL.0530
  - .claude/skills/test/SKILL.md
---

# Save your work

`/save` is the command that commits what you have changed and pushes
it to the remote, on whatever branch is checked out, and then tells
you how what GitHub ran on the pushed commit ended. This page is for
you as the principal (the person whose thinking is forged) at the end
of a round of work, or whenever you want the work safe in git.

## When to use it

Use it when a round of work is done and you want it committed and
pushed. It makes no render. For a released version, with the renders,
from `main`, use [Release a version](release-a-version.md). The
reason there are two doors and two speeds is in
[Persistence in git](../about/persistence-in-git.md). At the end of a
session, [End a session](end-a-session.md) names what is still
unsaved.

## The command

```
/save [slug] [-m "message"] [-F file] [--tag name] [--quick]
```

One line you can type as it stands:

```
/save <slug> -F tmp/commit-message.txt
```

The arguments:

- `slug`: the one repository to save. Without it, every repository
  with changes is saved, so with two windows open the slug narrows the
  save to the one you work in. `forge` names the engine and, where it
  is cloned beside it, the forge's own project (see
  [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"`: your own message, a subject alone.
- `-F file`: a file holding your own message, a subject and, after a
  blank line, a body.
- `--tag name`: a tag on the commit, any name git accepts. It needs
  one repository, so a slug.
- `--quick`: leaves the check out and nothing else.

## What happens

1. Claude reads the scope from the status script. It lists the
   engine and each project separately, with the branch each is on. A
   project that is not under git and has changes is named in the
   report and otherwise left alone.

   You should now see each repository in scope with its branch.

2. Unless you gave `--quick`, Claude runs the `light` check on every
   repository in scope and settles its report through `/check`. A
   save never waits on a finding you have not asked to fix. Where the
   ledger script (the one that builds the state of a project from its
   documents) fails or names files it could not read, the check reads
   the ledger as it lies, the save goes on and says so aloud, because
   a save is what does not lose work.

   You should now see the check's report, or the note that the check
   was left out.

3. Unless you gave `-m` or `-F`, Claude drafts a commit message in
   English from the history records the round appended, and proposes
   it. You confirm it word for word. What the subject and the body of
   a message hold is in [The commit message](../about/the-commit-message.md).
   Where more than one repository has changes, Claude drafts one
   message for each, or you save one slug at a time. With `forge` the
   one message serves both commits. A message with a body is written
   to a file in the engine's `tmp/` and handed over through `-F`.

   You should now see the message proposed, waiting for your word.

4. A tag is set only on your word: `--tag` given, or asked for in
   words. When you ask for a tag without a name, Claude proposes one
   from the intent's version and takes your word or your own name.

   You should now see the tag named and confirmed, or no tag at all.

5. Claude runs the save script. It stages everything, commits, and
   pushes to the origin. The script prints the commit's file summary
   and the tag. Three cases of the push:
   - Where the remote's branch has moved on as well, so that the
     histories diverged, the script integrates the remote changes
     first by rebasing your commits onto them.
   - A branch that is merely ahead is pushed as it stands, so that a
     merge you made by hand keeps its merge commit. The reason is in
     [Working together on one project](../about/working-together.md).
   - A clean repository that is ahead of its origin is pushed too,
     and so is a branch with no upstream yet.

   Where the repository has no origin, the commit stays local and the
   script says so. Where git resolves no identity, nothing is
   committed and the script says so.

   You should now see "saved and pushed" for each repository, with the
   tag where you asked for one.

6. After the push Claude says how what GitHub ran on the pushed
   commit ended. It waits for the result in the background, through
   `python scripts/forge-ci.py <slug> --wait`, and goes on with the
   report of the save meanwhile. Why the result is read after every
   push is in
   [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

   You should now see one line where all passed. Where a job failed,
   you see its workflow, its step and what says why. Nothing is fixed
   unasked, and the fix is offered as a round of its own. A repository
   nothing ran on, and one whose runs could not be read, are said so.

A save never runs the engine's tests.

## What you have afterwards

- One commit for each repository that had changes, with the message
  you confirmed.
- The commit pushed to the origin, where there is one.
- The tag, where you asked for it, on the commit and pushed with it.
  With `forge` the same tag goes on both repositories.
- Claude's report of how the runs on GitHub ended.

## If something goes wrong

- A rebase that conflicts is left standing. The commit is made and
  nothing is lost. The script prints the files in conflict and the
  step that follows. The session (the one conversation you are in)
  goes on with the step of a conflict, then you save again. How that
  step runs is in [Settle a conflict](settle-a-conflict.md).
- A repository with a rebase or a merge already in progress is
  refused before anything is staged, so that conflict markers are
  never committed. The refusal names the step to finish first.
- A tag that already exists is refused, and nothing is changed.
- `-m` and `-F` together are refused. A message file that is missing
  or empty is refused, and nothing is changed.
- `--tag` without a slug is refused: name the slug, `forge` for the
  engine.
- Where git resolves no identity for a repository, nothing is
  committed there. The script points you to `/setup` for the per-host
  identity.
- A project directory with no repository is skipped with a note on a
  bare save and refused on a save by its slug.
- A push that fails is reported as a failure of the push. The commit
  is made, so check the network and the access to the remote, and
  save again.
- Where the result on GitHub cannot be read (no `gh`, no login, no
  network, an origin that is not on GitHub), Claude says so in one
  line, and the save stands.

## A worked example

You have finished a round on a project and want it saved with a
body. Claude proposes this message, and you confirm it:

```
add the audience to the pitch recipe

The recipe named no reader, so a render could not be judged against
anyone. It now carries the audience and the tone that follows from it.

The recipe moves from 0.3 to 0.4. The history records the change and
the reason.
```

Claude writes it to `tmp/commit-message.txt` and runs:

```
/save <slug> -F tmp/commit-message.txt
```

The script prints the subject, the files changed and, last, that the
project was saved and pushed. Claude then reports that the runs on
GitHub passed, in one line.

## See also

- [The commit message](../about/the-commit-message.md): what the
  subject and the body of a commit hold, and why.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md):
  why the result of what GitHub ran is read after every push.
- [Release a version](release-a-version.md): the other door, from
  `main`, with the renders.
- [Settle a conflict](settle-a-conflict.md): what to do when the save
  stops on a conflict.
- [End a session](end-a-session.md): the end of a session, which
  names what is unsaved.
- [Persistence in git](../about/persistence-in-git.md): why there are
  two doors and two speeds.
- [Working together on one project](../about/working-together.md):
  why a merge made by hand is pushed as it stands.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  `forge` names the engine and the forge's own project beside it.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
