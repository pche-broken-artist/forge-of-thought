---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: c875171d6a92e81d
inputs:
  - .claude/skills/forge/states/sad.md
  - templates/sad.md
  - .claude/skills/recipe/genres/sad-impact.md
  - .claude/skills/critic-contract/SKILL.md#How to work
  - projects/forge/10-intent.md#POS.2230
  - projects/forge/10-intent.md#POS.2150
  - projects/forge/10-intent.md#POS.2160
  - projects/forge/10-intent.md#POS.2170
  - projects/forge/10-intent.md#POS.2180
  - projects/forge/10-intent.md#POS.2190
  - projects/forge/10-intent.md#POS.2200
  - projects/forge/10-intent.md#POS.2210
  - projects/forge/40-solution-design.md#SOL.1100
---

# The SAD

The SAD (`50-sad.md`) is the artefact of the chain that says what one
solution is built from and what the change does to the architecture
as it stands. This page explains what a SAD holds, why it is composed
and not generated, and how it stands beside the solution design. It
is written for the one who works a SAD, for the one who extends the
forge, and for the one who evaluates it.

## What it is

The SAD says what one solution is built from: its building blocks
and its interfaces. Each of them is classified by its role in the
change at hand. The SAD also says what the change does to the
architecture as it stands.

It is written so that its readers can each do their part:

- the supplier can build from it;
- the analysts can confirm their own work against it;
- operations can take the solution over;
- an architect or an architecture board can approve it.

It is an artefact of the chain (a versioned document composed by the
principal, one of the layers a project may take below its intent).
Where it stands among the layers is shown on
[The document chain](the-document-chain.md). Every term of the forge
used here has its line in the [Glossary](../reference/glossary.md).
The SAD is never finished: it is complete for now, and it is worked
again when what it draws on changes.

## Who writes and reads it

The SAD is worked by the principal of the project (the person whose
thinking is forged), as every layer of the chain is, whoever brought
the request. It stands in the project whose chain it cites.

Claude proposes the inventory of elements, the category of each
element and their grouping. The principal judges them.

The readers each read the SAD through a render made for them:

- the supplier, its developers among them, as the ground of what they
  build;
- the analysts, as a source or a confirmation of their own work;
- operations.

The first of these views is the impact: every building block and
every interface with its category in the change. It is made through a
recipe of the genre `sad-impact`. The tailoring of any view to what an
organisation is used to lives in the project's recipe and never in the
engine. What a render and a recipe are is explained on
[Renders and recipes](renders-and-recipes.md).

The SAD is approved by an architect who holds that role, or by an
architecture board. The approver is not a reader of the usual kind.
The approval is the instance's act (an act of the one installation of
the forge, outside the engine). It is recorded in the project's
`decisions.md` where the principal wants it kept. The engine carries
no board and no procedure of one.

The reviewers read it as well:

- the critic lens `clarity` reads the SAD on its own;
- the critic lens `essence` hunts its drift against the layers it
  cites;
- the challenger persona `architecture-board` challenges what the
  approver would challenge: the inventory, the categories, the
  landscape around the solution, what the portfolio already has, and
  the trade-offs not yet decided;
- the challenger persona `architect` challenges the choices the SAD
  only cites;
- the check `sad` verifies the mechanics of the elements.

The SAD has no critic lens of its own. For the critic, an element held
by a layer above that carries only its category and its effect, and
cites the rest by ID, is never a defect. Neither is a decision cited by
its ID without its wording. The persona `architecture-board` reviews
the substance as a board would, but it is not the board and approves
nothing. The personas are listed on
[Challenger personas](../reference/challenger-personas.md), and the
check on [Checks](../reference/checks.md).

## Made from

The SAD has one parent: the lowest layer the project has above it,
with whatever stands above that. That parent is one of these:

- the intent alone;
- the assignment;
- the BRD;
- the user stories.

The solution design, where the project has one, is not the SAD's
parent. It is a sibling the SAD cites. The SAD draws on the design,
and the design never reads the SAD. How the design itself works is
explained on [The solution design](the-solution-design.md).

The architecture as it stands comes from two places:

- what the principal says of it;
- the sources the principal directs, each put in through `/ingest`.

Such a source may be an export of the organisation's model, an earlier
SAD, an inventory, or the answer of a connector to the organisation's
architecture repository, stored as a dated file. Claude never supplies
the architecture as it stands from its own knowledge.

The principles the organisation's architecture is held to come in the
same way, where the principal directs a source that holds them.

