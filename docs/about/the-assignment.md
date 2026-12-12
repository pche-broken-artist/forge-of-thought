---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 443fae9563b05035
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

The assignment is the handover document of the chain (the versioned
documents an idea travels through, the intent first): it carries the
in-scope substance of the intent to the recipients, complete and
precise. This page explains what makes an assignment complete, where
assigning ends and solving begins, how its items are worded and why.
It is written for whoever composes an assignment with Claude and for
the evaluator who wants to judge the design. Every term of the forge
is also defined in one line in the [Glossary](../reference/glossary.md).

## What it is

The assignment is the file `20-assignment.md` of a project. It is the
distilled handover for the recipients, and it is:

- complete: it carries the whole in-scope substance of the intent;
- precise: every item says one thing in one obligation;
- structured: items with stable IDs, not prose;
- self-contained: it is read without the principal (the person whose
  thinking is forged) in the room;
- versioned: it carries a version and a status, and its history lives
  in a companion file beside it.

The recipients should be able to act on it alone. They learn who they
are, what must be true at the end, what is theirs to decide and bring
back, what they shall not do, and what the principal has left open on
purpose. They also learn the end and the reason well enough to act
rightly where the plan no longer fits.

An assignment assigns. It does not solve.

## Who writes and reads it

The principal owns the substance. Claude owns the wording, in the
Requirement style. Where the intent is silent, Claude raises an open
question rather than filling the gap. A change of substance asked for
in the assignment goes to the intent first, and the assignment follows.
Only a fix of wording is made in the assignment directly.

The readers are the recipients, which the template marks as its
audience.

## Made from

The assignment is derived from the intent. Its definition reads:

- `10-intent.md`, together with the project's threads (the open
  matters of the intent, each in a file of its own);
