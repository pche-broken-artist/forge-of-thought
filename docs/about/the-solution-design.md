---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 707eb4b868dadb06
inputs:
  - .claude/skills/forge/states/solution-design.md
  - templates/solution-design.md
  - projects/forge/10-intent.md#POS.1390
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.1420
---

# The solution design

The solution design is the document of a project that says how the
things wanted are realised, as the solution stands today. This page is
for anyone who writes one, reads one or judges how the chain of
documents is divided. It says what a design holds, what it leaves to the
layers above it, and why.

## What it is

The solution design is an artefact (a versioned document of the chain),
the file `40-solution-design.md`. It describes the solution as it is
now and is kept current. Its body is the present state, and its
[history](../reference/glossary.md) stands in a file beside it.

It answers a "what" with a "how". The
[intent](the-intent.md) says what the principal (the person whose
thinking is forged) wants and why, and the design says how that is
realised. The design specifies, and nothing is built in it.

A project takes the layers it needs, and no layer below the intent is a
condition of another. Many projects end at the intent, because what is
wanted there needs no solution written down. A design that a project
does not have is not missing. A design is worth writing in any of three
cases:

- the way is not obvious;
- a choice has a price;
- two hands would solve the same matter differently if it were not
  written down.

Whether one is worth writing, the principal says.

## Who writes and reads it

How the design is composed is the principal's choice: found together in
conversation, or handed over to Claude for a proposal. Either way Claude
proposes the parts and the choices, and the principal judges them.
[Design the solution](../use/design-the-solution.md) says how it is
iterated.

It is read by whoever realises the solution, a person or an agent. That
reader has the document without the principal in the room. The reason
for this audience is not recorded.

## Made from

A design is derived from the lowest layer the project has above it. That
layer is one of these:

- the intent alone;
- the assignment (the layer that hands the in-scope substance of the
  intent to its recipients);
- the BRD (the business requirements document);
- [the user stories](the-user-stories.md), which the design cites and
  which never cite the design.

Whatever stands above that layer is an input too. Further inputs are:

- the decisions;
- the ledger (the file of the project's state, made by a script when it
  is read);
- the project's threads (matters set aside to be taken up later), read
  with the intent;
- what realises the thing, as it stands, where the thing already exists;
- research and sources, as the principal directs.

## What it holds

The design holds what is designed, whole enough that the thing can be
built from it without a look at what realises it:

- what each part does;
- why it is so;
- what it was chosen against;
- at what price;
- how the parts fit together.

The document opens with short prose under "How the parts work together":
the few ideas the solution rests on, the main courses of events, and
what is deliberately not designed. After it come the items. They stand
under "Parts", and under "Across the parts" where a matter holds across
several. What is unsettled stands under "Open".

### The shape of an item

An item has the prefix SOL. It is a part of the solution, or a matter
that holds across parts. It says what the part is and what it answers
for, and then, in this order:

- **Realises:** the IDs of the items in the layer above, never their
  wording.
- **Choice:** what was chosen, against what, and what it costs.
- **Where:** the path of what realises the part.

Where there was no real alternative, the choice says so and none is
invented. Where a reason is not known, Claude says that it is unknown. A
choice that Claude made and the principal has not yet judged says so in
plain words at the item.

The item carries the detail of its part, whatever file realises it, and
names that file. The file may repeat what is designed. It is never the
only place where that stands.

Here is one generic item, as the template shapes it, from an invented
project `my-idea` about lending out shared equipment:

```
- **SOL.0010 Booking calendar.** One calendar per piece of equipment.
  It answers for no two bookings overlapping: a booking is accepted
  only when every hour it asks for is free, and a refused one names
  the booking in its way. Realises: POS.NNNN, POS.NNNN. Choice: a
  calendar per piece, against one shared calendar; the cost is that a
  booking of several pieces is made once for each. Where:
  `booking/calendar.md`.
```

The two positions it realises (the items of an intent, with the prefix
POS) are cited by ID alone. Someone with only this item knows the rule
of acceptance, the way not taken and its price.

### An open question

What is open in a design is a TBC, a point still to be settled. It
carries:

- its owner;
- its mark, `blocker: yes` where it blocks realisation and `blocker: no`
  where it does not;
- what would close it.

How an open question is written, and what the mark is for, is said in
[Open questions](open-questions.md).

## Complete when

A design is complete for now when two things hold:

- Every item of the layer above that is in scope is realised by a part,
  knowingly left unanswered, or open as a TBC.
- No TBC that blocks realisation is open.

The design is never finished. Reaching this point, Claude offers the
approval, as a recommendation and never as a gate.

## How it is found

The design is found by walking the areas it has to consider, in whatever
order. An area may stay empty when it was considered and found not to
apply. The areas are:

- what is to be realised, and what of it is knowingly left unanswered;
- what already exists, what stands around it, and what the principal has
  fixed in advance;
- the approach as a whole;
- the parts, by whom they are done where they are not software, and
  where each is realised;
- how the parts work together, and what holds across them;
- the real choices, with doing nothing or the least that would do among
  the alternatives;
- what is open or unproven;
- how it will be known to hold, that is, by what the thing is compared
  with the design;
- the way there, where the solution replaces something that runs;
- what is deliberately not designed.

Claude names the few real choices and does not dress every part as one.
How sure it is of a claim, it says in words.

With every pass Claude also makes a coverage map. It shows the in-scope
items of the layer above that have no part, and the parts that realise
no item. This map is a tool of the pass and does not enter the design.

The designing may show that something cannot be realised, or only at a
price not worth paying. Claude then raises it as a thread. What is
wanted is decided in the intent first.

## Why

An intent does not solve, and a design does. The reason is twofold:

- An intent that carries the solution cannot be read as what is wanted.
- Over such an intent nobody can be asked for a proposal of the whole
  solution.

One question about a sentence tells the two apart: would it still hold
if the thing were realised in a wholly different way? If it would, it
belongs to the intent. If it would not, it belongs to the solution. For
the invented project above:

| Sentence | Would it hold in a wholly different realisation? | Belongs to |
|---|---|---|
| No piece of equipment is promised to two people for the same hour. | yes | the intent |
| Each piece has its own calendar, and a booking is accepted only when every hour is free. | no | the design |

The division is by kind of content, never by who said it. An idea of the
principal's about how to build something is solution too. A principle
the principal sets for the solution, which the realisation must respect
whatever its shape, is intent. The mechanism that honours it is
solution.

The design has to be whole because the thing must be buildable from the
artefacts of the chain without a look at the finished product. The
product is what is built, and it is never a source of its own design.
How deep the chain must go for that is the project's to settle. The
design gives the architecture, and a technical specification gives the
detail where the one who builds needs it.

The design cites the layer above by ID and restates none of its wording.
The reason for this rule is not recorded.

## See also

- [Design the solution](../use/design-the-solution.md): iterating it.
- [The intent](the-intent.md): the layer whose "what" this answers.
- [The user stories](the-user-stories.md): the stories, which a design
  cites and never the reverse.
- [Open questions](open-questions.md): how an open question is written
  and what its mark of blocking is for.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