```mermaid
flowchart TD
    P["Parent: the lowest layer above<br/>(intent, assignment, BRD or user stories)"]
    D["Solution design<br/>(a sibling, where present)"]
    S["Sources the principal directs<br/>(put in through /ingest)"]
    SAD["SAD (50-sad.md)"]
    R["Impact render<br/>(recipe of the genre sad-impact)"]
    P --> SAD
    D -- "cited by ID; never reads the SAD" --> SAD
    S -- "the architecture as it stands, the principles" --> SAD
    SAD --> R
    R -. "what the architects decide enters<br/>the layer above, intent-first" .-> P
```

## What it holds

### Elements

The SAD has three kinds of item of its own:

- **BB**: a building block;
- **INT**: an interface;
- **TBC**: an open question.

Every element the change touches, or relies on unchanged, stands in the
SAD once. Each carries one category, its role in the change at hand:

- `new`: added by this change;
- `used`: kept as it is;
- `changed`: altered by this change;
- `eliminated`: taken out by this change.

The lifecycle of an element beyond this change is not held in the SAD.

A building block says what the element is in this solution, then these
fields in this order:

- `Category:` one of the four category words;
- `Effect:` what the change does to the element, or `none` for a used
  element;
- `Held by:` the IDs of the items in the layers above that hold it, or
  `carried here` where none does.

An interface is an element of its own, beside the building blocks. It
carries its own category, whatever the categories of the elements at
its ends. A new interface between two used systems is new. Before
`Category:` an interface adds these fields:

- `Domain:` business, information systems or technology;
- `Provider:` the building block that provides it;
- `Users:` the building blocks that use it;
- `Crosses:` what crosses it (data, format, protocol).

Two further fields stand only where somebody gave them, and are never
guessed:

- `Owner:` who answers for the element, such as a team or a supplier;
- `Model:` the element's identifier in the organisation's model.

Where one element replaces another, each names the other in its
`Effect:` by its ID. The new one names what it replaces, and the
eliminated one names what replaces it. Each says what moves across:
the users, the data, the time both run.

The field labels and the category words are fixed and in English. The
content is in the project's language.

### Cited, not restated

The SAD restates nothing of the layers it draws on. An element held
above is cited by its ID in `Held by:`, and the SAD adds only the
category and the effect. An element nothing above holds is carried in
full, with the detail a reader needs to build from it.

### Sections

The sections, as the template has them:

- **Baseline and target**: short prose on the architecture as it
  stands where the change touches it, what it is after the change, and
  what the SAD draws on.
- **Business**: building blocks for the processes, capabilities and
  actors the change touches.
- **Information systems**: building blocks for the applications, and
  for the data with the system that is their record.
- **Technology**: building blocks for the platforms and technical
  services the solution runs on.
- **Interfaces**: the interfaces of every domain.
- **Infrastructure, qualities and security**: the infrastructure, and
  the non-functional requirements and security demands cited by ID
  with the elements that answer them.
- **Principles**: one line per principle of the source the principal
  directs, each met (by which elements), traded off (the decision
  cited) or open (the question that keeps it undecided).
- **Deployment and handover to operation**: where the solution runs,
  how it gets there, and how operations take it over.
- **Decisions**: every architecture decision the solution rests on,
  cited by its ID alone with the elements it bears on. The SAD makes
  no decision of its own.
- **Open**: the open questions, each with its owner, its mark
  `blocker: yes` or `blocker: no` for whether it blocks the approval,
  and what would close it. How an open question is written and what
  its mark is for is explained on [Open questions](open-questions.md).

A section with nothing in it may be deleted. The SAD has no sign-off
section.

### What it does not hold

The impact view is a render made from the SAD. Nothing of it is kept in
the SAD.

## Complete when

The SAD is complete for now when all of these hold:

- every element the layers above require is in the inventory, or
  knowingly left out;
- every interface names its provider and its users among the elements;
- every element held above cites what holds it;
- deployment and the handover to operation are said or cited;
- no open question that blocks the approval is open.

It is never finished.

## How it is found

The SAD is composed, not generated. How it is composed is the
principal's choice: found together with Claude, or handed over to
Claude with a few sentences of what the principal wants. The command
is `/forge sad`, and the steps are on [Write a SAD](../use/write-a-sad.md).

Either way Claude proposes the inventory, the category of each element
and the grouping, and the principal judges them. A category Claude
proposed that the principal has not yet judged says so at the element.
On a new SAD, the inventory comes first, and the whole is drafted only
on the inventory agreed. The draft is then gone through in a
walkthrough (one item per message, each closed with the principal's
verdict).

