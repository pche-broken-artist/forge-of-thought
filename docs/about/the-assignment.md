---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: bcb051d9d809cb2b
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

The assignment is the handover document of the chain. It carries the
substance of the intent that is in scope to the recipients, complete
and precise. This page explains what makes an assignment complete,
where assigning ends and solving begins, and why its items are
written the way they are. It is for the user who makes assignments
and for the evaluator who wants to know what the forge promises of
one.

## What it is

The assignment is the file `20-assignment.md` of a project. It is
the distilled document handed to the recipients: complete, precise,
structured, self-contained and versioned. The recipients may be a
team, colleagues or the principal's own future self. The principal
is the person whose thinking is being forged, who holds the final
word on all content.

The assignment is made so that the recipients can act on it without
the principal in the room. They learn from it:

- who they are;
- what must be true at the end;
- what is theirs to decide and bring back;
- what they shall not do;
- what the principal has left open on purpose.

They should also know the end and the reason for it well enough to
act rightly where the plan no longer fits.

An assignment assigns. It does not solve.

## Who writes and reads it

The principal and Claude write it together. The substance is the
principal's. The wording is Claude's, in the Requirement style (the
set of rules for how an item is worded, listed in full in
[Requirement style and Story style](../reference/requirement-style.md)).

The recipients read it. Its front-matter names them as the audience.

## Made from

The assignment is made from the project's intent, read together
with the project's threads (matters of the project set aside to be
taken up later). Claude also reads the project's decisions and the
ledger, which is the one file that holds the state of the project,
built from the documents whenever it is read.

A change of substance never starts in the assignment. Claude
proposes it to the intent first, and the assignment follows. Only a
change of wording is made in the assignment directly.

## What it holds

The skeleton is `templates/assignment.md`. Narrative stands only in
the first two sections. Everything else is an item with a stable ID
of the form `PREFIX.NNNN`, so that it can be cited and traced. Why
every item carries one is explained in [Stable IDs](stable-ids.md).

| Section | What it holds | Prefix |
|---|---|---|
| Purpose & Context | why the assignment exists and what the reader needs in order to act, without solutioning | none |
| Objective | what must be true at the end | none |
| Scope | what is in scope, as a short list, and what is out of scope | OOS |
| Requirements | the obligations, grouped under plain headings where clusters emerge | REQ |
| Constraints | deliberate boundaries the recipients respect and do not challenge | CON |
| Assumptions | what the requirements rest on and what must stay true | ASM |
| Deliverables | what the recipients bring back and when | DEL |
| Open Questions | each question with an owner | TBC |
| Success Criteria | optional: may be absent, or delegated by a DEL item | SCR |
| Terms | only the prefixes and terms the document uses | none |

Constraints, Assumptions and Success Criteria are deleted when they
are empty. Every assignment keeps a Terms section, so that it can be
forwarded without anyone explaining it by word of mouth. A term
defined there is capitalised in the item text.

The history of the assignment is kept in a companion file beside
it, `20-assignment.history.md`, never in its body.

### How an item is worded

