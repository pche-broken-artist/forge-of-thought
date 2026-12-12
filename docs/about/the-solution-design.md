---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: aa9953e140e828d1
inputs:
  - .claude/skills/forge/states/solution-design.md
  - templates/solution-design.md
  - projects/forge/10-intent.md#POS.1390
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.1420
  - projects/forge/10-intent.md#POS.2170
  - projects/forge/10-intent.md#POS.2180
---

# The solution design

The solution design is the artefact of the chain that says how the
things wanted are realised, part by part, with the choices the parts
rest on. This page explains what it holds, where it comes from and
why it restates nothing of the layer above it. It is for the user
who writes one, the extender who changes the forge around it and the
evaluator who wants to judge what it is for.

## What it is

The solution design is one file of a project, `40-solution-design.md`.
It says how the things wanted are realised, as the solution stands
today.

It is kept current, as the intent is. Its body is the present state.
Its history stands beside it in a companion file,
`40-solution-design.history.md`.

It is never finished. It is complete for now at a point its
definition names (Complete when, below).

Nothing is built in the solution design. The design specifies.

## Who writes and reads it

The principal (the person whose thinking is being forged, and the
final authority on all content) composes it with Claude. How it is
composed is the principal's choice: found together by questions, or
handed over to Claude with a few sentences of what the principal
wants. Either way Claude proposes the parts and the choices, and the
principal judges them.

A choice Claude made that the principal has not yet judged says so
in plain words at the item. It keeps saying so until the principal
has judged it.

It is read by whoever realises the solution, a person or an agent,
without the principal in the room. The reason for writing for a
reader without the principal is not recorded.

## Made from

The solution design is derived from the lowest layer the project has
above it. That layer is one of these:

- the [intent](the-intent.md) alone, the layer that says what the
  principal wants and why;
- the assignment;
- the BRD;
- the [user stories](the-user-stories.md).

Whatever stands above that layer is its input too. So are the
project's decisions and the ledger (the file that holds the state of
the project, made from the documents when it is read). The intent is
read with the project's threads. Where the thing already exists, what
realises it is read as it stands. Research and sources are read as
the principal directs.

No layer below the intent is a condition of another. A project takes
the layers it needs, and many end at the intent, where what is wanted
needs no solution written down. A project without a solution design
is not missing one.

A solution design is worth writing in three cases:

- where the way is not obvious;
- where a choice has a price;
- where two hands would solve the same matter differently if it were
  not written down.

Whether it is written, the principal says.

A SAD may draw on the solution design and cite it, never the
reverse. The design never reads the SAD. What the architects decide
on the impact a SAD shows enters the layer above the design, and
binds the design from above through its own input (see
[The SAD](the-sad.md)).

## What it holds

The solution design holds what is designed, whole enough that the
thing can be built from it without a look at what realises it. For
each part it holds:

- what the part does;
- why;
- against what it was chosen;
- at what price;
- how the parts fit.

It is made of items under a short prose head. The head, "How the
parts work together", gives the few ideas the solution rests on, the
main courses of events, and what is deliberately not designed.

Below the head the template has three sections:

- **Parts**: one item per part of the solution, grouped under plain
  headings when clusters emerge;
- **Across the parts**: items for what holds across parts, in the
  same shape, left out when empty;
- **Open**: what is still open, left out when empty.

### The shape of a SOL item

The prefix SOL is the solution design's own. A SOL item is a part of
the solution, or a matter that holds across parts. It says what the
part is and what it answers for. Then it gives three fields, in this
order:

- `Realises:` the IDs of the layer above it realises, never their
  wording;
- `Choice:` what was chosen, against what, and what it costs, or
  that there was no real alternative;
- `Where:` the path of the file that realises the part.

The item carries the detail of its part, whatever file realises it.
A file that realises a part may repeat that detail. It is never the
only place of it.

Where there was no real alternative, the item says so and invents
none.

### Open questions

