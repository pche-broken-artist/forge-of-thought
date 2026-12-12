---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 62edcbe39ecbf236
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
  - .claude/skills/forge/states/sad.md#Inputs
  - projects/forge/10-intent.md#POS.0100
  - projects/forge/10-intent.md#POS.0140
  - projects/forge/10-intent.md#POS.0580
  - projects/forge/10-intent.md#POS.0700
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.1430
---

# The document chain

The document chain is the set of versioned documents that an idea
travels through in Forge of Thought, from the idea put together to as
far as the project needs it taken. This page explains how the chain is
shaped, why it is a star rather than a fixed line, and how it grows.
It is for anyone who uses the forge, extends it or weighs it up.

## What it is

The chain belongs to the principal, that is, the person whose
thinking is being forged and who has the final word on all content.
Each document of the chain is an artefact, and the principal composes
it with Claude's help. Every term used here has its line in the
[Glossary](../reference/glossary.md).

A chain starts at a [brief](the-brief.md). A brief is the principal's
text of one whole of thinking, put together from his thought.

The trunk of the chain is [the intent](the-intent.md). The intent is
mined from the briefs the principal names.

Below the intent a project takes the layers it needs. No layer is a
condition of another. A layer a project does not have is not missing:
the chain ends where the project needs it to, and many projects end at
the intent.

Today the forge has these artefacts below the intent:

- the assignment: the substance of the intent handed to its
  recipients, who may be teams, colleagues or the principal's future
  self;
- [the BRD](the-brd.md): the business requirements below the
  assignment;
- [the user stories](the-user-stories.md): the stories below the BRD;
- the solution design: how the things wanted are realised;
- [the SAD](the-sad.md): the artefact that draws on the solution
  design as a sibling.

Which artefacts exist is the listing of the folder
`.claude/skills/forge/states/`, one definition each. They are listed
nowhere else. The table of [Artefacts](../reference/artefacts.md) is
made from the same definitions. The reason the folder is the only
list is not recorded.

## How it works

### Every artefact has a definition

Every artefact of the chain has a definition. A definition is a file
in `.claude/skills/forge/states/` that says what the artefact is, how
it is found by questions, research and sources, and which rules it
keeps. It stands beside the artefact's template as a pair. The
definition says how the artefact is found. The template says what
comes out. [Elicitation](elicitation.md) explains what a definition
is in full.

Work on an artefact is called by the name of the artefact:
`/forge <state>`, for example `/forge intent` or `/forge assignment`.
The command `/forge` reads the definition of that state and follows
it.

### The chain is a star

Each definition declares its own inputs. So the chain is not a fixed
line from top to bottom. It is a star: any artefact can be the input
of another.

A new layer branches from any artefact by adding one definition. The
command `/forge` itself never changes when a layer is added. A new
kind of artefact is added by one command, `/new-artefact <name>`, as
[Add an artefact](../extend/add-an-artefact.md) shows.

### The inputs of today's chain

The diagram shows the artefacts of today's chain, each with the
inputs its definition declares. A solid arrow leads from an input to
the artefact made from it. A dotted arrow from a file put in by
someone else is a way in that is not a parent of the chain. Such a
file yields a work product in `work/`, never an artefact of the chain.
The dotted arrow from the solution design to the SAD marks a sibling
that is cited, not a parent.

```mermaid
flowchart TD
    T["The principal's thought"] --> B["Brief<br/>00-brief.md"]
    B -->|"the briefs the principal says to mine"| I["Intent<br/>10-intent.md"]
    I --> A["Assignment<br/>20-assignment.md"]
    A --> BRD["BRD<br/>30-brd.md"]
    I -->|"where there is no assignment"| BRD
    F1["A file someone gave"] -.-> W1["BRD draft as a work product"]
    BRD --> US["User stories<br/>35-user-stories.md"]
    I -->|"for a small change"| US
    F2["A requirements document of someone else"] -.-> W2["Stories as a work product"]
    I -->|"the lowest layer above it"| SD["Solution design<br/>40-solution-design.md"]
    A -->|"the lowest layer above it"| SD
    BRD -->|"the lowest layer above it"| SD
    US -->|"the lowest layer above it"| SD
    I -->|"one parent: the lowest layer above it"| SAD["SAD<br/>50-sad.md"]
    A -->|"one parent: the lowest layer above it"| SAD
    BRD -->|"one parent: the lowest layer above it"| SAD
    US -->|"one parent: the lowest layer above it"| SAD
    SD -.->|"cited as a sibling, never the reverse"| SAD
```

