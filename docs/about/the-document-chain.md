---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: eeb99afbdf4abbfb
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

The document chain is the set of versioned documents a thought
travels through, from the idea put together onward. This page
explains how the chain is shaped, why it is a star of definitions
rather than a fixed line, and how it grows. It is written for anyone
who uses the forge, extends it or weighs it.

## What it is

Each document of the chain is an artefact. The chain starts at a
brief ([The brief](the-brief.md)), the principal's text of one whole
of thinking. The principal is the person whose thinking is being
forged and who has the final word on all content. The trunk of the
chain is the intent ([The intent](the-intent.md)).

Below the intent a project takes the layers it needs. No layer is a
condition of another. A layer a project does not have is not
missing: `/forge` and the checks say nothing of it. Many projects end
at the intent, and the chain ends where the project needs it to.

The artefacts of today's chain are these:

- the brief (`00-brief.md`, and any `00-brief-<name>.md`);
- the intent (`10-intent.md`);
- the assignment (`20-assignment.md`), which carries the intent to
  its recipients;
- the BRD (`30-brd.md`): the business requirements, see
  [The BRD](the-brd.md);
- the user stories (`35-user-stories.md`), see
  [The user stories](the-user-stories.md);
- the solution design (`40-solution-design.md`): how the things
  wanted are realised.

Which artefacts the forge has is the listing of the directory
`.claude/skills/forge/states/`, one definition each. They are listed
nowhere else. The table of artefacts in the README is rendered from
the definitions. The definitions of today stand one row each in
[Artefacts](../reference/artefacts.md). The reason the artefacts are
listed in one place only is not recorded.

## How it works

### Every artefact has a definition

Every artefact has a definition: its state file
`.claude/skills/forge/states/<state>.md`, paired with the artefact's
template. The definition says what the artefact is, how it is found
(by questions, research and sources) and which rules hold for it. The
template says what comes out. What a definition is in full is
explained in [Elicitation](elicitation.md). Every other term of the
forge has one line in the [Glossary](../reference/glossary.md).

You work an artefact by naming it: `/forge <state>`, such as
`/forge intent` or `/forge assignment`. The command `/forge` is a
dispatcher. It reads the definition of the state you name and
follows it. Bare `/forge` reports where the project stands instead.

### The chain is a star

Each definition declares its own inputs. So the chain is a star, not
a fixed line. A new layer branches from any artefact by adding one
definition, and the dispatcher never changes.

The number in a file name orders the files. It prescribes no
sequence.

The diagram shows today's artefacts with their inputs as the
definitions declare them. A solid arrow is a parent of the chain. A
dashed arrow is a file someone else gave, which yields a work product
in `work/` and never an artefact of the chain.

```mermaid
flowchart TD
    B["Brief<br/>00-brief.md"]
    I["Intent<br/>10-intent.md"]
    A["Assignment<br/>20-assignment.md"]
    R["BRD<br/>30-brd.md"]
    U["User stories<br/>35-user-stories.md"]
    S["Solution design<br/>40-solution-design.md"]
    F1["A file someone gave<br/>(transcript, offer, document)"]
    W1["Draft BRD<br/>work product in work/"]
    F2["A requirements document<br/>of someone else"]
    W2["Stories<br/>work product in work/"]

    B -->|the briefs the principal says to mine| I
    I --> A
    A --> R
    I -->|where there is no assignment| R
    R --> U
    I -->|a small change, on the principal's word| U
    I -->|the lowest layer above it| S
    A -->|the lowest layer above it| S
    R -->|the lowest layer above it| S
    U -->|the lowest layer above it| S
    F1 -.-> W1
    F2 -.-> W2
```

What each arrow stands for, in words:

- **Brief:** made from the principal's thought, however it arrives,
  with research, sources and Claude's proposals gathered around it.
  The existing intent is read only to know what already stands.
- **Intent:** made from the briefs the principal says to mine,
  approved or not.
- **Assignment:** made from the intent.
- **BRD:** one parent, named by the principal: the assignment, or the
  intent where the project has no assignment. No assignment is
  invented for it.
