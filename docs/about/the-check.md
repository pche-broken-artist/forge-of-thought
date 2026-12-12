---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: faf02d01a0b663c5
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

A check is a reviewer that verifies whether the files of a project, or
of the engine, follow the current conventions of the forge. This page
explains what a check verifies, why it changes nothing, who files its
report and which check runs when. It is written for anyone who uses
the forge, extends it or evaluates it.

## What it is

A check is one of the three kinds of reviewer of the forge, beside the
critic and the challengers. Like them, it runs as an isolated
subagent: a separate agent that Claude launches, which sees nothing of
the working conversation and reads every file it needs from disk. What
the three kinds share is set out in
[The isolated reviewers](isolated-reviewers.md).

The subject of a check is mechanical conformance. It asks whether the
files of its target follow the current conventions of the engine, as
`CLAUDE.md` and the templates in `templates/` state them. It never
judges substance, which belongs to the challengers. It never judges
the quality of a document, which belongs to the critic. A document
that is wrong or unclear but conforms gets no word from a check.

Each check owns one concern, and no check owns another's. The light
check, for example, verifies bookkeeping:

- front-matter and history companions;
- the ledger's own reports;
- dependencies;
- the indexes of `sources/` and `research/`.

The ledger is the one file that states where a project stands, built
from its documents by a script. This and every other term of the forge
is given in one line in the [Glossary](../reference/glossary.md). What
each check verifies is listed in [Checks](../reference/checks.md).

A check is advisory. Nothing it finds blocks a save or a release.

## How it works

### The target and the rules

A check takes as its target a project by its path, or the engine by
its root. Which of the two it takes is said in its own file.

The rules a check verifies have owners: `CLAUDE.md`, a template, or a
position of the forge's own intent. The check reads each rule at its
owner. Its file names the owner of each rule and never restates the
rule.

### Read-only

A check changes nothing. It writes no document, no ledger and no
index. Every fix is applied afterwards, on the principal's word, after
a walkthrough. The principal is the person whose thinking is being
forged and who decides every change. A walkthrough is the way the
forge works a list of items with the principal: one item at a time,
each settled by a verdict.

Pure bookkeeping is the one thing a check may mark for quick handling.
A header field the template does not have, or a missing field of an
index entry, may be marked "immediate fix". Claude then offers all such
fixes at once as one step, and applies them on the principal's word.

### Findings only

A check reports only what does not conform. What conforms is not
reported, under no label.

Some states are a fact and not a finding, where the check's own file
says so. A project without a repository is one such state. A check
reports such a fact once, in one line.

Every finding is precise:

- **Where:** the file and the line, or a range of lines.
- **Rule:** the rule it breaks, with the owner of that rule.
- **Fix:** one proposed fix in a sentence.

The findings are ranked by severity. What would mislead or break first
comes first, never the order in which the check found them.

### Known findings

Before it reports, a check reads the findings of its target's ledger
and its own earlier reports. A finding already filed is reported under
the ID it has, as still open or reopened. A finding that a decision
rejected is not raised again. At most it is named once as a fact,
with the decision cited.

### Who files the report

The check returns its report and writes no file. The `/check` command
files it, and only when it has findings. A report that says "conforms"
is filed nowhere.

When there are findings, the command files the report into the
project's `reviews/` folder under the date and the name of the check.
It gives each new finding the next free finding ID of the project. It
files one report at a time, so that no ID is given twice. Then it
remakes the ledger, presents the report and offers a walkthrough of
the findings.

How you run a check yourself is shown in
[Check conformance](../use/check-conformance.md).

### Which check runs when

Which checks run together is decided by the command that calls them.
Checks never call each other.

- **`/save`** runs the light check on every repository it saves,
  unless you give `--quick`, which leaves the light check out.
- **`/release`** of a project runs the light check and the project
  check on it.
- **`/release`** of the engine runs the engine check on the engine
  root, and the light and project checks on the forge's own project.
- **Any other check** runs only on the principal's word.

A release runs its checks before it regenerates its renders. Claude
never runs a check on its own judgement. Bare `/check` lists the
checks and recommends one, as a recommendation and never a gate.

### The model a check runs on

The light check runs on a model of its own, named in its file. Every
other check runs on the session model, as the other reviewers do. The
session is the running conversation with Claude, and the session model
is the one model it runs on. The principal may ask for the light check
on the session model at a run.

## Why

**Why the light check has a model of its own.** It verifies
bookkeeping against the templates and the rules, and it runs at every
save.

**Why the full check belongs to the release and not the save.** The
full check cost minutes and a walkthrough every time it ran.

**Why a release runs its checks before its renders.** A fix agreed in
the walkthrough, such as a new version of the intent or a changed
convention, is then already in the inputs the renders are made from.

**Why the command files the report and not the check.** The IDs of a
project's findings are then given in one place. A check that every
save runs would otherwise write into the project at every save. Two
reviewers run at once would otherwise take the same ID. Because the
command numbers and files each report, reviewers of any kind may run
in parallel.

**Why every finding carries an ID.** A finding without an ID has no
place for its verdict. A rejected finding would then return at the
next run. A reader could also not tell why one reviewer's findings are
kept and another's are not. A check's findings are therefore filed as
every reviewer's are, so that there is one mechanism for every
reviewer.

**Why each check owns one concern.** The reason is not recorded.

**Why a check reads each rule at its owner.** The reason is not
recorded.

**Why a report holds findings only.** The reason is not recorded.

## A worked example

You save a project called `example-project` with `/save`.

1. Claude remakes the project's ledger and launches the light check
   on the project.
2. The light check finds an entry of `sources/00-INDEX.md` without its
   `Date` field. It returns one finding: the file and line, the rule
   with its owner (the index template), and the fix "immediate fix:
   add the `Date` field". It writes nothing.
3. The `/check` command files the report in the project's `reviews/`
   folder and gives the finding the next free finding ID. It remakes
   the ledger and shows you the report.
4. Claude offers the immediate fix as one step. You say yes, and the
   field is added.

Had the light check found nothing, its report would have said
"conforms" and nothing would have been filed. Had you left the finding
open, the next run would report it again under the ID it already has.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [The isolated reviewers](isolated-reviewers.md): what the three kinds
  of reviewer share, the model they run on among it.
- [Checks](../reference/checks.md): the checks and what each verifies.
- [Add a check](../extend/add-a-check.md): adding a check of one's own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
