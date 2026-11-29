---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 8fd9cadda35f0e7f
inputs:
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Document chain
  - .claude/skills/forge/SKILL.md
  - .claude/skills/forge/states/brief.md#Inputs
  - .claude/skills/forge/states/intent.md#Inputs
  - .claude/skills/forge/states/assignment.md#Inputs
  - .claude/skills/forge/states/brd.md#Inputs
  - .claude/skills/forge/states/user-stories.md#Inputs
  - .claude/skills/forge/states/solution-design.md#Inputs
  - projects/forge/10-intent.md#POS.0100
  - projects/forge/10-intent.md#POS.0140
  - projects/forge/10-intent.md#POS.0580
  - projects/forge/10-intent.md#POS.0700
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.1430
---

# The document chain

The document chain is the series of versioned documents a thought
travels through in the forge, from the idea put together onward. This
page is for anyone who uses, extends or evaluates the forge. It says why
the chain is a star of definitions rather than a fixed line, and how it
grows. Every term is in one line in the
[Glossary](../reference/glossary.md).

## What it is

The chain is made of artefacts. An artefact is a versioned document
composed by the principal, the one whose thinking is forged, with
Claude.

- A chain starts at [the brief](the-brief.md): the idea put together.
- Its trunk is [the intent](the-intent.md).
- Below the intent a project takes the layers it needs.

No layer below the intent is a condition of another. Many projects end
at the intent. A layer a project does not have is not missing: neither
the map of the project's state nor the checks say anything of it.

Nothing is implemented in the chain. The engine specifies.

## How it works

### A definition for each artefact

Every artefact has a definition, a file in
`.claude/skills/forge/states/`, paired with a template. The definition
says what the artefact is, how it is found and what its rules are. The
template says what comes out. More on what a definition is stands in
[Elicitation](elicitation.md).

Which artefacts the forge has is the listing of that directory, one
definition each. The definitions of today stand one row each in
[Artefacts](../reference/artefacts.md).

### A star, not a line

Each definition declares its own inputs. So the chain has no fixed
order that every project walks: a layer may branch from any artefact.

Work on an artefact is asked for by its name, `/forge <state>`, such as
`/forge intent`. The command is a dispatcher: it finds the definition of
that name and follows it. Everything that belongs to one artefact stands
in its definition, so the dispatcher never changes. Asked for alone,
`/forge` reports what the project has and what can be worked on from
there.

This is the chain of today, with the inputs the definitions declare. An
arrow reads "is an input of".

```mermaid
flowchart TD
  brief["the briefs<br/>00-brief.md, 00-brief-NAME.md"]
  intent["the intent<br/>10-intent.md"]
  assignment["the assignment<br/>20-assignment.md"]
  brd["the BRD<br/>30-brd.md"]
  stories["the user stories<br/>35-user-stories.md"]
  design["the solution design<br/>40-solution-design.md"]
  other["a file someone gave"]
  work["a work product<br/>in work/"]

  brief --> intent
  intent --> assignment
  assignment --> brd
  intent -->|no assignment| brd
  brd --> stories
  intent -->|small change| stories
  intent -->|lowest layer| design
  assignment -->|lowest layer| design
  brd -->|lowest layer| design
  stories -->|lowest layer| design
  other -->|BRD or stories from it| work
```

- **The brief** is made from the principal's thought, however it
  arrives. Research, sources and Claude's proposals gather around it.
- **The intent** is made from the briefs the principal says to work.
- **The assignment** is made from the intent.
- **[The BRD](the-brd.md)** (the business requirements) has one parent,
  named by the principal: the assignment, or the intent where the
  project has no assignment. No assignment is invented for it.
- **[The user stories](the-user-stories.md)** have one parent, named by
  the principal: the BRD, or the intent where the change is small, the
  ask precise and without further impact. Whether the ask suffices is
  the principal's word.
- **The solution design** is made from the lowest layer the project has
  above it: the intent alone, the assignment, the BRD or the user
  stories. Whatever stands above that layer is its input too.