- **User stories:** one parent, named by the principal: the BRD, or
  the intent where the change is small, the ask precise and without
  further impact, and the principal says so.
- **Solution design:** made from the lowest layer the project has
  above it (the intent alone, the assignment, the BRD or the user
  stories) and whatever stands above that.

A file the principal puts in (a transcript, an offer, a document of
someone else) is a way in, not a parent of the chain. It yields a
draft BRD that is always a work product in `work/`, never
`30-brd.md`. A requirements document of someone else yields stories
that are a work product in the same way, never `35-user-stories.md`.

### Files are numbered in tens

Files in the chain are numbered in tens: `00-brief.md`,
`10-intent.md`, `20-assignment.md`. The gaps of ten leave room for a
layer to be added without renaming or renumbering anything that
exists. The user stories at 35, between the BRD at 30 and the
solution design at 40, sit in such a gap.

### A change of substance goes into the intent first

A change of substance goes into the intent first. From there it
propagates down the whole chain the project has: each lower layer is
brought to it. Only wording is fixed in a lower layer directly.

The change may come from below. When solving shows that what is
wanted cannot be had, or must be wanted differently, the intent
changes first and the layers follow. If the principal dictates
substance straight into a lower layer, the matching change of the
intent is proposed in the same step.

### The chain never spans two principals

The layers below the assignment grow in the same project, by the
same principal's hand, when he chooses to take his own thought
further. A recipient who is handed an assignment runs the forge
himself in his own instance (one installation of the forge): the
assignment becomes his brief. An assignment is self-contained for
exactly that. The chain never spans two principals.

### The chain grows by one definition

The chain grows by adding a layer's definition, without reworking
anything that exists. A new kind of artefact is added by one command,
`/new-artefact <name>`; how is said in
[Add an artefact](../extend/add-an-artefact.md).

## Why

- **A star, not a line.** Work is invoked by the name of the target
  artefact. Knowing the name of an artefact is knowing the command,
  with nothing to memorise as layers are added. Because each
  definition declares its own inputs, a new layer can branch from any
  artefact without touching the dispatcher.
- **No layer a condition of another.** Many projects end at the
  intent, where what is wanted needs no solution written down. A
  solution design is worth writing where the way is not obvious,
  where a choice has a price, or where two hands would solve the same
  matter differently if it were not written down. Whether it is
  written is the principal's word.
- **Numbering in tens.** Later layers can be added without renaming
  anything that exists.
- **A file of someone else yields a work product.** What someone said
  is never silently promoted to the principal's position.
- **Substance in the intent first.** The rule is recorded; the reason
  for it is not recorded.
- **The listing of the directory as the one list of artefacts.** The
  reason is not recorded.
- **One principal per chain.** What a recipient does with an
  assignment is his own run of the forge, and the assignment is made
  self-contained so that it can become his brief. Beyond that, the
  reason is not recorded.

## A worked example

A principal has an idea for a small change in a project with the
placeholder slug `example-slug`.

1. He puts the idea together with `/forge brief <name> example-slug`.
   The result is `00-brief.md`.
2. He has it mined with `/forge intent example-slug`. The result is
   `10-intent.md`, the trunk.
3. The change is small and the ask precise, and he says so. The user
   stories take the intent as their parent:
   `/forge user-stories example-slug` makes `35-user-stories.md`.
4. The way to realise the stories is not obvious, so he wants a
   solution design. `/forge solution-design example-slug` makes
   `40-solution-design.md` from the user stories, the lowest layer
   above it, and the intent above them.

The project has no assignment and no BRD. Neither is missing, and
`/forge` says nothing of them. If later solving shows that the change
must be wanted differently, the intent is changed first and the
stories and the solution design are brought to it.

## See also

- [The brief](the-brief.md): the first artefact.
- [The intent](the-intent.md): the trunk.
- [The BRD](the-brd.md): the business requirements below the
  assignment.
- [The user stories](the-user-stories.md): the stories below the BRD.
- [Elicitation](elicitation.md): what a definition is.
- [Add an artefact](../extend/add-an-artefact.md): adding a kind of
  artefact with `/new-artefact`.
- [Artefacts](../reference/artefacts.md): the definitions of today,
  one row each.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
