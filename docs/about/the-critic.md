---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 77612e04ace690cb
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
project are written as documents, never whether the thinking in them
is right. This page explains what a critic lens looks at, how it
works, what it hands back and why the critic has two lenses. It is
for anyone who uses the forge, extends it with a lens of their own,
or weighs whether to adopt it.

## What it is

The critic reads the artefacts of the chain. An artefact is one of
the versioned documents the principal composes: the brief, the
intent, the assignment and any layer below. The principal is the
person whose thinking is being forged and who has the final word on
all content.

Its subject is the quality of those artefacts as documents. The
substance of the thinking is not its subject. Whether the objective
is the real problem, what assumptions a plan rests on, what it does
to an organisation: these belong to the challenger, the other kind of
reviewer. Where a document is sound but the thinking is wrong, the
critic says nothing.

The critic runs as an isolated subagent. A subagent is a separate
run of Claude with its own context. This one never sees the working
conversation, and it is not told what the drafter intended. It judges
only what the documents say. That blindness is the source of its
value.

It always reads through a lens. A lens is one angle of reading, with
its own agent file and its own categories of finding. There are two:

- `clarity`: reads each artefact on its own.
- `essence`: reads the chain. For every adjacent pair of artefacts
  (brief and intent, intent and assignment, every later layer and the
  one above it) it first distils, blind, the essence of the lower
  artefact in a few sentences, then that of the upper one the same
  way, and compares the two. Its finding is a difference of essences,
  not of texts.

The lenses and their angles are listed in
[Critic lenses](../reference/critic-lenses.md). What one lens shares
with every other is written once, in the critic's contract
(`.claude/skills/critic-contract/SKILL.md`). A lens adds only its own
Lens section to it. That section may narrow what is read or make a
shared rule stricter, never replace one.

Its findings are advisory. The principal decides on each one, and
"rejected" is a legitimate outcome, not a failure.

## How it works

The principal starts a run by hand, naming the lens. How a run is
started is the page
[Critique the documents](../use/critique-the-documents.md). A
reviewer runs on the principal's word alone, because a run costs
tokens and what is spent is his to decide.

**The target.** Without a target, a lens reads everything it reads.
A target narrows the run:

- An artefact named by its state: `clarity` then reads that
  artefact, and `essence` reads that artefact against its parent. A
  transition is addressed by its lower artefact, since every layer
  has exactly one parent.
- Any file of the project named by its path: the file is read with
  the chain around it, and a work product with its specification.

Where the target gives the lens nothing to work on, the report says
so and carries nothing else.

**The inputs.** A lens reads, and never modifies, the whole chain:
the briefs, the intent, the threads, every layer below the intent,
the decisions, the ledger, and every earlier report. The ledger is
the one place that holds the state of a project, made from its
documents when it is read.

**The way of working.** A lens works in this order and by these
rules:

1. **Regression first.** Every finding of its own lens marked
   resolved since its last run is tested again. Each is reported as
   verified or reopened. A filed finding is always reported under the
   ID it already has: still open, reopened or verified resolved.
2. **Rejected findings are respected.** A finding the principal has
   rejected is not raised again.
3. **New findings.** Each carries a severity (high, medium or low)
   and a category of the lens.
4. **Each artefact against its own definition.** The definition of
   an artefact is the file that says what that artefact is and owns
   its rules. An artefact is judged against its own definition,
   never against another's.
5. **Deliberate omissions are never defects.** A missing section may
   be a delegation to the recipients. An assignment is not faulted for
   lacking stakeholder lists, a responsibility matrix, an impact
   analysis, a table of contents or priorities. A solution design is
   not faulted for a choice said to have had no real alternative, or
   for a section deleted because it was empty. A SAD is not faulted
   for an element held by a layer above that it cites by ID, or for a
   decision cited by its ID without its wording.
6. **Testability is a recommendation.** Wording that is hard to test
   goes into the report's recommendations, never into a finding.
7. **Sharp and few.** Five sharp findings beat twenty trivial ones.
   A lens never invents findings to appear thorough. It never softens
   a finding because the fix is inconvenient.
8. **The fix of the document, not of the thinking.** A lens never
   edits an artefact and never proposes substance. It proposes how
   the document should be fixed.

**What it produces.** The lens returns its report in its last
message and writes no file. In the report, a new finding has no ID,
and a known finding is named by the ID it has. The command then
numbers the new findings and files the report in the project's
`reviews/` folder as an immutable, dated file. Each finding of the
report names:

- its severity, its category and a one-line headline;
- its location (file, section or item);
- the issue;
- why it matters;
- the suggested fix.

Besides the findings, the report has a summary of what is new,
verified resolved, still open and newly obsolete, and a section of
recommendations that are not findings. The principal settles the
findings in a walkthrough. A walkthrough is the forge's way of taking
a list one item per message, each closed by the principal's verdict.

## Why

**Why two lenses.** One critic used to do the whole job, and it
hunted formalities and never guarded the chain. So `clarity` keeps
the reading of each artefact on its own, and `essence` guards what
gets lost or changed from one layer to the next.

**Why a file may be the target.** What Claude composes and the
principal judges, a work product above all, deserves the isolated
look as much as the chain does. The cost is a report that sometimes
says there was nothing to find.

**Why testability is only a recommendation.** Assignments are
deliberately high-level. Handing the concretisation to the recipients
is a legitimate outcome.

**Why the command gives the IDs, never the lens.** The IDs of a
project's findings are given in one place. Two reviewers run at once
would otherwise take one ID. Because the lens returns its findings
unnumbered and the command numbers them, reviewers of any kind may
run in parallel. A finding without an ID would also have no place for
its verdict, so a rejected one would return at the next run.

**Why regression comes first.** The reason is not recorded.

**Why few sharp findings.** The rule is stated as a preference of
five sharp findings over twenty trivial ones; the reason behind it is
not recorded.

## A worked example

Suppose a lens `clarity` runs on the intent of a project
`<project-slug>`. In item `REQ.0130` the intent calls one group of
people "the operators" and two items later "the run team", and
nothing says whether they are the same group. The lens returns a
finding without an ID:

- **Headline:** medium, a category of the lens: one group of people
  under two names.
- **Location:** `10-intent.md`, item `REQ.0130` and the item two
  below it.
- **Issue:** the two names may mean one group or two.
- **Why it matters:** a recipient cannot tell who is meant, and the
  layers below may split one group into two.
- **Suggested fix:** use one name throughout, or say in the item
  that the two are different.

The lens does not ask whether the group is the right one to involve:
that is substance, and the challenger's. The command gives the finding
its ID and files the report. At the next run, if the principal had
the wording fixed and the finding marked resolved, the lens tests it
first and reports it as verified or reopened.

## See also

- [Critique the documents](../use/critique-the-documents.md): running
  a lens.
- [Critic lenses](../reference/critic-lenses.md): the lenses and their
  angles.
- [Add a critic lens](../extend/add-a-critic-lens.md): adding a lens of
  one's own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