Each item states an obligation in the indicative. In English the
verbs are **shall** and **shall not**, strictly. The softer verbs
(would, could, should, might, may) are not used. MoSCoW wording (the
scheme that sorts items into must, should, could and won't) is not
used either.

An assignment written in another language uses that language's own
verb of obligation, under the same rule of kind. It is never a
conditional, a permission or a wish. The forge names no word of any
other language. Which language an assignment is written in is
explained in [Languages](languages.md).

Further rules of the wording:

- Each item covers one idea, is written once and is written in full,
  correct sentences.
- No item carries a priority, and there is no priority column.
  Everything in an assignment is essential. An exception carries a
  note reading *optional*.
- Testability is recommended, not required.
- An item does not depend on an external link to be understood,
  agreed or later tested.
- An item that forbids (out of scope, do not) ranks equally with one
  that requires.

## Complete when

An assignment is complete when nothing the recipients would need is
left to assumption. A matter that is delegated or left open on
purpose is complete. A matter on which the assignment is silent is
not.

Leaving a matter out is legitimate only as an explicit delegation:

- a DEL item, which hands the work to the recipients as a
  deliverable;
- a TBC item, which names an open question and its owner.

Nothing is left out for brevity's sake. There is no size target in
either direction: the length is whatever fidelity requires. The
defect is content of the wrong kind, never length as such.

Success criteria are wanted, but they are not compulsory. They may
be present, delegated to the recipients as a deliverable, or
deliberately absent. A delegation of success criteria is a
legitimate outcome, not a defect.

### Where assigning ends

The boundary between assigning and solving is the kind of content,
never its amount. The machinery of executing delivery belongs to the
recipients. Apparatus such as a stakeholder matrix or an impact
analysis is not banned. It may appear where the principal judges it
part of setting direction.

## How it is found

The assignment is found in one joint pass of three phases. It uses
no new kind of interview. How you run it, step by step, is described
in [Distil an assignment](../use/distil-an-assignment.md).

1. **Questions up front.** Claude asks, one question per message,
   only what belongs to the principal and the intent does not
   answer. Examples are who the recipients are, what is delegated,
   whether there are success criteria and what is later. Where the
   intent answers everything, there are no questions. A question on
   substance the intent has not settled means the intent is not
   ready, and the work goes back to it.
2. **The recast.** Claude writes the whole draft from the intent.
   With it Claude makes a provenance map: each group of items, the
   items in it and the positions of the intent they came from. The
   provenance map also lists the in-scope positions that landed
   nowhere and the items that came from no position. Both lists
   should be empty. The provenance map is a tool of the pass and is
   not part of the assignment.
3. **The walkthrough by group.** A walkthrough is the way the forge
   puts a list of items to the principal: one item per message, each
   closed with a verdict. Here one item of the walkthrough is one
   group of the assignment, shown with its sources and with what in
   it is delegated, open, optional or later. A question on a single
   item is settled before the walkthrough moves on.

After the pass Claude offers a review of the assignment by an
independent reviewer as a test of drift from the intent. It runs
only on the principal's word. When the assignment is complete,
Claude offers its approval as a recommendation, never as a gate.

## Why

**Why items and not prose.** An item with a stable ID can be cited,
reviewed, traced into the layer below and changed one at a time.
Prose cannot be pointed at.

**Why completeness and not brevity.** The goal is to have the
assignment right, not short. A silent omission is therefore a
defect, and only an explicit delegation may leave a matter out.

**Why the kind of content draws the line.** What keeps a document an
assignment is that it assigns and does not solve. The defect the
forge guards against is excess of the wrong kind, solving instead of
assigning, never length as such.

**Why an obligation in the indicative.** An obligation in the
indicative is testable and binds. The softer verbs leave the
recipient to guess what is required. MoSCoW puts a priority where
completeness belongs. Why the English verbs are shall and shall not
in particular is not given here: the reason is not recorded in a
form this page can carry.

**Why no priorities.** Everything in an assignment is essential, and
an exception is marked *optional* on its item. Priority tags on
items (such as critical, important, nice-to-have) were rejected in
favour of this rule. Beyond that rule, the reason is not recorded.

**Why testability is only recommended.** Assignments are
deliberately high-level. Delegating the concrete form of an item to
the recipients through a DEL item is a legitimate outcome.

**Why the verb follows the language of the artefact.** The
alternative was to keep shall in an assignment of every language and
let a render (an output generated from the artefact for an audience)
turn it into the language's own verb. It was rejected for three
reasons:

- one requirement would have two wordings;
- every render would need a translation;
- the document the stakeholders approve would not be the one the
  chain holds.

**Why one skeleton.** Separate templates for different genres of
assignment were rejected. One universal skeleton with optional
sections gives everything arriving from the principal a consistent
shape.

**Why a joint pass of three phases.** The pass does not go item by
item. Most items are craft derived from the intent, and a verdict on
each would be ceremony. The pass does not simply read the whole
draft either. Without the provenance map one sees what is there,
not what is missing.

**Why the name.** The name "assignment" was kept deliberately. It
does not rule out further layers below it. "Charter" was rejected.
It carries the ceremony of project management and implies a
project, which many assignments are not. "Mandate" was rejected by
the principal outright. The reason for that rejection is not
recorded.

## A worked example

A generic requirement group, as it might stand in the Requirements
section, with a term defined in Terms:

```markdown
### Access
- **REQ.0010** The Onboarding Process shall give every new member
  access to the shared workspace on the first working day.
- **REQ.0020** The Onboarding Process shall not grant administrative
  rights by default.
- **REQ.0030** The recipients shall keep a list of the workspaces a
  member can reach. *optional*
```

Each item is one obligation, in the indicative, in a full sentence.
"Onboarding Process" is capitalised because the Terms section
defines it. No item carries a priority. The third is marked
*optional* as the one exception. Written as "The Onboarding Process
should give access" or as "Must have: access on day one", the first
item would leave the recipients to guess whether it binds.

Where the principal wants the recipients to work out the detail, the
assignment says so instead of staying silent:

```markdown
- **DEL.0010** The recipients shall define the success criteria for
  onboarding and return them with their plan.
```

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

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
