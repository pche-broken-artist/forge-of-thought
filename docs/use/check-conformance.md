---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 1b21b7c7070d695a
inputs:
  - .claude/skills/check/SKILL.md
  - .claude/skills/check-contract/SKILL.md#Output
  - .claude/agents/check-engine.md
  - projects/forge/10-intent.md#POS.1980
---

# Check conformance

This page shows how to run `/check`, the command that verifies a
project or the engine against the conventions of the forge. It is for
you as a user of the forge. The principal is whoever's thinking is being
forged, and you are that person when you type the command.

A check is one isolated agent (a subagent, a separate Claude run that
sees nothing of your conversation). It reads the target, judges
mechanical conformance only and returns a report. It writes nothing
itself.

## When to use it

- You want to know whether a project, or the engine, still follows the
  conventions.
- You have upgraded the engine and want to see what no longer fits (see
  [Upgrade the engine](upgrade-the-engine.md)).
- You want to know which checks exist and which one fits the moment.

A check does not judge the substance of your thinking or the quality of
your documents. Other commands do that.

## The command

To see the roster of checks and a recommendation:

```
/check
```

To run one check on a project, with the slug of that project:

```
/check light my-project
```

To run the check of the engine itself, which takes no slug:

```
/check engine
```

The forge's own project has the slug `forge`, so `/check light forge`
runs the `light` check on it. The checks of today are listed in
[Checks](../reference/checks.md). Whether a check takes a project, the
engine or both is stated in that check's own file.

`/check engine` reads the forge intent, which belongs to the forge's own
project. It therefore needs that project cloned beside the engine, as it
is for whoever develops the engine. A user who has only cloned the engine
does not have it, and has no use for this check. Why the project is a
repository of its own is explained in
[Projects and the engine](../about/projects-and-the-engine.md).

## What happens

1. Bare `/check` lists the checks, with the description of each, and
   recommends the one that fits the moment. The recommendation is not a
   gate, and no check runs unless you type it.

   You should now see the roster and one recommendation.

2. With a check named, Claude first remakes the ledger of the target
   (the file that holds the state of a project, built from its documents
   when it is read), so that the agent reads a current file.

   You should now see Claude start the check on the target you named.

3. Claude starts the check agent on the model that the check's own file
   names. The agent receives the target path and nothing else. It is
   read-only. Several checks on one target may run at once and are
   awaited together.

   You should now see the report come back, with a one-line verdict.

4. If the report has findings, Claude files it in the `reviews/` folder
   of the target project (for the engine, the forge's own project) under
   a unique dated name that carries the check's name. Claude adds
   nothing to the agent's text except the ID (`FND`) that each new
   finding receives. A report that says the target conforms is filed
   nowhere.

   You should now see the name of the filed report.

5. Claude presents the findings in their ranking, each with its ID.

   You should now see the findings, most severe first.

6. Claude offers every finding marked "immediate fix" at once, as one
   step. A fix is applied on your word and the finding is then
   `resolved`.

   You should now see one offer covering all the immediate fixes.

7. Claude offers a walkthrough of the remaining findings. A walkthrough
   takes one item per message and closes each with your verdict. See
   [Walk through a list](walk-through-a-list.md). Accepting a finding
   here means the fix is agreed in the conversation, written once at the
   end of the round, and the finding is `resolved`.

   You should now see the first remaining finding, or nothing if there
   are none.

## What you have afterwards

- A filed report in `reviews/` of the target project, when there were
  findings.
- Each new finding with an ID of its own, visible in the ledger.
- Your decisions on the findings, carried out or parked.

## Good to know

- Nothing blocks. A release may go ahead with a finding parked.
- Which checks a save and a release run is defined by those commands, not
  by `/check`.
- A rule that seems wrong is not changed by a check. A rule worth
  changing goes to the intent of the forge.

## A worked example

You have a project with the slug `my-project` and want the `light` check
on it.

```
/check light my-project
```

Claude remakes the ledger of `my-project`, starts the check and receives
the report. It has two findings. Claude files the report in
`reviews/` of `my-project` under a name made of the date and `check-light`,
and gives the two findings their IDs. It shows both in ranking order. One
is marked "immediate fix", and Claude offers it as one step. You accept,
and the finding is `resolved`. Claude then offers a walkthrough of the
second finding. You take it up, decide, and the fix is written once at
the end of the round.

## See also

- [Checks](../reference/checks.md): the checks of today.
- [Walk through a list](walk-through-a-list.md): settling the findings.
- [Upgrade the engine](upgrade-the-engine.md): the checks after an
  upgrade.
- [Projects and the engine](../about/projects-and-the-engine.md): why the
  forge's own project is a repository of its own beside the engine.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