Read the arrows this way:

- The brief is made from the principal's thought, however it arrives.
- The intent is made from the briefs the principal says to mine.
- The assignment is made from the intent.
- The BRD has one parent: the assignment, or the intent where the
  project has no assignment. A file someone gave yields a BRD draft
  that is always a work product, never the BRD of the chain.
- The user stories have one parent: the BRD, or the intent where the
  change is small and the principal says so. A requirements document
  of someone else yields stories that are a work product.
- The solution design is made from the lowest layer the project has
  above it: the intent alone, the assignment, the BRD or the user
  stories, with whatever stands above that.
- The SAD has one parent from the same four: the lowest layer the
  project has above it. Where the project has a solution design, the
  SAD cites it as a sibling it draws on. The solution design never
  draws on the SAD.

The reason the SAD draws on the solution design and never the reverse
is not recorded.

### Files are numbered in tens

The files of the chain are numbered in tens: `00-brief.md`,
`10-intent.md`, `20-assignment.md`, `30-brd.md`,
`40-solution-design.md`, `50-sad.md`. The gaps leave room for a layer
to be added without renaming or renumbering anything. The user
stories, `35-user-stories.md`, stand in such a gap. The number orders
the files. It prescribes no sequence of work.

### Changes go into the intent first

A change of substance goes into the intent first. From there it
propagates down the whole chain the project has, and each lower layer
is brought to it. Only wording is fixed in a lower layer directly.

A change may also come from below. When solving shows that what is
wanted cannot be had, or must be wanted differently, the intent
changes first and the layers follow. If the principal dictates
substance straight into a lower layer, the matching change of the
intent is proposed in the same step.

### The chain never spans two principals

The chain never spans two principals. The layers below the
assignment grow in the same project, by the same principal's hand.
What a recipient does with an assignment handed to him is his own run
of the forge. The assignment then becomes his brief, by his own hand.
The reason the chain stops at one principal is not recorded.

## Why

- **A star, not a fixed line.** Each definition declares its own
  inputs. Because of that, a future layer branches from any artefact
  by adding one definition, and nothing that exists is reworked.
- **Work called by the name of the artefact.** Knowing the name of
  the target artefact is knowing the command. Nothing has to be
  memorised as layers are added.
- **Layers taken as needed.** Many projects end at the intent, where
  what is wanted needs no solution written down. So a layer a project
  does not have is not missing: `/forge` and the checks say nothing of
  it.
- **Numbering in tens.** Later layers can be added without renaming
  anything that exists.
- **Intent first.** The reason a change of substance goes into the
  intent before the lower layers is not recorded.

## A worked example

A principal starts a project `<slug>` with an idea. With
`/forge brief` he puts the idea together into `00-brief.md`. With
`/forge intent` Claude helps him mine the brief into `10-intent.md`.
For a while the project ends there, and nothing is reported as
missing.

Later the principal wants business requirements. The project has no
assignment. He works `/forge brd` and names the intent as the parent.
The BRD, `30-brd.md`, cites the positions of the intent. No
assignment is invented for it.

Then he finds that the way to realise it is not obvious. He works
`/forge solution-design`. Its definition takes the lowest layer the
project has above it, here the BRD, with the intent above that.

While designing, he finds that one thing he wanted cannot be had as
stated. He changes the intent first. Then the BRD and the solution
design are each brought to the new intent.

## See also

- [The brief](the-brief.md): the first artefact.
- [The intent](the-intent.md): the trunk.
- [The BRD](the-brd.md): the business requirements below the
  assignment.
- [The user stories](the-user-stories.md): the stories below the BRD.
- [The SAD](the-sad.md): the SAD, which draws on the solution design
  as a sibling.
- [Elicitation](elicitation.md): what a definition is.
- [Add an artefact](../extend/add-an-artefact.md): adding a kind of
  artefact with `/new-artefact`.
- [Artefacts](../reference/artefacts.md): the definitions of today,
  one row each.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
