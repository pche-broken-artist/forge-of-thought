---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: c0943435acdcfcdc
inputs:
  - .claude/skills/forge/states/assignment.md
  - templates/assignment.md
  - projects/forge/10-intent.md#POS.0130
  - projects/forge/10-intent.md#Structure and style of an assignment
  - projects/forge/10-intent.md#POS.0250
  - projects/forge/10-intent.md#POS.1350
  - projects/forge/10-intent.md#REJ.0050
  - projects/forge/10-intent.md#REJ.0060
  - projects/forge/10-intent.md#REJ.0120
  - projects/forge/10-intent.md#REJ.0540
---

# The assignment

The assignment is the document of the chain that hands the intent
over to the people who are to act on it. This page explains what
makes an assignment complete, where assigning ends and solving
begins, how its items are worded and why it is built that way. It is
for anyone who writes assignments with the forge and for anyone
weighing whether the forge suits them.

## What it is

The assignment is the file `20-assignment.md` of a project. It
carries the in-scope substance of the intent to the recipients,
complete and precise. The intent is the document where the
principal's thinking is held (the principal is the person whose
thinking is being forged). The recipients are whoever is to act on
the assignment: a team, colleagues, or the principal's own later
self.

The aim is that the recipients can act without the principal in the
room. They learn five things:

- who they are;
- what must be true at the end;
- what is theirs to decide and bring back;
- what they shall not do;
- what the principal has left open on purpose.

They also learn why the end is wanted, well enough to act rightly
where the plan no longer fits.

The assignment is versioned. Its history lives in a companion file,
`20-assignment.history.md`, never in the assignment itself.

## Who writes and reads it

The principal and Claude write it together. The substance is the
principal's: what is assigned, to whom, and what is left open.
The wording is Claude's, in the Requirement style described below
(Claude is the AI model the forge runs on).

The recipients read it. The template marks its audience as
`recipients`.

## Made from

The assignment is made from three inputs:

- the intent, read together with the project's threads (a thread is
  one matter set aside to be taken up later);
- the decisions of the project (the principal's decisions with their
  reasons);
- the ledger (the record of the project's state, built from the
  documents whenever it is read).

Nothing in the assignment is meant to come from anywhere else. Where
the intent is silent, Claude raises an open question rather than
filling the gap. A change of substance asked for in the assignment
goes into the intent first, and the assignment follows. Only a
change of wording is made in the assignment directly.

## What it holds

The template `templates/assignment.md` gives the sections, in this
order:

- **Purpose & Context**: why the assignment exists and what the
  reader needs in order to act, as narrative.
- **Objective**: what must be true at the end, as narrative.
- **Scope**: what is in scope, and the out-of-scope items (`OOS`).
- **Requirements**: the requirement items (`REQ`), grouped under
  plain headings where clusters emerge.
- **Constraints**: deliberate boundaries the recipients respect and
  do not challenge (`CON`).
- **Assumptions**: what the requirements rest on and what must stay
  true (`ASM`).
- **Deliverables**: what the recipients bring back (`DEL`).
- **Open Questions**: each with its owner (`TBC`). A question the
  recipients own is part of the assignment: they decide and report
  back.
- **Success Criteria**: optional (`SCR`).
- **Terms**: the prefixes and terms the document actually uses.

Narrative stands only in Purpose & Context and in Objective.
Everything else is an item with a stable ID. A group is a plain
heading with no ID of its own. For why every item carries an ID, see
[Stable IDs](stable-ids.md).

### How an item is worded

The full rule set is
[Requirement style and Story style](../reference/requirement-style.md).
In outline:

- An item is an obligation in the indicative. It is never a
  conditional, a permission or a wish, and never MoSCoW wording.
- In English the obligation is **shall** and **shall not**, strictly.
- An artefact in another language uses that language's own verb of
  obligation, under the same rule of kind. The forge names no word of
  any other language. Which language an artefact is written in is
  explained in [Languages](languages.md).
- An item carries no priority. Everything in an assignment is
  essential. An exception carries a note reading *optional*.
- Each item covers one idea, is written once, and is written in
  full, correct sentences.
- Testability is recommended, not required. Handing the
  concretisation to the recipients through a deliverable is a
  legitimate outcome.
- Success criteria are wanted but not compulsory. They may be
  delegated to the recipients as a deliverable.
- An out-of-scope item or a "do not" ranks equally with a positive
  requirement.
- A defined term is capitalised in item text, so that the reader
  knows to look it up in Terms.
- An item does not depend on an external link to be understood,
  agreed or later tested.

### A worked example

A generic group of requirements, taken from no project, shows the
shape:

```markdown
### Address changes
- **REQ.0010** The Service shall keep a record of every change to a
  Customer's address.
- **REQ.0020** The Service shall not delete a recorded address
  change.
- **REQ.0030** The Service shall show a Customer the last five
  address changes. *optional*
```

