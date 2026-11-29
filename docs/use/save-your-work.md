---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 22ec332a425e6d8e
inputs:
  - .claude/skills/save/SKILL.md
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - projects/forge/40-solution-design.md#SOL.0530
  - .claude/skills/test/SKILL.md
---

# Save your work

`/save` is the command that checks your work lightly, commits it to git, pushes it and then tells you how what GitHub ran on the pushed commit ended. This page is for you, the principal (the person whose thinking is being forged), when a round of work is done and should reach the remote. A save renders nothing. The door that renders is [Release a version](release-a-version.md).

## When to use it

Use it at the end of a round of work, or whenever you want what you have written kept and pushed, on whatever branch is checked out. The engine and every project are repositories of their own, so a save works per repository. The reasons for two doors, a save and a release, and for their two speeds are in [Persistence in git](../about/persistence-in-git.md). If you are closing a session and want to know what is still unsaved, [End a session](end-a-session.md) names it.

## The command

```
/save [slug] [-m "message"] [-F file] [--tag name] [--quick]
```

A line that can be typed as it stands:

```
/save <slug>
```

The arguments:

- `slug`: narrows the save to one repository. Without it, a bare save commits every repository that has changes, so with two windows open the slug keeps the save to the one you work in. `forge` names the whole: the engine and, where it is cloned beside it, the forge's own project (see [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"`: a message of your own, one line.
- `-F <file>`: a message read whole from a file, for one that has a body.
- `--tag <name>`: a tag on the commit, any name git accepts. It needs one repository, so a slug.
- `--quick`: leaves the light check out and nothing else.

## What happens

1. Claude reads the scope from the status script. It lists the engine and each project separately, with the branch each is on. A project with changes that is not under git is named in the report and otherwise left alone.

   You should now see each repository in scope with its branch.

2. Unless you gave `--quick`, Claude runs the `light` check on every repository in scope and settles its report through `/check`. A save never waits on a finding you have not asked to fix. Where the ledger (the file the forge makes at read time to hold the state of a project) cannot be read, because the script fails or names files it could not parse, the check reads the ledger as it lies, the save goes on, and Claude says so aloud.

   You should now see the check's report, with any finding offered to you and none holding the save back.

3. Unless you gave `-m`, Claude drafts the commit message in English from the records the round appended to the histories of the touched documents. It has a subject and, where needed, a body. What each part holds is in [The commit message](../about/the-commit-message.md). Claude proposes the draft and you confirm it word for word, or adjust it. Where more than one repository has changes, Claude drafts one message per repository. With `forge`, one message serves both commits. A message with a body reaches the script through `-F <file>`; a subject alone goes through `-m`. The message the script would make from the file names is used only if you say so.

   You should now see the message you confirmed.

4. A tag is set only on your word: you give `--tag <name>`, or ask for one in words. If you ask without naming it, Claude proposes `v` and the version of that repository's intent, and takes your word or your own name. With `forge` the tag goes on both repositories under one name, so one release is one tag in both.

   You should now see the tag named, or no tag at all.

5. Claude runs the save script. It stages everything, commits and, where an origin is configured, pushes. Then it prints the commit's file summary and the tag.

   - Where the remote's branch has moved on as well, so the histories diverged, the script first integrates the remote changes by rebasing your commits onto them.
   - A branch that is merely ahead, including one with a merge you made by hand among its commits, is pushed as it stands, so that the merge keeps its merge commit. The reason is in [Working together on one project](../about/working-together.md).
   - A clean repository that is ahead of its origin is pushed too, and so is a branch with no upstream yet.
   - Without an origin, the commit stays local and the script says so.

   You should now see "saved and pushed" for each repository, with the origin it went to.

6. After the push Claude says how what GitHub ran on the pushed commit ended. It waits for the result in the background, through `python scripts/forge-ci.py <slug> --wait`, and goes on with the report of the save meanwhile. When the script ends, Claude relays what it printed. Why the result is read after every push is in [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

   - Passing is one line.
   - A failed job is given with its workflow, its step and what says why. Nothing is fixed unasked. The fix is offered at once as a round of its own.
   - A repository nothing ran on, or one whose runs could not be read, is said so.
   - If the session ends before the script does, the result is shown later by the map (the status view of `/forge` and `/pull`).

   You should now see one line of how the runs ended, or the failed job and its reason.

A save never runs the engine's tests.

## What you have afterwards

Each repository that had changes holds a commit with your confirmed message, pushed to its origin. A tag, if you asked for one, stands on the commit and is pushed with it. Claude has told you how GitHub's runs on that commit ended.

## If something goes wrong

- A rebase that conflicts is left standing, with the commit made and nothing lost. The script prints the files in conflict and the step that follows. The session goes on with the step of a conflict, described in [Settle a conflict](settle-a-conflict.md), and you save again, which pushes the clean repository that is ahead.
- A repository with a rebase or a merge already in progress is refused before anything is staged, so that conflict markers are never committed. The refusal names the step to finish first.
- Where git resolves no identity for the repository, nothing is committed. The script says so and points to `/setup`, which sets the identity for the host.
- A tag that already exists is refused, and nothing is changed.
- `--tag` without a slug is refused: a tag needs one repository.
- `-m` and `-F` together are refused, and so is a message file that is missing or empty. Nothing is changed.
- A push that fails, or a pull with rebase that fails and leaves no rebase to finish, stops the script with a note to check the network and the access to the remote. The commit is made and nothing is lost. Save again once it is fixed.
- A project without a repository is skipped with a note on a bare save and refused when named. Having none is a property of the project, not a defect.
- When the status of GitHub's runs cannot be read (no `gh`, no login, no network, an origin that is not on GitHub), the script says so in one line and the save is not affected.

## A worked example

You have finished a round on a project and want it saved. You type:

```
/save <slug>
```

Claude lists the repository with its branch, runs the light check and finds nothing to fix. It proposes this message, written to a file and handed over with `-F`:

```
add the success criteria to the intent and record why

The intent moves from 0.3 to 0.4. Three success criteria are added
under the objective, and the one that named a deadline is dropped,
because the recipients are to set their own.

The history of the intent holds the records of both changes.
```

You confirm it. The script prints the commit's file summary, then "saved and pushed" with the origin. Claude starts the wait for GitHub in the background and tells you the save is done. A little later it relays one line: the runs on the pushed commit passed.

## See also

- [The commit message](../about/the-commit-message.md): what the subject and the body of a commit hold, and why.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): why the result of what GitHub ran is read after every push.
- [Release a version](release-a-version.md): the other door, from `main`, with the renders.
- [Settle a conflict](settle-a-conflict.md): what to do when the save stops on a conflict.
- [End a session](end-a-session.md): the end of a session, which names what is unsaved.
- [Persistence in git](../about/persistence-in-git.md): why there are two doors and two speeds.
- [Working together on one project](../about/working-together.md): why a merge made by hand is pushed as it stands.
- [Projects and the engine](../about/projects-and-the-engine.md): why `forge` names the engine and the forge's own project beside it.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
