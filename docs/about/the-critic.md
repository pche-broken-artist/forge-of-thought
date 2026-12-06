---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 0da8ecf6558ffaeb
inputs:
  - .claude/skills/critic-contract/SKILL.md
  - projects/forge/10-intent.md#POS.0400
  - projects/forge/10-intent.md#POS.0410
  - projects/forge/10-intent.md#POS.0270
  - projects/forge/10-intent.md#POS.1140
  - CLAUDE.md#Isolated reviewers
---

# The critic

The critic is the reviewer that judges how well the artefacts of a
project are written as documents. It never judges whether the thinking
in them is right. This page explains what a critic lens looks at, how a
run works, what it produces and why there are two lenses. It is for
anyone who uses the critic, adds a lens of their own or weighs whether
the forge reviews its documents soundly.

## What it is

The critic is an isolated subagent. A subagent is a separate run of
Claude with its own context. It sees nothing of the working
conversation and reads every input from disk in its own run. The
artefacts are the documents of the chain: the briefs, the intent and
every layer below it that the project has. The critic reads them for
their quality as documents. The substance of the thinking belongs to
the challengers: whether the objective is the real problem, what the
plan assumes, what it does to the organisation. Where a document is
sound but the thinking behind it is wrong, the critic says nothing.

The critic reads through a lens. Each lens is one agent with one angle,
and every lens shares one contract that says what all of them do. There
are two lenses:

- `clarity`: reads each artefact on its own.
- `essence`: reads the chain. For every adjacent pair (brief to intent,
  intent to assignment, every later layer to its parent) it first
  distils the essence of the downstream artefact in a few sentences,
  blind, then the essence of the upstream one the same way, and
  compares the two. A finding of `essence` is a difference of essences,
  not of texts.

The lenses and their angles are listed in
[Critic lenses](../reference/critic-lenses.md). Every term of the forge
has one line in the [Glossary](../reference/glossary.md).

The critic runs only when the principal starts it by hand. The
principal is the person whose thinking is forged, and the final
authority on every document. No save runs the critic. A release offers
the `essence` lens once and runs no reviewer on its own. How to start a
run is shown in [Critique the documents](../use/critique-the-documents.md).

## How it works

### The target

A run may take a target, and the target narrows it.

- An artefact named as `/forge` names it (such as `intent`): `clarity`
  reads that artefact, and `essence` reads that artefact against its
  parent. A transition is addressed by its downstream artefact, because
  every layer has exactly one parent.
- Any file of the project, named by its path: the file is read with the
  chain around it, and a work product is read with its specification.
  Where the file gives the lens nothing to work on, the report says so
  and carries nothing else.
- No target: the lens reads everything it reads.

### The way of working

- **Regression first.** Before anything new, the lens re-tests every
  finding of its own that was marked resolved since its last run. It
  reports each one as verified or reopened. A filed finding is always
  reported under the ID it already has: still open, reopened or verified
  resolved.
- **Respect for rejected findings.** A finding the principal rejected
  is not raised again. Rejection is a legitimate outcome, not a failure.
- **Sharp and few.** A few sharp findings are worth more than many
  trivial ones. A lens never invents a finding to look thorough, and
  never softens one because the fix is inconvenient.
- **Each artefact against its own definition.** The definition of an
  artefact says what that artefact is and owns its rules. The lens
  judges an artefact by its own definition, never by another's.
- **Deliberate omissions are never defects.** An assignment stays
  high-level on purpose, and its recipients are taken to be competent
  and senior. Completeness is the test, not brevity. A missing section
  may be a deliberate delegation to the recipients. So the lens never
  reports as a defect a missing stakeholder list, a RACI, an impact
  analysis, a decomposition, a table of contents or absent priorities.
  In a solution design it never reports a choice said to have had no
  real alternative, or a section deleted because it was empty.
- **Testability is a recommendation.** Wording that is hard to test is
  put among the recommendations, never raised as a finding.
- **The document, not the substance.** The lens never edits an artefact
  and never proposes substance. It proposes the fix of the document.

### Who numbers and files

The lens writes no file. It returns its report in its last message,
with its new findings unnumbered. The `/critique` command then gives
each new finding its ID and files the report as an immutable, dated
record in the project's `reviews/` folder. The findings are then
settled by walkthrough. A walkthrough works a list one item per
message, each item closed by the principal's verdict.

## What it produces

One report per run, in English. It holds:

- a delta summary: how many findings are new, which earlier ones were
  verified resolved, which are still open and which have become
  obsolete;
- the findings, each with a severity (high, medium or low), a category
  from the lens, a one-line headline, its location, the issue, why it
  matters and a suggested fix;
- recommendations, which are not findings: wording that is hard to
  test, groups that overlap, items that could be split. The principal
  may ignore them without recording anything;
- any sections of the lens's own.

The state of each finding is kept in records, and the ledger is made
from them. The ledger is the project's one source of truth for state,
built from the documents whenever it is read.

## Why

**Why two lenses.** One critic hunted formalities and never guarded the
chain. So `clarity` reads each artefact for itself, and `essence`
guards the drift between one layer and the next. Because `essence` is
the one lens that guards what a release publishes, it is the lens a
release offers.

**Why the critic is blind.** It never sees the working conversation,
and it is never told what the drafter intended. That blindness is the
source of its value: it judges only what the documents say.

**Why any file may be the target.** What Claude composes and the
principal judges, a work product above all, deserves the isolated look
as much as the chain. The cost is a report that sometimes says there
was nothing to find.

**Why testability is only a recommendation.** Assignments are
deliberately high-level, and delegating the concrete detail to the
recipients is a legitimate outcome.

**Why the command gives the IDs and never the lens.** The IDs of a
project's findings are given in one place. Two reviewers run at once
would otherwise take the same ID. Because the lens returns its findings
unnumbered and the command numbers them, reviewers of any kind may run
in parallel. A finding needs an ID so that its verdict has a place.
Without one, a rejected finding would return at the next run.

**Why the principal starts every run.** A run costs tokens, and what is
spent is the principal's to decide. There is no other reason.

**Why regression comes first.** The reason is not recorded.

**Why few sharp findings.** The contract states that five sharp
findings beat twenty trivial ones. A reason beyond that is not
recorded.

## A worked example

The `clarity` lens reads the intent of a project with the placeholder
slug `example-project`. One item of the intent says "the platform" and
a later one says "the system" for what appears to be the same thing.
Nothing in the document says whether they are one thing or two.

The lens returns a finding with no ID:

- severity: medium, with a category from the lens;
- headline: one thing named two ways in the intent;
- location: the intent, the two items by their IDs;
- issue: "the platform" and "the system" are used for what appears to
  be one thing, and the text never says so;
- why it matters: a recipient cannot tell whether one or two things
  are meant;
- suggested fix: use one name throughout, or say how the two differ.

The lens does not ask whether a platform is the right answer. That is
substance, and it belongs to the challengers. `/critique` gives the
finding the project's next finding ID and files the report. The
principal then accepts, modifies or rejects it in the walkthrough. If
the principal rejects it, no later run raises it again.

## See also

- [Critique the documents](../use/critique-the-documents.md): running a
  lens.
- [Critic lenses](../reference/critic-lenses.md): the lenses and their
  angles.
- [Add a critic lens](../extend/add-a-critic-lens.md): adding a lens of
  one's own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