Each item is one obligation, worded with "shall" or "shall not".
"Service" and "Customer" are capitalised because they are defined in
the Terms section. The third item is the one exception to "everything
is essential", and it says so by its note.

## Complete when

An assignment is complete when nothing the recipients would need is
left to assumption. A matter that is delegated, or left open on
purpose, is complete. A matter passed over in silence is not.
Leaving a matter out is legitimate only as an explicit delegation:
a deliverable (`DEL`) or an open question (`TBC`). Nothing is
omitted for the sake of brevity.

There is no size target in either direction. Length is whatever
fidelity to the intent requires.

The boundary of an assignment is the kind of content, never its
amount. An assignment assigns; it does not solve. Machinery of
executing delivery belongs to the recipients. Any apparatus (a
stakeholder matrix, an impact analysis, a table of contents) may
still appear where the principal judges it part of setting
direction. The defect is excess of the wrong kind, that is, solving
instead of assigning. Length as such is never the defect.

## How it is found

The assignment is found in a joint pass of the principal and Claude,
in three phases. No new kind of interview is used.

1. **Questions up front.** Claude asks, one question per message,
   only what belongs to the principal and the intent does not
   answer: who the recipients are, what is delegated and what
   specified, whether success criteria are present, delegated or
   deliberately absent, what is later. Where the intent answers
   everything, there are no questions. A question on substance the
   intent has not settled means the intent is not ready, and the work
   returns to it.
2. **The recast.** Claude writes the whole draft from the intent.
   Beside it Claude makes a provenance map: each group, its items,
   and the positions of the intent they came from. The provenance map
   also lists the in-scope positions that landed nowhere and the
   items that came from no position; both lists are meant to be
   empty. The provenance map is a tool of the pass, not part of the
   assignment.
3. **The walkthrough by group.** A walkthrough is the forge's way of
   working a list with the principal one item at a time, each closed
   by his verdict. Here one item of the walkthrough is one group: what
   it covers, which positions it came from, what in it is delegated
   or open, what is optional or later. The principal gives one verdict
   per group. A question on a single item is settled before moving on.

After the pass, Claude offers `/critique essence`, an independent
review that tests the assignment for drift from the intent. It is
never run without the principal's word.

When the intent later changes, the pass runs again on what changed,
and the provenance map shows what the change touched. The pass as a
procedure is [Distil an assignment](../use/distil-an-assignment.md).

## Why

**Why complete and self-contained.** The recipients are to act
without the principal in the room. A silent omission leaves them to
guess, so it is treated as a defect. A deliberate delegation tells
them the matter is theirs, so it is not.

**Why the boundary is kind, not amount.** What keeps a document an
assignment is that it sets direction and leaves solving to the
recipients. A size limit would cut substance the recipients need,
while still letting a short document solve instead of assign. The
goal is to have the assignment right, not short.

**Why items with stable IDs.** An item with a stable ID can be cited,
reviewed, traced into the layer below and changed one at a time.
Prose cannot be pointed at.

**Why an obligation in the indicative.** An obligation in the
indicative is testable and binds. A conditional, a permission or a
wish leaves the recipient to guess what is required. MoSCoW wording
puts a priority where completeness belongs.

**Why no priorities.** Everything in an assignment is essential, and
an exception is marked as *optional* on its item. Priority tags on
items (such as `critical`, `important`, `nice-to-have`) were
considered and rejected. The reason for that rejection is not
recorded.

**Why the verb follows the language of the artefact.** Keeping
"shall" in an artefact of every language and turning it into the
language's own verb by a render was rejected, for three reasons:

- one requirement would exist in two wordings;
- every render would need a translation;
- the document the stakeholders approve would not be the one the
  chain holds.

**Why one template.** Separate templates per genre of assignment
were rejected in favour of one universal template with optional
sections. The purpose is that everything arriving from the principal
has a consistent shape.

**Why a joint pass of three phases.** A verdict on each item would be
ceremony, because most items are craft derived from the intent.
Reading the whole draft without a provenance map shows what is
there, not what is missing. The provenance map and the walkthrough by
group let dozens of items pass in a handful of messages with nothing
skipped and the origin of each visible.

**Why the name.** The name "assignment" was kept deliberately. It
does not preclude further layers below it. "Charter" was rejected,
because it carries project-management ceremony and implies a
project, which many assignments are not. "Mandate" was rejected
outright by the principal; the reason is not recorded.

## See also

- [Distil an assignment](../use/distil-an-assignment.md): the joint
  pass as a procedure.
- [Stable IDs](stable-ids.md): why every item carries an ID.
- [Languages](languages.md): which language an artefact is written
  in.
- [Requirement style and Story style](../reference/requirement-style.md):
  the rule set.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
