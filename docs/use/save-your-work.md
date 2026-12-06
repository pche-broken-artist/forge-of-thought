---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: f8351421604c10ef
inputs:
  - .claude/skills/save/SKILL.md
  - scripts/forge-save.py
  - scripts/forge-status.py
  - scripts/forge-ci.py
  - projects/forge/40-solution-design.md#SOL.0530
  - .claude/skills/test/SKILL.md
---

# Save your work

`/save` commits and pushes the work of the engine and of its projects to git on whatever branch is checked out, and then tells you how what GitHub ran on the pushed commit ended. This page is for you, the principal (the person whose thinking is forged), when a round of work is agreed and written and you want it safe in git without a release.

## When to use it

Use it whenever written work should reach git and nothing needs releasing. A save makes no render. When the work is to be released from `main`, with the renders, the other door is [Release a version](release-a-version.md). Why there are two doors and two speeds is explained in [Persistence in git](../about/persistence-in-git.md). To see what is still unsaved at the end of a session, see [End a session](end-a-session.md).

## The command

```
/save [slug] [-m "message"] [-F file] [--tag name] [--quick]
```

A one-line example that can be typed as it stands:

```
/save <slug>
```

The arguments:

- `slug`: the one repository to save. Without it every repository with changes is saved, so with two windows open the slug narrows the save to the one you work in. `forge` names the whole: the engine and, where it is cloned beside it, the forge's own project (see [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"`: your own commit message, a subject alone.
- `-F <file>`: a file holding your own message with a body.
- `--tag name`: a tag, set only on your word and only with a slug.
- `--quick`: leaves the light check out and nothing else.

## What happens

1. Claude finds the scope. It reads the state of the engine and of each project through the status script and notes the branch each repository is on. A project that is not under git and has changes is named in the report and otherwise left alone.

   You should now see each repository in scope, with its branch.

2. Claude runs the `light` check on every repository in scope, unless you gave `--quick`. It settles the report through `/check`. A save never waits on a finding you have not asked to fix. Where the ledger script (the one that builds the record of every document's state) cannot read a file, the check reads the ledger as it lies and the save goes on. Claude says so aloud, because the save is what does not lose work.

   You should now see the check's report, and a sentence saying that the save goes on where a file could not be read.

3. Claude drafts the commit message, unless you gave `-m`. It writes in English a subject and a body from the records the round appended to the histories of the touched documents. You confirm it word for word. What each part holds, and why, is in [The commit message](../about/the-commit-message.md). Where more than one repository has changes, one message is drafted for each, or you save one slug at a time. With `forge` one message serves both commits. A message with a body goes to a file and reaches the script through `-F`; a subject alone goes through `-m`. The message the script makes from the file names is used only if you say so.

   You should now see the proposed subject and body, and your word settles them.

4. Claude sets a tag only on your word, given as `--tag` or asked for in words. A tag needs one repository, so a slug. Where you ask for a tag without naming it, Claude proposes `v<intent version>` of that repository's intent, and you take it or give your own name, any name git accepts. With `forge` the tag goes on both repositories under one name. A tag that already exists is refused and nothing is changed. The name `v<intent version>` at every release belongs to the release.

   You should now see the tag named in the script's output after the commit.

5. Claude runs the save script, which stages everything, commits and pushes on the branch that is checked out. It makes no render. It prints the commit's file summary and the tag.

   - Where the remote's branch has moved on as well, the histories have diverged, and the script integrates the remote changes first by rebasing your commits onto them.
   - A branch that is merely ahead, including a merge you made by hand among its commits, is pushed as it stands. Why is explained in [Working together on one project](../about/working-together.md).
   - A clean repository that is ahead of its origin is pushed, a branch with no upstream yet included.
   - Without an origin the commit stays local, and the script says so.

   You should now see a line per repository saying "saved and pushed", with the origin.

6. After a push, Claude says how what GitHub ran on the pushed commit ended. It waits for the result in the background through `python scripts/forge-ci.py <slug> --wait` and goes on with the report of the save meanwhile. Why the result is read after every push is explained in [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

   - Passing is one line.
   - A failed job is relayed as the script printed it: its workflow, its step and what says why. Nothing is fixed on the save's word. The fix is offered as a round of its own.
   - A repository nothing ran on, and one whose runs could not be read, are said so.

   You should now see one line for each repository: passing, failing with its job, or the reason nothing could be said. `--quick` leaves this step in.

## What you have afterwards

- One commit per repository that had changes, with the message you confirmed, pushed to the origin.
- A tag, where you asked for one.
- The result of what GitHub ran on the pushed commit.
- A save never runs the engine's tests.

## If something goes wrong

- A rebase that conflicts is left standing, the commit is made and nothing is lost. The script prints the files in conflict and the step that follows, and the session goes on with the step of a conflict and saves again. What to do is in [Settle a conflict](settle-a-conflict.md).
- A repository with a rebase or a merge already in progress is refused before anything is staged, so that conflict markers are never committed. The refusal names the step to finish first.
- Where git resolves no identity for the repository, nothing is committed. The script says so and points to `/setup` for the per-host identity.
- Without an origin the commit stays local and the script says "not pushed".
- A tag that already exists is refused, and nothing is changed.
- `--tag` without a slug is refused: a tag needs one repository.
- `-m` and `-F` together are refused, and so is an empty or missing message file.
- A failed push is reported with the advice to check the network and the access to the remote, then save again.

## A worked example

You have finished a round on a project and want it saved with a tag before a large change. The slug is `<slug>`.

Claude drafts this message from the round's history records and asks you to confirm it:

```
add success criteria to the intent

The intent gained a section of success criteria after the round
agreed that the recipients need a measure of done. The assignment
carries them over unchanged.
```

You confirm it. Claude writes it to a file and runs the save with the tag you named:

```
python scripts/forge-save.py <slug> -F tmp/commit-message.txt --tag <name>
```

The script commits, tags and pushes, and prints the subject and the file summary. You see "saved and pushed (with tag <name>)". A minute later Claude adds one line: the run on the pushed commit passed.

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

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
