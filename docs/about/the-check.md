---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 97cb6908fb15f147
inputs:
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
  - projects/forge/10-intent.md#POS.0540
  - projects/forge/10-intent.md#POS.0570
  - projects/forge/10-intent.md#POS.1140
---

# The check

A check is a reviewer that verifies whether the files of a project, or
of the engine, follow the current conventions of the forge. This page
explains what a check verifies, why it changes nothing, who files its
report and which checks run when. It is for anyone who runs the forge,
extends it with a check of their own, or weighs how its conformance is
kept.

## What it is

A check verifies mechanical conformance. It asks whether the files of
its target follow the current conventions of the engine, as set down in
`CLAUDE.md` and in `templates/`.

A check never judges substance and never judges the quality of a
document. Substance belongs to the challengers, and the quality of a
document belongs to the critic. A document that is wrong or unclear but
conforms gets no word from a check. A rule worth tightening is a matter
for the intent (the artefact that states what the forge wants), not for
a check.

Each check owns one concern, and no check owns another's. The checks
the forge has, and what each verifies, are listed in
[Checks](../reference/checks.md). Among them:

- `light`: the bookkeeping that a save needs, such as front-matter
  against its history companion, dependencies and resource indexes.
- `project`: the structure of a project, its IDs, language,
  immutable documents, recipes and renders.
- `engine`: the core of the engine against itself and against the
  forge's own intent.

A check reads each rule it verifies at the rule's owner: `CLAUDE.md`, a
template or a position of the forge intent. Its own file names the owner
of each rule and never restates the rule.

A check is one kind of isolated reviewer: a subagent (a separate agent
that Claude launches and that sees nothing of the conversation) which
reads every input from disk in its own run. What the three kinds of
reviewer share, the model they run on among it, is said in
[The isolated reviewers](isolated-reviewers.md).

## How it works

### Running a check

The `/check` command runs a check, as
[Check conformance](../use/check-conformance.md) shows step by step.
Bare `/check` lists the checks and recommends which fits the moment.
`/check <name> [slug]` runs one. Before it launches the check, Claude
remakes the target's ledger (the file of the project's state, built from
its documents when it is read), so that the check reads a current one.
It then launches the check on the model that the check's own file names,
with the target and nothing else. Several checks on one target may run
at once.

### Read-only

A check changes nothing: not a document, not the ledger, not an index.
It returns its report as its answer and writes no file. Every fix is
applied afterwards by Claude, on the word of the principal (the person
whose thinking is being forged, who has the final say on all content).

### What a report holds

A report holds findings only. What conforms is not reported under any
label. Where a check's own file says that a state is a fact and not a
finding, the report names it once as a fact.

Every finding is precise. It carries:

- where: the file and the line, or a range of lines;
- the rule it breaks, with the rule's owner;
- one proposed fix in a sentence.

Findings are ranked by severity: what would mislead or break first
comes first, never the order in which they were found. A fix that is
pure bookkeeping, such as a missing field of an index entry, may be
marked "immediate fix", so that Claude can offer it at once.

### Known findings

Before it reports, a check reads the findings table of the target's
ledger and its own earlier reports. A finding already filed is reported
under the ID it has, as still open or reopened. A finding the principal
has rejected, recorded by a decision, is not raised again. At most it is
named once as a fact, with the decision cited.

### Who files the report

The `/check` command files the report, never the check. It files a
report only when the report has findings. A report that says "conforms"
is filed nowhere.

Claude files reports one at a time. It writes each into the target
project's `reviews/` as a dated file, the check's text word for word,
and gives each new finding the next free `FND` ID of the project. It
then remakes the ledger, presents the report to the principal and
offers the immediate fixes as one step. It ends by offering a
walkthrough (the forge's way of working a list one item per message,
each closed with a verdict) of the remaining findings.

The documentation run also files, as a check's report, what it cannot
place: see [The documentation](the-documentation.md).

### Advisory

Nothing a check finds blocks anything. What becomes of a finding is
decided at the walkthrough by the principal. A finding may be parked,
and a release may go on with a finding parked.

### Who runs which check

The composition of checks belongs to the caller. Checks never call each
other.

- `/save` runs the `light` check on every repository it saves, unless
  it is told otherwise with `--quick`.
- `/release` runs `light` and `project` on a project. For the engine it
  runs `engine` on the engine root, and `light` and `project` on the
  forge's own project. It reports the result always, even when clean.
- Every other check runs only on the principal's word. No check runs on
  Claude's own judgement.

## Why

- **One mechanism for every reviewer.** A check runs on the same
  mechanism as the critic and the challenger: a contract shared by all
  checks, one agent per check, a roster and a run by hand.
- **Read-only and advisory.** A check reports and proposes, and the
  principal decides what is fixed.
- **Findings get IDs.** A finding without an ID has no place for its
  verdict. A rejected finding would then return at the next run, and a
  user could not tell why one reviewer's findings are kept and
  another's are not.
- **The command files, not the check.** The IDs of a project's findings
  are given in one place. A check that every save runs would otherwise
  write into the project at every save. Two reviewers run at once would
  otherwise take one ID. Because the check returns its findings
  unnumbered and the command numbers and files them, reviewers of any
  kind may run in parallel.
- **The light check at the save, the full ones at the release.** The
  full check left the save because it cost minutes and a walkthrough
  every time.
- **The checks before the renders.** A release runs its checks before
  it regenerates its renders, so that a fix made at the walkthrough is
  already in the inputs the renders are made from.
- **A stale render is never a finding.** The release regenerates the
  README and the release notes anyway, so such a finding was void at
  every release and noise everywhere else. The state map of `/forge`
  shows staleness instead.
- **One concern per check, rules read at their owners, findings
  only.** The reason is not recorded.

## A worked example

You save a project with the slug `my-project`. Before the commit,
`/save` runs the `light` check on it.

1. Claude remakes the ledger of `my-project` and launches the `light`
   check with the project's path.
2. The check reads the project and finds one thing: an entry of
   `sources/00-INDEX.md` lacks one of the fields its template gives.
   It returns a report of one finding. The finding names the file and
   line, the rule and its owner, and the fix, marked "immediate fix".
3. Because the report has a finding, Claude files it as
   `reviews/2026-12-04-check-light.md` in `my-project` and gives the
   finding the next free ID, say `FND.0130`.
4. Claude shows the report and offers the immediate fix as one step.
   On the principal's word it adds the field, and the finding is
   resolved.
5. The save goes on. Had the principal parked the finding, the save
   would have gone on all the same.

Had the check found nothing, its report would have said "conforms" and
nothing would have been filed.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [The isolated reviewers](isolated-reviewers.md): what the three kinds
  of reviewer share, the model they run on among it.
- [Checks](../reference/checks.md): the checks and what each verifies.
- [Add a check](../extend/add-a-check.md): adding a check of one's own.
- [The documentation](the-documentation.md): the documentation run,
  which files what it cannot place as a check's report.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter
names; never edited by hand.
