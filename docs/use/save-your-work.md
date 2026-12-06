---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 3bf59d7017708dd1
inputs:
  - .claude/skills/save/SKILL.md
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - projects/forge/40-solution-design.md#SOL.0530
  - .claude/skills/test/SKILL.md
---

# Save your work

`/save` commits what you have changed and pushes it to the remote, on
whatever branch is checked out, and then tells you how what GitHub ran
on the pushed commit ended. This page is for you, the principal (the
person whose thinking is forged), when a round of work is done and
should be safe in git. Terms of the forge are in the
[Glossary](../reference/glossary.md).

## When to use it

Use it at the end of a round, or whenever you want what you have so far
kept in git. It does not render and it does not release: for the
renders and a version made from `main`, use
[Release a version](release-a-version.md). The reason there are two
doors with two speeds is in [Persistence in git](../about/persistence-in-git.md).

## The command

```
/save [slug] [-m "message"] [-F file] [--tag name] [--quick]
```

Every part is optional. A line that can be typed as it stands:

```
/save <slug>
```

- `slug` names one repository. Left out, every repository with
  changes is saved. With two windows open, give the slug of the one
  you work in, so that the other is left alone.
- `forge` as the slug names the whole: the engine and, where it is
  cloned beside it, the forge's own project. See
  [Projects and the engine](../about/projects-and-the-engine.md).
- `-m "message"` is a commit message of your own, a subject alone.
- `-F <file>` is a commit message from a file, for one with a body.
- `--tag name` sets a tag; any name git accepts will do.
- `--quick` leaves the light check out and nothing else.

## What happens

1. Claude finds the scope. It reads the state of the engine and of each
   project, each repository with the branch it is on. A project that is
   not under git and has changes is named in the report and otherwise
   left alone.

   You should now see each repository in scope with its branch.

2. Claude runs the `light` check on every repository in scope and
   settles its report. A save never waits on a finding you have not
   asked to fix. Where the ledger (the state file built from the
   documents when it is read) cannot be built, or names files it could
   not read, the check reads what is there, the save goes on, and
   Claude says so aloud, because the save is what does not lose work.
   With `--quick` this step is left out.

   You should now see the check's report, or nothing if you gave
   `--quick`.

3. Claude drafts the commit message, unless you gave `-m`. It is in
   English, a subject and a body, drafted from the records the round
   added to the histories of the documents it touched. You confirm it
   word for word, or adjust it. What the subject and the body each hold
   is on [The commit message](../about/the-commit-message.md). Where
   more than one repository has changes, Claude drafts one message for
   each, or you save one slug at a time. With `forge`, one message
   serves both commits. A message with a body goes to the save script
   through `-F <file>`. The message the script makes from the file names
   is used only if you say so.

   You should now see a proposed subject and body to confirm.

4. A tag is set only on your word, by `--tag name` or by asking for one
   in words. A tag needs one repository, so a slug. With `forge` the tag
   goes on both repositories under one name. A tag that already exists
   is refused and nothing is changed. If you ask for a tag without
   naming it, Claude proposes a name and takes yours.

   You should now see the tag named in the script's output, if you
   asked for one.

5. Claude runs the save script. For each repository it stages
   everything, commits, and pushes. It prints the commit's file summary
   and the tag. No render is made.

   You should now see a line per repository such as "saved and pushed
   to" the origin.

6. After a push, Claude says how what GitHub ran on the pushed commit
   ended. It waits for this in the background through
   `python scripts/forge-ci.py <slug> --wait`, so the report of the save
   does not wait. Then it relays what the script printed:

   - Passing is one line.
   - A failed job is given with its workflow, its step and what says
     why. Nothing is fixed on the word of the save. The fix is offered
     as a round of its own.
   - A repository nothing ran on, or one whose runs could not be read,
     is said so.

   The reason this is read after every push is on
   [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

   You should now see one line on how the runs ended, or the failed job.

A save never runs the engine's tests.

## How the script meets the remote

- Where the remote's branch has moved on as well, so that the histories
  diverged, the script first integrates the remote changes by rebasing
  your commits onto them.
- A branch that is merely ahead is pushed as it stands. That includes a
  merge you made by hand among its commits, which keeps its shape; the
  reason is on [Working together on one project](../about/working-together.md).
- A clean repository that is ahead of its origin is pushed too, a
  branch with no upstream yet included.
- Without an origin, the commit stays local and the script says so.

## What you have afterwards

- Every repository in scope with changes has its commit, with your
  confirmed message.
- Each is pushed to its origin, unless it has none.
- A tag stands on the commit, and on the remote, where you asked for
  one.
- The result of what GitHub ran on the pushed commit has been said.

## If something goes wrong

- A rebase conflicts. The script leaves it standing, the commit made
  and nothing lost. It prints the files in conflict and the step that
  follows. The session (one run of Claude with you) goes on with the
  step of a conflict and saves again; see
  [Settle a conflict](settle-a-conflict.md).
- A rebase or a merge is already in progress in a repository. The
  script refuses before anything is staged, and the refusal names the
  step to finish first.
- Git resolves no identity for the host. Nothing is committed, and the
  script says so, naming `/setup` for the per-host identity.
- The pull with rebase fails and leaves no rebase to finish. The commit
  is made and nothing is lost. Check the network and the remote access,
  then save again.
- The push fails. Check the network and the remote access, then try
  again.
- A tag could not be pushed. The script names the tag so that you can
  push it later.
- A project has no repository of its own. A bare save skips it with a
  note, and a save by its slug is refused. The report relays the note.
- Both `-m` and `-F`, a missing message file or an empty one. The
  script refuses and changes nothing.
- `--tag` without a slug. The script refuses and asks for one, with
  `forge` for the engine.
- The status of the runs cannot be read, for lack of `gh`, a login, a
  network or an origin on GitHub. Claude says so in one line, and the
  save itself stands.

To see what is unsaved when you stop, see
[End a session](end-a-session.md).

## A worked example

You have finished a round on a project and want it saved.

```
/save <slug>
```

Claude reads the scope: the repository of `<slug>`, on branch `main`,
with changes. It runs the light check and reports no finding. It then
proposes this message:

```
record the review round of the intent and its decisions

The review of the intent found two open points; both are carried into
version 0.3 with their reasons. The decisions file notes the two
choices made, each against its alternative.

The round came from the principal's walkthrough of the findings.
```

You confirm it. Claude writes the body to a file and runs the save
script with it. The script prints the commit's subject and file
summary, then "saved and pushed to" the origin. Claude starts the wait
for GitHub in the background and tells you the save is done. When the
wait ends, it reports one line: the runs on the pushed commit passed.

## See also

- [The commit message](../about/the-commit-message.md): what the subject
  and the body of a commit hold, and why.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md):
  why the result of what GitHub ran is read after every push.
- [Release a version](release-a-version.md): the other door, from
  `main`, with the renders.
- [Settle a conflict](settle-a-conflict.md): what to do when the save
  stops on a conflict.
- [End a session](end-a-session.md): the end of a session, which names
  what is unsaved.
- [Persistence in git](../about/persistence-in-git.md): why there are
  two doors and two speeds.
- [Working together on one project](../about/working-together.md): why
  a merge made by hand is pushed as it stands.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  `forge` names the engine and the forge's own project beside it.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
