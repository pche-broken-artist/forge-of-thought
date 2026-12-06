---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 8c9190cc725ba792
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

A check is a reviewer that verifies whether the files of a project or
of the engine follow the forge's current conventions. This page
explains what a check verifies, why it changes nothing itself, who
files its report and which checks run when. It is written for anyone
who uses the forge, extends it with a check of their own, or wants to
judge how it keeps its files in order.

## What it is

A check verifies mechanical conformance. It asks whether the files of
its target follow the current conventions of the engine, as they
stand in `CLAUDE.md` and in the templates (the canonical skeletons in
`templates/`). It never judges substance: that is the work of the
challengers. It never judges the quality of a document: that is the
work of the critic. A document that is wrong or unclear but conforms
gives a check nothing to say.

A check is one of the three kinds of isolated reviewer. It runs as a
subagent: a separate agent that sees nothing of the conversation with
Claude and reads every file it needs from disk in its own run. What
the three kinds share is explained in
[The isolated reviewers](isolated-reviewers.md).

Each check owns one concern, and no check owns another's. The forge
has several:

- `light`: the bookkeeping of a project, such as front-matter, the
  history companions, the resource indexes and what the ledger script
  reports. It is the check a save can afford.
- `project`: the whole of a project, such as its structure, its IDs,
  its language, its immutable documents, its recipes and renders.
- `engine`: the engine against itself and against the forge's own
  intent.
- Further checks that run only on the principal's word.

The principal is the person whose thinking is being forged, and the
final authority on all content. What each check verifies is listed
in [Checks](../reference/checks.md).

## How it works

### It reads the rules where they live

The rules a check verifies have owners: `CLAUDE.md`, a template, or a
position of the forge's intent. A check reads each rule at its owner.
The check's own file names the owner of each rule it verifies and
never restates the rule.

### It changes nothing

A check is read-only. It changes no document, no ledger and no index.
The ledger is the forge's one record of state, built from the
documents by a script whenever it is read. Every fix is applied by
Claude in the conversation, on the principal's word, after the
walkthrough. A walkthrough is the way a list of items is worked with
the principal: one item per message, each closed by his verdict.
Pure bookkeeping, such as a header field the template does not have,
may be marked "immediate fix". Claude can then offer it at once.

### It reports findings only

What conforms is not reported, under any label. Where a check's own
file says that a state is a fact and not a finding, the check reports
it as a fact, in one line, once.

Every finding is precise:

- where it is: the file and the line, or a range of lines;
- the rule it breaks, with the owner of that rule;
- one proposed fix, in a sentence.

Findings are ranked by severity: what would mislead or break comes
first. The order in which the check found them does not count.

### It knows what was found before

Before it reports, a check reads the findings already recorded in the
target's ledger and its own earlier reports. A finding that is
already filed is reported under the ID it has, as still open or as
reopened. A finding the principal rejected by a decision is not
raised again. At most it is named once as a fact, with the decision
cited.

### The command files the report

A check returns its report and writes no file. The `/check` command
files it, and only when it has findings. A report that says
"conforms" is filed nowhere. To file a report, the command:

1. gives each new finding the next free finding ID of the project;
2. writes the report word for word into the project's `reviews/`
   folder, dated and named after the check;
3. remakes the ledger, so that the new findings appear in it.

Reports are filed one at a time, so that no ID is given twice. Claude
then presents the report to the principal, offers every immediate fix
as one step, and offers a walkthrough of the rest. How to run a check
yourself is shown in [Check conformance](../use/check-conformance.md).

### It is advisory

Nothing a check finds blocks anything. What becomes of a finding is
decided at the walkthrough, never by the check. A finding may be
parked, and a release then goes on with it.

### Who decides which checks run

The composition of checks is decided by the command that calls them.
Checks never call each other.

- `/save` runs the `light` check on every repository it saves, unless
  it is told not to with `--quick`.
- `/release` runs `light` and `project` on the project it releases.
  When it releases the engine, it also runs `engine` on the engine
  root, beside `light` and `project` on the forge's own project.
- Any other check runs only on the principal's word.

Bare `/check` lists the checks and recommends which fits the moment.
The recommendation is never a gate, and no check runs on Claude's own
judgement.

### The model it runs on

The `light` check runs on a model of its own, named in its file.
Every other check runs on the session model, that is the model the
conversation with Claude runs on, as every isolated reviewer does
([The isolated reviewers](isolated-reviewers.md)). The principal may
ask for the `light` check on the session model for one run.

## Why

**Why it changes nothing.** The checks report and propose. The
principal decides what is fixed.

**Why the command gives the IDs and files the report.** The IDs of a
project's findings are given in one place. Otherwise a check that
every save runs would write into the project at every save. Two
reviewers run at once would also take one ID. Because the agent
returns its findings unnumbered, reviewers of any kind may run in
parallel.

**Why a finding gets an ID at all.** A finding without an ID has no
place for its verdict. A rejected finding would then return at the
next run. A reader could also not tell why one reviewer's findings
are kept and another's are not. The forge keeps one mechanism for
every reviewer.

**Why the full check runs at a release and not at a save.** The full
check cost minutes and a walkthrough every time. The save therefore
keeps only the bookkeeping check, and the project's full conformance
belongs to the release.

**Why a release runs its checks before the renders.** A fix agreed at
the walkthrough, such as a new version of the intent or a changed
convention, must already be in the inputs the renders are made from.

**Why the light check has a model of its own.** It verifies
bookkeeping against the templates and the rules. It also runs at
every save.

**Why each check owns one concern.** The reason is not recorded.

**Why a check reads a rule at its owner.** The reason is not
recorded.

**Why a report holds findings only.** The reason is not recorded.

## A worked example

The principal saves a project with the slug `my-project`. Before the
commit, `/save` runs the `light` check on it through the `/check`
procedure, which first remakes the project's ledger.

The check finds a file in `sources/` that has no entry in the
project's index of sources, `sources/00-INDEX.md`. It returns one
finding with three parts:

- where it is: the index file;
- the rule it breaks: every source has an entry in the index, with
  the place in `CLAUDE.md` that owns the rule;
- the fix, in one sentence: add the missing entry.

The `/check` procedure gives the finding the next free finding ID of
`my-project`, files the report as a dated file in its `reviews/`
folder and remakes the ledger. Claude presents the finding and offers
a walkthrough. The save does not wait for it.

Suppose the principal rejects the finding at the walkthrough, and the
rejection is recorded as a decision. At the next save the `light`
check reads the ledger, sees the rejected finding and does not raise
it again.

Had the check found nothing, it would have returned "conforms", and
nothing would have been filed.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [The isolated reviewers](isolated-reviewers.md): what the three
  kinds of reviewer share, the model they run on among it.
- [Checks](../reference/checks.md): the checks and what each
  verifies.
- [Add a check](../extend/add-a-check.md): adding a check of one's
  own.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