What is open is a TBC item. It carries its owner, a mark of whether
it blocks realisation (`blocker: yes` or `blocker: no`), and what
would close it. How an open question is written and what its mark is
for is said in [Open questions](open-questions.md).

## Complete when

The solution design is complete for now when two things hold:

- every item of the layer above that is in scope is realised by a
  part, knowingly left unanswered, or open as a TBC;
- no TBC that blocks realisation is open.

When that is reached, Claude offers the approval. The offer is a
recommendation, never a gate.

## How it is found

It is worked through `/forge solution-design`. How to run it is said
in [Design the solution](../use/design-the-solution.md).

Its definition walks a list of areas before the design is returned
or a write is offered. An area may stay empty when it was considered
and found not to apply. The areas are these:

- what is to be realised, and what of it is knowingly left
  unanswered;
- the ground: what already exists and is kept or replaced, what
  stands around it, and what the principal has fixed in advance;
- the approach as a whole;
- the parts, by whom where a part is not software, and where each is
  realised;
- how the parts work together, and what holds across them;
- the choices, each with what it was chosen against and what it
  costs;
- what is open or unproven, what would close it, and whether it
  blocks realisation;
- how it will be known to hold;
- the way there, where the solution replaces something that runs;
- what is deliberately not designed and left to the file or to the
  one who realises.

With every pass Claude makes a coverage map. It lists the in-scope
items of the layer above with no part, and the parts that realise no
item. The coverage map is a tool of the pass, not part of the
design.

Claude names the few real choices and does not dress every part as
one. Where a reason is not known, Claude says it is unknown.

Some things the designing shows cannot be realised, or only at a
price not worth paying. Claude raises each of them as a thread of
the intent. What is wanted is then decided in the intent first.

An independent test of the choices is offered once the design
stands, through `/challenge <persona> solution-design`. It is never
run on Claude's own judgement.

## Why

### Why an intent does not solve, and a design does

An intent says what the principal wants and why. How the things
wanted are realised belongs to the solution design.

The division is tested sentence by sentence. Ask of a sentence:
would it still hold if the thing were realised in a wholly different
way?

- If it would, it is intent.
- If not, it is solution.

A principle the principal sets for the solution is intent. The
mechanism that honours it is solution. A command the principal asks
for by name is intent. How the command does it, what it is built of,
its steps and the checks it runs, is solution.

The division is by kind of content, never by who said it. An idea of
the principal's about how to build something is solution too.

The reason is this. An intent that carries the solution cannot be
read as what is wanted. Nobody can be asked for a proposal of the
whole solution over it.

### Why it holds what is designed in full

From the artefacts of the chain the thing must be buildable without
a look at the finished product. The product is what is built, never
a source of its own design. So what is designed stands in the
solution design, whole enough to build from.

How deep the chain must go for that is the project's to say. The
solution design gives the architecture, and a technical
specification gives the detail where the one who builds needs it.

### Why it restates nothing above it

The solution design cites the layer above by ID and never restates
its wording. The reason for citing rather than restating is not
recorded.

## A worked example

A generic SOL item in the template's shape. The names and paths are
placeholders.

```markdown
### Intake
- **SOL.NNNN Request form.** A web form through which a request is
  entered; it answers for every request reaching one queue.
  Realises: POS.NNNN, POS.NNNN. Choice: a form against a shared
  mailbox, chosen because a form forces the fields the queue needs;
  it costs one more thing to maintain. Where: `forms/request.html`.
```

An open question beside it, in the template's shape:

```markdown
- **TBC.NNNN** (owner: <who>; blocker: no) Which fields are
  mandatory is not yet settled. Closed by: the list of fields agreed.
```

## See also

- [Design the solution](../use/design-the-solution.md): iterating it.
- [The SAD](the-sad.md): the SAD, which cites the design and is never
  read by it.
- [The intent](the-intent.md): the layer whose "what" this answers.
- [The user stories](the-user-stories.md): the stories, which a
  design cites and never the reverse.
- [Open questions](open-questions.md): how an open question is
  written and what its mark of blocking is for.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
