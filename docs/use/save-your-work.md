---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 0a4e6546270f3b8d
inputs:
  - .claude/skills/save/SKILL.md
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - projects/forge/40-solution-design.md#SOL.0530
  - .claude/skills/test/SKILL.md
---

# Save your work

`/save` commits what you have changed and pushes it to the remote, on whatever branch is checked out, and then says how what GitHub ran on the pushed commit ended. This page is for you, the principal (the person whose thinking is being forged), when a round of work is done and must not be lost. Terms of the forge are in the [Glossary](../reference/glossary.md).

## When to use it

Use it at the end of a round, or whenever you want the work safe in git. It is the quick door: it makes no renders. The other door, from `main` and with the renders, is [Release a version](release-a-version.md). [Persistence in git](../about/persistence-in-git.md) says why there are two doors and two speeds. When a session ends, [End a session](end-a-session.md) names what is still unsaved.

## The command

```
/save [slug] [-m "message"] [-F file] [--tag name] [--quick]
```

One line you can type as it stands, for a project:

```
/save <slug>
```

The arguments:

- `slug`: saves that one repository only. Without it, every repository with changes is saved, so with two windows open the slug narrows the save to the one you work in. `forge` saves the whole: the engine and, where it is cloned beside it, the forge's own project. See [Projects and the engine](../about/projects-and-the-engine.md).
- `-m "message"`: your own commit message, a subject alone.
- `-F <file>`: your own commit message from a file, for one with a body.
- `--tag name`: a tag on the commit. It needs a slug.
- `--quick`: leaves the check out and nothing else.

## What happens

1. Claude reads the scope from the status script. It reports the engine and each project separately, each with the branch it is on. A project that is not under git and has changes is named in the report and otherwise left alone.

   You should now see each repository in scope with its branch.

2. Unless you gave `--quick`, Claude runs the `light` check on every repository in scope and settles its report through `/check`. A save never waits on a finding you have not asked to fix. Where the ledger script cannot read a file, the save goes on and says so aloud, because a save is what does not lose work.

   You should now see the check's report, or with `--quick` no check at all.

3. Unless you gave `-m`, Claude drafts an English commit message from the records the round appended to the histories of the documents it touched. The message is a subject and a body, and you confirm it word for word. What each part holds, and why, is in [The commit message](../about/the-commit-message.md). Where more than one repository has changes, one message is drafted per repository. With `forge`, one message serves both commits. A message with a body is handed to the script through `-F <file>`; a subject alone goes through `-m`. The message the script makes from the files is used only if you say so.

   You should now see the proposed subject and body, and the commit uses the wording you confirmed.

4. A tag is set only on your word and needs a slug. Where you ask for a tag without naming it, Claude proposes `v<intent version>` of that repository's intent, and you take it or give your own name: any name git accepts. The fixed name `v<intent version>` at every release belongs to the release. With `forge` the tag goes on both repositories under one name. An existing tag is refused.

   You should now see the tag name you chose.

5. Claude runs the save script. It commits and pushes on the branch that is checked out, with no render.

   - Where the remote's branch has moved on as well and the histories have diverged, the script first integrates the remote changes by rebasing your commits onto them.
   - A branch that is merely ahead is pushed as it stands, and so is a merge you made by hand among its commits. See [Working together on one project](../about/working-together.md) for why.
   - A clean repository that is ahead of its origin is pushed too, and so is a branch that has no upstream yet.
   - Without an origin the commit stays local, and the script says so.
   - Where git resolves no identity, the script commits nothing and tells you how to set one.

   You should now see the commit's file summary, the tag if you asked for one, and a line saying the repository was saved and pushed.

6. After a push, Claude waits in the background for what GitHub ran, through `python scripts/forge-ci.py <slug> --wait`, and goes on with the report of the save. When the script ends, Claude relays what it printed:

   - Passing is one line.
   - A failed job is given with its workflow, its step and what says why. Nothing is fixed unasked: the fix is offered as a round of its own.
   - A repository nothing ran on, and one that could not be read, are said so.

   [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md) gives the reason the result is read after every push. A save never runs the engine's tests.

   You should now see one line per repository saying how the runs ended.

## What you have afterwards

Each repository with changes has a commit on its branch, pushed to its origin where there is one. A tag marks the commit if you asked for one. You also have a report of how what GitHub ran ended.

## If something goes wrong

- A rebase or a merge is already in progress in a repository: the save refuses before anything is staged, so that conflict markers are never committed. The refusal names the step to finish first.
- The remote's changes conflict with yours: the rebase is left standing, the commit is made and nothing is lost. The script prints the files in conflict and the step that follows. Claude goes on with the step of a conflict and you save again. See [Settle a conflict](settle-a-conflict.md).
- The tag already exists: the script stops and changes nothing.
- `--tag` without a slug: the script stops and asks for one repository.
- `-m` and `-F` together, or a message file that is missing or empty: the script stops and changes nothing.
- No origin is configured: the commit stays local, and the script says it was not pushed.
- Git resolves no identity: nothing is committed. Set the identity as the message says, then save again.
- The push fails: the script says so and asks you to check the network and the access to the remote. The commit is already made.
- A project has no repository of its own: a slug for it is refused, with the command that creates the repository once. Saved without a slug, it is skipped with a note.
- GitHub cannot be read, or the jobs still run after the limit of the wait: Claude says so, and the map of the forge says the rest later.

## A worked example

You have finished a round on a project and want it saved.

```
/save <slug>
```

Claude reads the scope, runs the `light` check and finds nothing you have to fix. It proposes this message:

```
add success criteria to the intent and record the round

The intent gains a group of success criteria, version 0.3, after the
round on what done looks like. Two older items are reworded to match,
with their records.

The criteria come from the principal's answers of this round; no
source was used.
```

You confirm it. Claude writes it to a file and runs the save script with `-F`. The script commits, prints the subject and the file summary, and pushes. Claude then waits for GitHub in the background and, a little later, says that the runs on the pushed commit passed.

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

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