What nobody has said is an open question with its owner, never
invented. Claude makes no architecture decision. A decision the SAD
needs and nobody has made is raised as a thread of the intent (a topic
still open in the intent).

### Before and beside the solution design

A SAD may be made before the solution design. The architects can then
judge the impact of a change before it is designed. The SAD's elements
are then carried in full.

When a layer the SAD draws on is born or changes, the SAD yields and is
worked again. What that layer now holds is cited by its ID, no longer
carried. The layer the SAD draws on never changes for the SAD's sake.

A SAD that yields after its approval is a change after approval. Its
version is not approved again until its approver has judged the new
impact.

What the architects decide on the impact (that an element is kept, is
not changed, or goes) is substance. It enters the layer above the SAD
and the solution design as a position or a constraint, intent-first.
The solution design is bound by it through its own input. The SAD
shows the impact and binds nothing by itself. What the architects
decided on an earlier impact stays bound from above until they decide
otherwise.

## Why

The SAD is composed and not generated. The reason is that the
classification of each element is a judgement of its author.

The SAD is an artefact of its own, and not a category on the solution
design's parts with the SAD as a render of the design. The reason is
that a design classifies only what it builds. The SAD holds elements no
part of a design holds: those used unchanged, and the interfaces among
them. It also stands where no design exists yet.

The SAD may come before the design. The purpose is that the architects
can judge the impact of a change before it is designed.

What the architects decide binds from above, and not through the SAD.
The reason is that their decision is substance, and substance enters
the intent first. The design never reads the SAD.

An interface carries its own category whatever the categories at its
ends. Its fields are defined in the SAD's definition. The reason is
that no standard gives an interface a shape of its own.

The lifecycle of an element beyond this change is left out. The reason
is that an organisation keeps it in its own repository. A render may
show it where a reader needs it.

The SAD holds deployment and operation, as an architecture description
does. A render may leave them out for a reader who does not need them.

The impact is a genre of recipe, not a recipe each project composes
from nothing. The purpose is that the first view of every SAD keeps its
guarantees: it is made from the SAD's elements alone, shows every
element with its category and its effect, and marks what is missing.
The genre and its checklist are on
[Recipe genres](../reference/recipe-genres.md).

The SAD has a persona and a check of its own. The reason for the
persona is that the persona `architect` challenges only the choices a
SAD cites, and nothing else tries its inventory, its categories or the
principles it answers to. The reason for the check is that no other
check sees the mechanical slips of a SAD. It has no critic lens of its
own because the lens `essence` already hunts its drift.

The reason is not recorded for these rules:

- that the SAD restates nothing of the layers above;
- that the SAD makes no decision of its own;
- that `Owner:` and `Model:` are never guessed;
- that the field labels and the category words stay in English;
- that the tailoring of a view lives in the project's recipe and never
  in the engine;
- that the engine carries no board and no procedure of one.

## A worked example

One building block held by a layer above, in the Business section. It
carries its category and its effect, and cites the rest:

```
- **BB.0010 Order intake.** The intake of customer orders.
  Category: changed. Effect: orders arrive from a second channel.
  Held by: UC.0030, BR.0040.
```

One interface that nothing above holds, carried here in full:

```
- **INT.0010 Order export.** Hands accepted orders to fulfilment.
  Domain: information systems. Provider: BB.0100. Users: BB.0110.
  Crosses: order records, one file per day in an agreed format.
  Category: new. Effect: fulfilment receives orders without
  re-entry. Held by: carried here.
```

One line of the impact render made from it. The shape of a line is
chosen in the recipe; this one leads with the category:

```
new | INT.0010 Order export | between BB.0100 (used) and BB.0110 (used) | fulfilment receives orders without re-entry
```

The interface shows as new even though both its ends are used.

## See also

- [Write a SAD](../use/write-a-sad.md): iterating it with `/forge sad`
  and rendering its impact.
- [The solution design](the-solution-design.md): the design, which the
  SAD cites and which never reads the SAD.
- [The document chain](the-document-chain.md): where the SAD stands in
  the chain.
- [Open questions](open-questions.md): how an open question is written
  and what its mark of blocking is for.
- [Renders and recipes](renders-and-recipes.md): the render, which the
  impact view is and the SAD is not.
- [Challenger personas](../reference/challenger-personas.md): the
  `architecture-board` and `architect` personas.
- [Checks](../reference/checks.md): the `sad` check.
- [Recipe genres](../reference/recipe-genres.md): the `sad-impact`
  genre and its checklist.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
