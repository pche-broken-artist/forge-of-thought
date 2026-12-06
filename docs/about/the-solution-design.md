---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 00f560716936ec70
inputs:
  - .claude/skills/forge/states/solution-design.md
  - templates/solution-design.md
  - projects/forge/10-intent.md#POS.1390
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.1420
---

# The solution design

The solution design is the artefact of the chain that says how the
things wanted are realised, part by part, with the choices they rest
on. This page explains what it holds, who reads it, what it is made
from and why it restates nothing of the layer above it. It is for
anyone who uses the forge, extends it or weighs whether it fits.

## What it is

The solution design is the file `40-solution-design.md` of a
project. It says how the things wanted are realised, as the solution
stands today. It is kept current in the same way as
[The intent](the-intent.md): its body is the present state, and its
history stands in a companion file beside it.

A project does not need one. Below the intent a project takes the
layers it needs, and many end at the intent, where what is wanted
needs no solution written down. A design is worth writing in these
cases:

- the way is not obvious;
- a choice has a price;
- two hands would solve the same matter differently if it were not
  written down.

Whether one is written is for the principal to say. The principal is
the person whose thinking is being forged, and the final authority on
all content. A layer a project does not have is not missing: `/forge`
and the checks say nothing of it.

Nothing is built in the solution design. It specifies.

## Who writes and reads it

The principal and Claude write it together. Claude proposes the parts
and the choices, and the principal judges them. How the design is
composed is the principal's choice: found together by questions, or
handed over to Claude with a few sentences of what he wants. A choice
Claude made and the principal has not yet judged says so in plain
words at the item, until he has judged it.

It is read by whoever realises the solution, a person or an agent,
without the principal in the room. The reason the design is written
for that reader is not recorded.

## Made from

The design is derived from the lowest layer the project has above it.
That layer is one of these:

- the intent alone;
- the assignment;
- the BRD;
- [The user stories](the-user-stories.md).

Whatever stands above that layer is an input too. A design cites the
stories; the stories never cite the design.

Beside the chain, the design reads the project's decisions and its
ledger (the file that holds the state of the project, made from the
documents each time it is read). The intent is read with the
project's threads, that is the matters set aside to be taken up
later. Where the thing already exists, what realises it is read as it
stands. Research and sources are read as the principal directs.

## What it holds

The design holds what is designed, whole enough that the thing can be
built from it without a look at what realises it. For each part it
says:

- what the part does;
- why;
- against what it was chosen;
- at what price;
- how the parts fit together.

It restates nothing of the layer above. It cites the items of that
layer by their IDs and names what realises each part by its path.

The file has a short prose head and then items:

- **How the parts work together**: short prose on the few ideas the
  solution rests on, the main courses of events, and what is
  deliberately not designed.
- **Parts**: one item per part, grouped under plain headings when
  clusters emerge.
- **Across the parts**: items for what holds across several parts, in
  the same shape.
- **Open**: the questions still open.

### The shape of an item

An item with the prefix SOL is a part of the solution, or a matter
that holds across parts. It first says what the part is and what it
answers for. Then it carries three fields, in this order:

- `Realises:` the IDs of the items of the layer above that it
  realises, never their wording.
- `Choice:` what was chosen, against what, and what it costs. Where
  there was no real alternative, the item says so and invents none.
- `Where:` the path of the file that realises the part.

The item carries the detail of its part, whatever file realises it. A
file that realises a part may repeat that detail, but it is never the
detail's only place.

An open question is an item with the prefix TBC. It carries its
owner, its mark `blocker: yes` or `blocker: no` (whether it blocks
realisation) and what would close it. How an open question is written
and what its mark of blocking is for is explained in
[Open questions](open-questions.md).

### A worked example

A generic item, taken from no project:

```
### Intake
- **SOL.0010 Upload form.** A web form through which a customer
  sends a scanned invoice; it answers for getting the document into
  the system in one step.
  Realises: POS.0120, POS.0130. Choice: a web form, chosen against
  intake by e-mail, which would need a mailbox to be watched; it
  costs one more page to maintain. Where: `app/intake/form.py`.

## Open
- **TBC.0010** (owner: <who>; blocker: no) Which file formats beyond
  PDF the form accepts. Closed by: a list agreed with the recipients.
```

The item names the two positions it realises and does not repeat
them. It names the alternative it was chosen against and the price.
It names the file by path.

## Complete when

The design is complete for now when both of these hold:

- every item of the layer above that is in scope is realised by a
  part, knowingly left unanswered, or open as a TBC;
- no TBC that blocks realisation is open.

It is never finished. When completion is reached, Claude offers the
approval as a recommendation, never as a gate.

## How it is found

The design is worked through `/forge solution-design`. A pass starts
from one of these:

- there is no design yet, and the principal says whether one is
  worth writing;
- a layer above has moved, and the pass runs on what changed;
- the thing has changed below, and the design is brought current;
- a wording fix, made directly.

With every pass Claude makes a coverage map: the in-scope items of
the layer above with no part, and the parts that realise no item.
This map is a tool of the pass, not part of the design.

Before the design is returned, Claude walks the areas the design
must have considered. Among them are what already exists and stands
around the solution, the few ideas the approach rests on, the real
choices, what is open or unproven, how it will be known that the
thing holds to the design, and the way there where the solution
replaces something that runs. An area may stay empty when it was
considered and found not to apply.

Claude names the few real choices and does not dress every part as
one. Where a reason is not known, it says so. What the designing
shows cannot be realised, or only at a price not worth paying, Claude
raises as a thread. What is wanted is then decided in the intent
first.

`/research <topic>` is proposed where a choice needs outside
grounding. `/challenge <persona> solution-design` is the independent
test of the choices, offered once the design stands. Both run only on
the principal's word. How to iterate the design is
[Design the solution](../use/design-the-solution.md).

## Why

**Why an intent does not solve and a design does.** An intent says
what the principal wants and why. How the things he wants are
realised belongs to the solution design. The test of a sentence is
this: would it still hold if the thing were realised in a wholly
different way? If it would, it is intent. If not, it is solution.

- A principle the principal sets for the solution is intent. The
  mechanism that honours it is solution.
- What the principal wants the user to be able to do is intent. How
  it is done, what it is built of, its steps and their order, is
  solution.

The division is by kind of content, never by who said it. An idea of
the principal's about how to build something is solution too. The
reason is that an intent which carries the solution cannot be read as
what is wanted. Nobody can then be asked for a proposal of the whole
solution over it.

**Why the design is whole enough to build from.** The thing must be
buildable from the artefacts of the chain without a look at the
finished product. The reason given is that the product is what is
built, never a source of its own design. How deep the chain must go
for that belongs to the project: the solution design gives the
architecture, and a technical specification gives the detail where
the one who builds needs it.

**Why it restates nothing above it.** The design cites the layer
above by ID and never restates its wording. The reason is not
recorded.

## See also

- [Design the solution](../use/design-the-solution.md): iterating it.
- [The intent](the-intent.md): the layer whose "what" this answers.
- [The user stories](the-user-stories.md): the stories, which a design
  cites and never the reverse.
- [Open questions](open-questions.md): how an open question is
  written and what its mark of blocking is for.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
