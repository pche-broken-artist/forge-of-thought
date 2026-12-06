---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 2381f45c0f0c5bc5
inputs:
  - .claude/skills/check/SKILL.md
  - .claude/skills/check-contract/SKILL.md#Output
  - .claude/agents/check-engine.md
  - projects/forge/10-intent.md#POS.1980
---

# Check conformance

`/check` runs one check against a project or against the engine and
tells you where the documents depart from the conventions. This page
is for you as the principal (the person whose thinking is being
forged), when you want that verification on request. A check
verifies conformance only. It does not judge the substance of the
thinking or the quality of a document.

## When to use it

- You want to know which checks exist and which fits the moment.
- You want a project, or the engine itself, verified against the
  conventions before you go on.
- You have upgraded the engine and want to see that all still holds
  (see [Upgrade the engine](upgrade-the-engine.md)).

A save and a release run certain checks of their own. Which ones is
defined by those two commands, not here.

## The command

```
/check [check] [slug]
```

- Bare `/check` lists the roster of checks, each with the situation
  where it fits, and Claude recommends one. The checks of today are
  listed in [Checks](../reference/checks.md).
- `/check light forge` runs the check `light` on the engine's own
  project, whose slug is `forge`.
- `/check engine` runs the check `engine` on the engine itself. It
  takes no slug.

Which target a check takes, and what a missing or an added slug means
to it, is said in the check's own description.

## What happens

1. Claude makes the target's ledger again, so that the check reads a
   current file. The ledger is the state of a project, made from its
   documents at the moment it is read.
   You should now see the ledger rebuilt without an error.
2. Claude starts one isolated subagent for the check. A subagent is a
   separate Claude run that sees nothing of your conversation. It
   gets the target and nothing else, reads the documents from disk,
   changes nothing and returns its report. It runs on the model that
   its check file names. You may start several checks on one target
   at once; Claude awaits them together.
   You should now see the report come back in Claude's message.
3. If the report has findings, Claude files it in the `reviews/`
   folder of the target project (for the engine, `projects/forge`)
   under a unique dated name, and gives each new finding its own
   number. It files the text as the agent returned it. A report that
   says the target conforms is filed nowhere.
   You should now see the filed name and the findings with their
   numbers.
4. Claude presents the report: a one-line verdict, then the findings
   ranked, compactly.
   You should now see the verdict and the ranked list.
5. Claude offers every finding marked "immediate fix" at once, as one
   step. A fix is pure bookkeeping. It is applied only on your word,
   and the finding then stands as resolved.
   You should now see one proposal that covers all immediate fixes.
6. Claude offers a walkthrough of the remaining findings. A
   walkthrough works a list one item per message. Settling the
   findings is described in
   [Walk through a list](walk-through-a-list.md). Accepting a finding
   writes the fix, agreed in the walkthrough and written once at the
   round's end, and the finding stands as resolved. A rule that is
   worth changing goes to the intent instead.
   You should now see the first remaining finding with its verdict
   line.

Nothing blocks. A release may go on with a finding parked.

## The engine check

`/check engine` reads the engine: `CLAUDE.md`, `.claude/reference/`,
`templates/`, `.claude/skills/`, `.claude/agents/` and `scripts/`. It
also reads the forge intent with its threads and the decisions of the
forge's own project, `projects/forge`. It verifies three things:

- The core agrees with itself: the table of commands with the skills,
  the agents with their skills, the scripts with their index, the
  README with `CLAUDE.md`, the templates with the conventions.
- The core agrees with the forge intent: every position is honoured,
  nothing withdrawn is still advertised, every decision is reflected.
- Old names that were dropped or renamed no longer appear outside the
  historical records.

Because it reads the forge intent, this check needs the forge's own
project cloned beside the engine. A contributor or a developer of the
engine has it so. A user who only clones the engine does not, and
needs neither the project nor this check. For why the project is a
repository of its own, see
[Projects and the engine](../about/projects-and-the-engine.md).

The check does not verify the forge project itself, which belongs to
other checks, and it does not look for a rule stated in more than one
place, which belongs to another check as well.

## What you have afterwards

- A filed report in `reviews/`, only when there were findings, and a
  ledger that counts its findings.
- Findings resolved, parked or open, as you decided.

## If something goes wrong

- The report says the target conforms: nothing is filed, and nothing
  is left for you to do.
- No check runs on Claude's own judgement. If you did not type
  `/check`, none ran.
- For `/check engine` the forge's own project must be present beside
  the engine. If it is not, the check cannot read the intent. Clone
  the project beside the engine first. The messages for other
  failures are not recorded in the inputs.

## A worked example

You have a project with the slug `my-project` and want to verify it
with the check `light`.

```
/check light my-project
```

Claude rebuilds the ledger of `my-project` and starts the check. The
report comes back with two findings. Claude files it as a dated file
in `reviews/` of `my-project`, gives the two findings their numbers
and presents them, the more severe first. One is marked "immediate
fix". Claude offers it as one step and you say yes, so it is
resolved. Claude then offers a walkthrough of the other finding, and
you settle it there.

## See also

- [Checks](../reference/checks.md): the checks of today.
- [Walk through a list](walk-through-a-list.md): settling the findings.
- [Upgrade the engine](upgrade-the-engine.md): the checks after an upgrade.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own beside the engine.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
