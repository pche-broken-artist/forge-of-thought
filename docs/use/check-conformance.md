---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 12a978def3d60bde
inputs:
  - .claude/skills/check/SKILL.md
  - .claude/skills/check-contract/SKILL.md#Output
  - .claude/agents/check-engine.md
  - projects/forge/10-intent.md#POS.1980
---

# Check conformance

This page shows how to run a check with `/check`. A check is a
read-only review that verifies one thing only: whether a project or the
engine conforms to the forge's conventions. It is for the principal (the
person whose thinking is forged) who wants to know that the documents
keep the rules. A check never judges the substance of the thinking or
the quality of a document. Those belong to `/challenge` and
`/critique`.

## When to use it

- You want to know whether a project, or the engine itself, still
  follows the conventions.
- You have just upgraded the engine and want to see that the project
  still conforms (see [Upgrade the engine](upgrade-the-engine.md)).
- You want a mechanical answer, not an opinion on the content.

Nothing blocks. A finding informs you; a save or a release may go on
with a finding parked. Which checks a save and a release run is decided
by those commands, not by this one.

## The command

The one line, typed as it stands, with a check and a project slug:

```
/check light my-thought
```

The forms:

- `/check` with no argument lists the available checks, says when each
  fits and recommends one for the moment. It runs nothing. The checks of
  today are on the page [Checks](../reference/checks.md).
- `/check <check> <slug>` runs a check on the project with that slug.
- `/check engine` runs the check of the engine itself. It takes no
  slug.
- `/check light forge` runs a check on the forge's own project.

Which of the two targets a check takes, and what a missing or an added
slug means to it, is stated in that check's own file. The roster page
says which check takes which target.

The engine check reads the forge intent, the position document of the
forge's own project, together with its threads and its decisions. That
project is cloned beside the engine by whoever develops the engine. A
user who has cloned the engine alone does not have it and does not run
this check. Why the project is a repository of its own is on the page
[Projects and the engine](../about/projects-and-the-engine.md).

## What happens

1. Claude makes the target's ledger first. The ledger is the file that
   holds the state of a project, built from its documents each time it
   is read. For the engine the target is the project `forge`.
   You should now see the ledger script finish without an error.
2. Claude starts one isolated subagent for the check you named. A
   subagent is a separate Claude run that sees nothing of your
   conversation and reads the target from disk. It runs on the model
   that the check's file names. It is given the path of the target and
   nothing else. You can start several checks on one target at once;
   Claude awaits them together.
   You should now see the check run and return its report.
3. The agent only reads. It writes no file and returns its report to
   Claude.
4. When the report has findings, Claude files it in the `reviews/`
   folder of the target project (for the engine, the forge's own
   project) under a unique dated name. It gives each new finding an ID
   and sets that ID at the head of the finding. The rest of the report
   is kept word for word. Claude then makes the ledger again so that
   the findings appear in it. A report that says the target conforms is
   filed nowhere.
   You should now see the name of the filed report.
5. Claude presents the report to you as it came: a one-line verdict,
   then the findings in their ranking with their IDs.
   You should now see the verdict and the ranked findings.
6. Claude offers every finding marked "immediate fix" at once, as one
   step. These are pure bookkeeping fixes. It applies them on your word
   and marks them resolved.
   You should now see the fixed findings marked resolved.
7. Claude ends by offering a walkthrough of the remaining findings. A
   walkthrough takes one item per message and closes each with a
   verdict line. What accepting a finding writes is the fix, agreed
   during the round and written once at its end; the finding is then
   marked resolved. How the walkthrough runs is on the page
   [Walk through a list](walk-through-a-list.md).

## What you have afterwards

- A filed report in the target's `reviews/` folder, when there were
  findings, each finding with its own ID.
- A ledger that shows those findings.
- Every immediate fix applied, if you agreed, and the other findings
  settled, parked or still open as you decided.

## If something goes wrong

- The check names a project that does not exist, or the engine check
  finds no forge project beside the engine. The agent has nothing to
  read, so clone the forge's own project beside the engine, or give the
  slug of a project you have.
- The report says "conforms". Nothing is filed and nothing is asked of
  you.
- Findings you do not want to fix now. Park them in the walkthrough. A
  parked finding does not stop a save or a release.

The messages of the scripts are not recorded for this page beyond what
is said above.

## A worked example

You have a project with the slug `my-thought` and want to run the check
called `light` on it.

1. You type `/check light my-thought`.
2. Claude makes the ledger of `my-thought`, then starts the `light`
   check on the project's path.
3. The check returns a report with three findings. Claude files it as a
   dated report in `projects/my-thought/reviews/` and gives each finding
   an ID.
4. Claude shows you the verdict "3 findings" and the three findings, the
   most severe first.
5. One finding is marked "immediate fix". Claude offers it as one step;
   you agree, and it is applied and marked resolved.
6. Claude offers a walkthrough of the other two. You accept one and park
   the other.

For the terms of the forge used here see the [Glossary](../reference/glossary.md).

## See also

- [Checks](../reference/checks.md): the checks of today.
- [Walk through a list](walk-through-a-list.md): settling the findings.
- [Upgrade the engine](upgrade-the-engine.md): the checks after an
  upgrade.
- [Projects and the engine](../about/projects-and-the-engine.md): why the
  forge's own project is a repository of its own beside the engine.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
