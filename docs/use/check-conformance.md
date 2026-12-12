---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: c18b1c78a428e5ee
inputs:
  - .claude/skills/check/SKILL.md
  - .claude/skills/check-contract/SKILL.md#Output
  - .claude/agents/check-engine.md
  - projects/forge/10-intent.md#POS.1980
---

# Check conformance

This page shows how to run a check with `/check`: a read-only review
that verifies a project, or the engine itself, against the forge's
mechanical conventions. It is for you, the user, when you want to know
whether your documents still follow the rules.

A check is one isolated agent (a subagent: a helper that sees nothing
of your conversation and reads its inputs from disk). Each check is
defined by what it verifies. The checks that exist today are listed in
[Checks](../reference/checks.md).

## When to use it

- You want to know whether a project conforms to the conventions.
- You want the roster of checks, to see which one fits the moment.
- You have upgraded the engine and want to see what it now finds (see
  [Upgrade the engine](upgrade-the-engine.md)).

A check reads conformance with the conventions only. It does not judge
the quality of a document and it does not challenge the thinking in it.

## The command

```
/check [check] [slug]
```

Typed bare, `/check` lists the roster of checks, each with the moment
it fits, and Claude recommends one. The recommendation is not a gate.

With a check named, the check runs on a target:

```
/check light my-project
```

`my-project` stands for the slug of your project. Two forms are fixed:

- `/check light forge` checks the engine's own project.
- `/check engine` checks the engine itself. It takes no slug.

Which of the two targets a check takes, and what a missing or an added
slug means to it, is stated in the check's own definition.

The engine check reads the forge intent, which lives in the forge's own
project. That project is a repository of its own, so `/check engine`
needs it cloned beside the engine, as it is for whoever develops the
engine. A user who only uses the engine does not need it. The reason
for this arrangement is in
[Projects and the engine](../about/projects-and-the-engine.md).

## What happens

1. Claude makes the target's ledger again. The ledger is the file that
   holds the state of every document of the target, built from the
   documents themselves. You should now see the ledger script finish
   without an error, so that the check reads a current file.
2. Claude starts the check as an isolated read-only agent. It passes
   the agent the target and nothing else, and the agent runs on the
   model its own file names. You should now see the agent at work and,
   after a short while, its report come back. Several checks on one
   target may run at once and are awaited together.
3. The agent returns its report and writes no file. Claude files the
   report in the project's `reviews/` folder under a unique dated name,
   `YYYY-MM-DD-check-<name>.md`, but only when the report has findings.
   Each new finding gets its identifier (`FND`), one report at a time.
   A finding the report names as known keeps the identifier it has. You
   should now see the filed report's name printed. A report that says
   the target conforms is filed nowhere.
4. Claude presents the report as it came: a one-line verdict, then the
   findings in their ranking with their identifiers. You should now see
   the ranked list.
5. Claude offers every finding marked "immediate fix" as one step.
   Such a fix is pure bookkeeping. It is applied on your word, and the
   finding is then resolved. You should now see the immediate fixes
   named as one proposal for you to accept or not.
6. Claude ends by offering a walkthrough of the remaining findings. A
   walkthrough takes the findings one per message, each closed with a
   verdict line for you to answer. Accepting a finding writes its fix,
   agreed here and written once at the end of the round, and marks it
   resolved. A rule that is worth changing goes to the intent. How the
   verdicts work is described in
   [Walk through a list](walk-through-a-list.md).

## What you have afterwards

- A filed report in `reviews/` of the target, when there were findings,
  and a ledger that shows them as rows.
- Findings that are resolved, or open, or parked by your verdict.

## Things to know

- Nothing blocks. A check informs and you decide: a release may go on
  with a finding parked.
- A check never runs on Claude's own judgement. It runs because you
  typed it, or because a save or a release runs it. Which checks a save
  and a release run is stated by those commands.

## If something goes wrong

- The check returns no findings: the report says the target conforms,
  and nothing is filed.
- `/check engine` cannot read the forge intent: the forge's own project
  is not cloned beside the engine. Clone it there, as the people who
  develop the engine do, and run the check again.
- A name that is not in the roster: run `/check` bare and pick a check
  from the list.

## A worked example

You have a project with the slug `my-project` and you want it checked.

1. You type `/check light my-project`.
2. Claude remakes the ledger of `my-project`, then starts the check.
3. The report comes back with two findings. Claude files it as
   `reviews/2026-12-12-check-light.md`, gives the two new findings
   their identifiers and presents them, the worse one first.
4. One of the two is marked "immediate fix". Claude offers it as one
   step and you accept it. The finding is resolved.
5. Claude offers a walkthrough of the other finding. You take it, say
   `accept`, and the fix is written at the end of the round.

## See also

- [Checks](../reference/checks.md): the checks of today.
- [Walk through a list](walk-through-a-list.md): settling the findings.
- [Upgrade the engine](upgrade-the-engine.md): the checks after an
  upgrade.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  the forge's own project is a repository of its own beside the engine.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
