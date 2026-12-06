---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 6c87d7a624de3c7a
inputs:
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/agents/check-light.md
  - projects/forge/10-intent.md#POS.0540
  - projects/forge/10-intent.md#POS.0570
  - projects/forge/10-intent.md#POS.0930
  - projects/forge/10-intent.md#POS.1140
---

# The check

A check is a reviewer that verifies whether the files of a project,
or of the engine, follow the forge's current conventions. This page
explains what a check looks at, why it changes nothing itself, who
files its report and which checks run when. It is for anyone who
uses the forge, extends it or weighs it up.

## What it is

A check verifies mechanical conformance. It asks whether the files of
its target follow the current conventions of the engine, which are
set down in `CLAUDE.md` and in the templates (the skeletons in
`templates/`). It never judges substance and never judges the
quality of a document. Substance belongs to the challenger, and
document quality belongs to the critic. A document that is wrong or
unclear but conforms gets no word from a check.

Each check owns one concern, and no check owns another's. The light
check, for example, verifies a project's bookkeeping: front-matter,
history companions, the indexes of resources and what the ledger
script reports. The ledger is the file that holds the state of a
project, made from its documents each time it is read. Other checks
own the structure of a project, the engine against itself, and more.
What each check verifies is listed in [Checks](../reference/checks.md).

A check is one kind of isolated reviewer. It runs as a subagent (a
separate agent that sees none of the working conversation and reads
every file it needs from disk in its own run). What the critic, the
challengers and the checks share is described in
[The isolated reviewers](isolated-reviewers.md).

## How it works

### It reads each rule at its owner

The rules a check verifies have owners: `CLAUDE.md`, a template, or a
position of the forge's own intent. The check reads each rule there.
The file that defines a check names the owner of each rule it
verifies and never restates the rule.

### It is read-only

A check changes nothing. It does not touch a document, the ledger or
an index. It returns its report as its final message and writes no
file.

The `/check` command files the report, and only when the report has
findings. It writes the report into the target project's `reviews/`
directory under the date and the check's name, word for word. It
gives each new finding the next free ID of the project's sequence of
findings. A report that says "conforms" is filed nowhere.

Every fix is made afterwards in the working conversation, on the word
of the principal (the person whose thinking is forged, and the final
authority on all content). Pure bookkeeping, such as a header field
the template does not have, may be marked "immediate fix" in the
report. The command then offers all such fixes at once as one step.
The remaining findings are settled in a walkthrough, which takes a
list of items one per message, each closed with the principal's
verdict.

### Its report holds findings only

What conforms is not reported, under any label. Where a check's own
file says a state is a fact and not a finding, the report names it
as a fact in one line, once.

Every finding is precise:

- **Where:** the file and the line, or a range of lines where it spans
  more than one.
- **Rule:** the rule it breaks and the owner of that rule.
- **Fix:** one proposed fix in a sentence.

Findings are ranked by severity. What would mislead or break comes
first, never the order in which they were found.

### Known findings are not raised as new

Before it reports, a check reads the findings table of the target's
ledger and its own earlier reports. A finding already filed is
reported under the ID it has, as still open or as reopened. A
finding the principal has rejected by a decision is not raised
again. At most it is named once as a fact, with the decision cited.

### It is advisory

Nothing a check reports blocks anything. What becomes of a finding is
decided in the walkthrough, by the principal. A save never waits on a
finding the principal has not asked to fix. A release may go on with
a finding parked.

### Who runs which check

The check does not choose when it runs, and checks never call each
other. Which checks run is decided by the command that calls them:

- `/save` runs the `light` check on every repository it saves, unless
  it is told otherwise with `--quick`.
- `/release` runs `light` and `project` on a project. For the engine
  it runs `engine` on the engine root, and `light` and `project` on the
  forge's own project.
- Any other check runs on the principal's word.

A bare `/check` lists the checks and recommends which fits the
moment. That is a recommendation, never a gate, and no check runs on
Claude's own judgement. How to run one by hand is described in
[Check conformance](../use/check-conformance.md).

### The model it runs on

The light check runs on a model of its own, named in its file.
Every other check runs on the session model (the model the working
conversation with Claude runs on), as every isolated reviewer does.
The principal may ask for the light check on the session model at a
run.

## Why

**Why a check judges conformance only.** Substance and document
quality remain the territory of the challenger and the critic. A
check keeps to what neither of them reads.

**Why one concern per check.** A rule belongs to the check that owns
its concern, never to two. The reason for dividing the concerns this
way is not recorded.

**Why a check reads each rule at its owner.** The reason is not
recorded.

**Why the check is read-only and the command files the report.** The
IDs of a project's findings are given in one place. A check that runs
at every save would otherwise write into the project at every save.
Two reviewers run at once would otherwise take the same ID. Because
the agent returns its findings unnumbered and the command numbers and
files them, reviewers of any kind may run in parallel.

**Why findings carry an ID.** A finding without an ID has no place for
its verdict. A rejected finding would then return at the next run, and
a reader could not tell why one reviewer's findings are kept and
another's are not.

**Why the report holds findings only.** The reason is not recorded.

**Why a check runs in a subagent.** The check reads the files in its
own isolated run and returns only the report. The working
conversation is then spent on verdicts, not on reading.

**Why the light check alone runs at a save.** The full check of a
project left the save because it cost minutes and a walkthrough every
time. The full check belongs to the release, which settles its
findings before the release commit. At a release the checks run
before the renders. A fix agreed in the walkthrough is then already
in the inputs the renders are made from.

**Why the light check has a model of its own.** It verifies
bookkeeping against the templates and the rules, and it runs at every
save.

## A worked example

You save a project with the slug `my-project`. `/save` runs the light
check on it.

1. The command remakes the project's ledger, so that the check reads a
   current file.
2. The light check reads the ledger's header and reports, the
   front-matter of every document, the newest records of the history
   companions and the directory listings.
3. It returns a report with two findings, ranked:
   - a specification in `work/` has no history companion;
   - an entry in `sources/00-INDEX.md` lacks a field the template
     requires, marked "immediate fix".
4. `/check` files the report in `my-project/reviews/` under the day's
   date and the name `light`, giving each finding the next free ID of
   the project's sequence. It remakes the ledger.
5. The principal sees the one-line verdict and the two findings with
   their IDs.
6. The missing index field is offered as one step and fixed on the
   principal's word.
7. The missing companion is taken into a walkthrough. The principal
   may accept the fix, park it, or reject it by a decision, after which
   the light check does not raise it again.

The save then commits and pushes as usual. Had the check found
nothing, no report would have been filed.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [The isolated reviewers](isolated-reviewers.md): what the three
  kinds of reviewer share, the model they run on among it.
- [Checks](../reference/checks.md): the checks and what each verifies.
- [Add a check](../extend/add-a-check.md): adding a check of one's own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