- `decisions.md`;
- the ledger (the file that holds the state of a project's documents).

Its shape is the template `templates/assignment.md`. Its definition,
which says how it is found and owns its rules, is
`.claude/skills/forge/states/assignment.md`.

## What it holds

Narrative is confined to two sections: Purpose & Context, and
Objective. Everything else is items, each with a stable ID (see
[Stable IDs](stable-ids.md) for why every item carries one). The
template has these sections:

- Purpose & Context: why the assignment exists and what the reader
  needs to act;
- Objective: what must be true at the end;
- Scope: what is in scope, and out-of-scope items (`OOS`);
- Requirements: the requirement items (`REQ`), grouped under plain
  headings;
- Constraints: deliberate boundaries the recipients respect and do
  not challenge (`CON`);
- Assumptions: what the requirements rest on (`ASM`);
- Deliverables: what the recipients bring back (`DEL`);
- Open Questions: each with its owner (`TBC`);
- Success Criteria: optional (`SCR`);
- Terms: the prefixes and terms the document actually uses.

Sections that stay empty are deleted where the template says so.

How the items are worded is the Requirement style. Its main lines
are these:

- An item is an obligation in the indicative. In English the verb is
  **shall** or **shall not**, strictly. The softer verbs (would, could,
  should, might, may) and MoSCoW wording are not used.
- An artefact in another language uses that language's own verb of
  obligation, under the same rule of kind: never a conditional, a
  permission or a wish. The forge names no word of any other language.
  Which language an artefact is written in is explained on
  [Languages](languages.md).
- There are no priorities and no priority column. Everything in an
  assignment is essential by default. An exception carries a note
  reading *optional* on that item.
- Testability is recommended, not required. Delegating the
  concretisation through a `DEL` item is a legitimate outcome.
- Success criteria are wanted but not compulsory. Delegating them to
  the recipients as a deliverable is a legitimate outcome, not a
  defect.
- Each item covers one idea, is written once, and is written in full,
  correct sentences.

The full rule set is
[Requirement style and Story style](../reference/requirement-style.md).

## Complete when

An assignment is complete when nothing the recipients would need is
left to assumption. A matter that is delegated or left open on purpose
is complete. A matter that is silent is not.

Leaving a matter out is legitimate only as an explicit delegation:
a `DEL` item or a `TBC` item. Nothing is omitted for brevity's sake.
There is no size target in either direction. Length is whatever
fidelity requires.

The assignment is also complete only when the recipients know what
must be true at the end, and why, well enough to act rightly where the
plan no longer fits.

### Where assigning ends

The boundary between assigning and solving is the kind of content,
never its amount. The defect is content of the wrong kind (solving
instead of assigning), never length as such.

The machinery of executing delivery belongs to the recipients. Any
apparatus (a stakeholder matrix, an impact analysis, a decomposition)
may still appear where the principal judges it part of setting
direction. Such apparatus is not banned. It belongs to the recipients
only when it is about executing delivery.

## How it is found

An assignment is found in a joint pass of three phases, with no new
kind of interview. The procedure is on
[Distil an assignment](../use/distil-an-assignment.md). In outline:

1. Questions up front. Claude asks, one per message, only what is the
   principal's and the intent does not answer: who the recipients
   are, what is delegated and what is specified, whether success
   criteria are present, delegated or deliberately absent, and what is
   later. Where the intent answers everything, there are none. A
   question of substance the intent has not settled means the intent
   is not ready, and the work returns to it.
2. The recast. Claude writes the whole draft from the intent, and with
   it the provenance map. The provenance map lists each group, its
   items and the positions (the items of the intent that say what the
   principal holds or wants) they came from. It also lists the
   in-scope positions that landed nowhere and the items with no
   position (drift). Both lists are meant to be empty. The provenance
   map is a tool of the pass, not part of the assignment.
3. The walkthrough by group. A walkthrough is the way a list of items
   needing the principal's decision is worked, one item per message,
   each closed by a verdict. Here one item of the walkthrough is one
   group of the assignment: what it covers, from which positions, what
   in it is delegated or open, what is optional or later. A question on
   a single item opens a sub-item, closed before moving on.

After the pass, an independent review of drift is offered (the critic
lens `essence`). It runs only when the principal asks for it.

Where an assignment already stands and the intent has moved, the pass
runs on what changed, and the provenance map shows what the change
touched. When the assignment is complete, Claude offers approval as a
recommendation, never as a gate.

## Why

**Items with stable IDs rather than prose.** An item with a stable ID
can be cited, reviewed, traced into the layer below and changed one at
a time. Prose cannot be pointed at.

**An obligation in the indicative.** An obligation in the indicative
is testable and binds. The softer verbs leave the recipient to guess
what is required. MoSCoW wording puts a priority where completeness
belongs.

**Shall in English.** Shall is the standard verb of a requirement in
the requirements standard the forge aligns with.

**The language's own verb, not shall translated by a render.** Keeping
shall in an artefact of every language and turning it into the
language's verb at render time was considered and dropped. It would
give two wordings of one requirement and a translation at every
render. The document the stakeholders approve would then not be the
one the chain holds.

**No priority tags.** Tags such as `critical`, `important` and
`nice-to-have` were once wanted as an optional attribute and were
dropped. Everything is essential, and exceptions are noted as
*optional*. Beyond that, the reason is not recorded.

**Testability recommended, not required.** Assignments are
deliberately high-level. Delegating concretisation is a legitimate
outcome.

**A Terms section in every assignment.** It lets the assignment be
forwarded without oral tradition.

**One skeleton for every assignment.** Separate templates per genre of
assignment were rejected in favour of one universal skeleton with
optional sections. The purpose is that everything arriving from the
principal has a consistent shape.

**A joint pass of three phases.** The pass is not item by item. Most
items are craft derived from the intent, and a verdict on each would
be ceremony. Nor is it a reading of the whole draft. Without the
provenance map one sees what is there, not what is missing.

**The name "assignment".** The name was kept deliberately, and it does
not preclude further layers below it. "Charter" was rejected. It
carries project-management ceremony and implies a project, which many
assignments are not. "Mandate" was rejected outright by the principal;
the reason is not recorded.

## A worked example

A generic requirement item, with a defined term capitalised because it
appears in the Terms section:

```markdown
### Reporting
- **REQ.0010** The Monthly Report shall be available to the
  recipients within five working days after the end of each month.
- **REQ.0020** The Monthly Report shall not contain data on
  individual persons.
```

The same requirement in wordings the Requirement style does not allow:

- "The Monthly Report should be available ...": a softer verb, so the
  recipient has to guess whether it is required;
- "The Monthly Report could be available ...": a permission, not an
  obligation;
- "Must have: Monthly Report": MoSCoW wording, a priority where
  completeness belongs.

Where the principal does not want to fix the deadline yet, it is
delegated explicitly rather than left out:

```markdown
- **DEL.0010** The recipients shall propose the publication deadline
  of the Monthly Report and return it with their plan.
```

## See also

- [Distil an assignment](../use/distil-an-assignment.md): the joint
  pass as a procedure.
- [Stable IDs](stable-ids.md): why every item carries an ID.
- [Languages](languages.md): which language an artefact is written in.
- [Requirement style and Story style](../reference/requirement-style.md):
  the rule set.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
