---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 6991015e393e8133
inputs:
  - .claude/skills/critic-contract/SKILL.md
  - projects/forge/10-intent.md#POS.0400
  - projects/forge/10-intent.md#POS.0410
  - projects/forge/10-intent.md#POS.0270
  - projects/forge/10-intent.md#POS.1140
  - CLAUDE.md#Isolated reviewers
---

# The critic

The critic is the reviewer that judges how well the documents of a
project are written, through one of two lenses, and never whether
the thinking in them is right. This page explains what a lens judges,
how a run works, what it produces and why there are two lenses. It is
for anyone who runs the critic, who adds a lens of their own, or who
weighs whether the forge's reviews can be trusted.

## What it is

The critic reads the artefacts of a project (the documents of the
chain, from the brief through the intent to every layer below it)
and judges their quality as documents. It does not judge the
substance of the principal's thinking. The principal is the person
whose thinking is being forged and who decides everything. Whether the
objective is the real problem, or what a plan rests on, belongs to the
challenger, a separate reviewer. If a document is sound but the
thinking in it is wrong, the critic says nothing.

The critic runs as an isolated subagent: a separate run of Claude
that sees nothing of the working conversation and reads every input
from disk itself. It did not take part in the drafting and is never
told what the drafter meant. It judges only what the documents say.

The critic works through a lens, that is one angle of judgement with
its own agent file. There are two lenses:

- `clarity`: reads each artefact on its own.
- `essence`: reads the chain, one adjacent pair at a time (brief to
  intent, intent to assignment, and every later layer to its
  parent).

For `essence`, Claude first distils the essence of the downstream
artefact in a few sentences, without looking at the upstream one.
Then it distils the upstream artefact the same way, and compares the
two. A finding of `essence` is a difference of essences, not of
texts. The lenses and their angles are listed in
[Critic lenses](../reference/critic-lenses.md).

A finding is one result of a reviewer: one defect of a document,
with where it is, what is wrong, why it matters and a suggested fix.
Every term of the forge is in the [Glossary](../reference/glossary.md).

## How it works

### What a run reads

You start a run by hand, naming the lens; how is described in
[Critique the documents](../use/critique-the-documents.md). Without a
target, the lens reads everything it reads by its definition: the
briefs, the intent, the threads, every layer below the intent,
the decisions, the ledger (the state of the project, made from its
documents when it is read) and every earlier report in `reviews/`. It
reads them and never changes them.

A target narrows the run:

- An artefact, named as the forge names it (such as `intent`): `clarity`
  reads that artefact, and `essence` reads that artefact against its
  parent.
- Any file of the project, named by its path: the lens reads it with
  the chain around it, and a work product (an output made with work
  of its own) with the specification beside it.

A transition between two layers is named by its downstream artefact.
Every layer has exactly one parent, so no arrow between two names is
ever typed. Where a file gives the lens nothing to work on, the report
says so and carries nothing else.

### The way of working

The contract that every lens shares sets these ways of working:

- **Regression first.** Every finding of the lens that has been marked
  resolved since its last run is tested again. Each is reported as
  verified or as reopened.
- **Known findings keep their ID.** A finding already filed is reported
  under the ID it has: still open, reopened or verified resolved.
- **Respect for rejected findings.** A finding the principal has
  rejected is not raised again.
- **New findings carry a severity and a category.** The severity is
  high, medium or low. The category comes from the lens.
- **Each artefact is judged against its own definition.** The
  definition is the file that says what an artefact of that kind is,
  and an artefact is never judged against another kind's definition.
- **Deliberate omissions are never defects.** The principal sets the
  direction. A missing list of stakeholders, a missing table of
  contents or absent priorities are not reported. A missing section
  that may be a delegation to the recipients is not reported either.
- **Testability is a recommendation.** Wording that is hard to test
  goes into the report's recommendations, never into a finding.
- **Sharp and few.** Five sharp findings beat twenty trivial ones. A
  finding is never invented to look thorough. A finding is never
  softened because the fix is inconvenient.
- **The fix of the document, not of the thinking.** The critic never
  edits an artefact and never proposes substance.

### What it produces

The lens returns one report in its final message and writes no file.
The report opens with a summary of what changed since the last run:

- the count of new findings;
- the findings verified resolved;
- the findings still open;
- the findings that have become obsolete.

The findings follow, each with its location, the issue, why it matters
and a suggested fix. Recommendations come after them; the principal may
ignore them without recording anything. A lens may add sections of its
own.

New findings in the report carry no ID. The `/critique` command gives
each new finding its ID and files the report, dated, in the project's
`reviews/` folder. A filed report is never changed. The findings are
then settled by walkthrough: Claude puts them to the principal one at a
time, and the principal gives a verdict on each. Rejecting a finding is
a legitimate outcome, not a failure of the critic.

## Why

**Why the critic is blind to the conversation.** The isolation is the
source of the reviewer's value: a reviewer that never saw what was
meant can only judge what was written.

**Why two lenses.** One critic hunted formalities and never guarded
the chain. `clarity` keeps the look at each document. `essence` guards
the chain itself: whether each layer still carries what its parent
says. `/release` offers `critique essence` once for this reason. It is
the one lens that guards what a release publishes, which is the drift
of the chain.

**Why a single file may be the target.** What Claude composes and the
principal judges deserves the isolated look as much as the chain does,
and a work product above all. The cost is a report that sometimes says
there was nothing to find.

**Why testability is only a recommendation.** Assignments are
deliberately high-level. Leaving the concrete detail to the recipients
is a legitimate outcome, not a defect.

**Why every finding gets an ID.** A finding without an ID has no place
for its verdict. A rejected one would then come back at the next run.

**Why the command gives the IDs, never the lens.** The IDs of a
project's findings are given in one place. Two reviewers run at once
would otherwise take the same ID. Because the lens returns its findings
unnumbered, reviewers of any kind may run in parallel.

**Why a run happens only on the principal's word.** A run costs tokens,
and what is spent is the principal's to decide. There is no other
reason.

**Why regression comes first, and why sharp and few.** The reason is
not recorded.

## A worked example

A project has an intent with a group of items about onboarding. A run
of `clarity` with the target `intent` finds that two items there use
"account" for two different things. It returns this finding, without
an ID:

- **Headline:** [medium] [category of the lens] "Account" names two
  different things in one group.
- **Location:** `10-intent.md`, the onboarding group, two of its
  items.
- **Issue:** one item uses "account" for a person's login, the other
  for a customer organisation.
- **Why it matters:** a reader cannot tell which one an item that
  follows refers to.
- **Suggested fix:** keep "account" for the login and name the
  organisation "customer" throughout.

`/critique` files the report and gives the finding the next free ID,
`FND.NNNN`. In the walkthrough the principal accepts it and the intent
is reworded. At the next run of `clarity`, the lens tests the finding
again first and reports it as verified resolved.

A run of `clarity` would not report as a finding that the onboarding
group lacks a list of stakeholders, nor that an item is hard to test.
The first may be a deliberate choice of the principal. The second
belongs among the recommendations.

## See also

- [Critique the documents](../use/critique-the-documents.md): running a lens.
- [Critic lenses](../reference/critic-lenses.md): the lenses and their angles.
- [Add a critic lens](../extend/add-a-critic-lens.md): adding a lens of one's own.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