A BRD or user stories can also be written from a file someone gave, such
as a transcript or a requirements document. What comes out is a work
product, a file in `work/` outside the chain. It is never the BRD or
the user stories of the chain.

Around these, the definitions of every artefact but the brief also name
the decisions and the ledger, the account of the project's state made
from its documents. The definition of the brief has the ledger and the
existing intent read only to know what already stands. Where the intent
is read, it is mostly read with the project's threads (the matters set
aside to be taken up later).

### Numbers that leave room

Files are numbered in tens, such as `00-brief.md`, `10-intent.md` and
`20-assignment.md`. A layer can be put into a gap, as
`35-user-stories.md` is, and nothing that exists is renamed. The number
orders the files and prescribes no sequence of work.

### How the chain grows

A layer is added by adding one definition with its template. Nothing
that exists is reworked. A new kind of artefact is added by one command,
`/new-artefact <name>`, as
[Add an artefact](../extend/add-an-artefact.md) describes.

### Where a change goes

A change of substance goes into the intent first. From there it is
carried down to every layer the project has. Only wording is fixed in a
lower layer directly.

A change may also come from below. Solving may show that what is wanted
cannot be had, or must be wanted differently. Then the intent changes
first and the layers follow. Where the principal dictates substance
straight into a lower layer, the matching change of the intent is
proposed in the same step.

### One principal, one chain

The chain never spans two principals. The layers below the assignment
grow in the same project, by the hand of the same principal. What a
recipient does with an assignment in an instance (one installation of
the forge) of their own is a forge run of their own. The assignment
becomes the recipient's brief there. An assignment is self-contained so
that this is possible.

## Why

- **Why a star.** A new layer needs one definition and may branch from
  any artefact. A fixed line would prescribe a sequence, and a project
  takes only the layers it needs.
- **Why a command by the name of the artefact.** Knowing the name of the
  artefact is knowing the command. There is nothing to memorise as
  layers are added.
- **Why numbers in tens.** Later layers can be added without renaming
  anything that exists.
- **Why layers are optional.** Where what is wanted needs no solution
  written down, the project ends at the intent. A solution design is
  worth writing in three cases: the way is not obvious, a choice has a
  price, or two hands would solve the matter differently. Whether it is
  worth writing, the principal says.
- **Why a file of someone else does not enter the chain.** What someone
  said is never silently promoted to the principal's own position.
- **Why one command adds a kind.** The chain grows without anyone having
  to know by heart what a kind of artefact is made of.
- **Why substance goes to the intent first.** The reason is not
  recorded.
- **Why the chain never spans two principals.** The reason is not
  recorded.

## A worked example

A principal has a project `my-project` on how a team handles requests
from other teams.

1. The principal's thought is put together in `00-brief.md`. The intent
   is worked from it: `10-intent.md`. The project could end here.
2. The principal wants the requirements written down. There is no
   assignment and none is needed: the intent becomes the parent of
   `30-brd.md`.
3. The principal wants the way written down too. The BRD is now the
   lowest layer above the solution design. So `40-solution-design.md`
   is made from the BRD, and the intent above it is its input too.

```
projects/my-project/
  00-brief.md
  10-intent.md
  30-brd.md
  40-solution-design.md
```

Numbers 20 and 35 are not there, and nothing is missing. Later the
solving shows that one thing wanted cannot be had as it was written. The
intent is changed first, then the BRD, then the solution design.

## See also

- [The brief](the-brief.md): the first artefact.
- [The intent](the-intent.md): the trunk.
- [The BRD](the-brd.md): the business requirements below the assignment.
- [The user stories](the-user-stories.md): the stories below the BRD.
- [Elicitation](elicitation.md): what a definition is.
- [Add an artefact](../extend/add-an-artefact.md): adding a kind of artefact with `/new-artefact`.
- [Artefacts](../reference/artefacts.md): the definitions of today, one row each.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
