---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 488e4e95ece961f5
inputs:
  - CLAUDE.md#What this workspace is
  - projects/forge/10-intent.md#Essence
  - projects/forge/10-intent.md#POS.0005
  - projects/forge/10-intent.md#POS.0010
  - projects/forge/10-intent.md#POS.0070
  - projects/forge/10-intent.md#POS.0780
  - projects/forge/10-intent.md#POS.0330
  - projects/forge/10-intent.md#POS.0600
  - projects/forge/10-intent.md#POS.0620
  - projects/forge/10-intent.md#REJ.0125
  - projects/forge/10-intent.md#REJ.0130
---

# What the forge is and is not

Forge of Thought is a place for forging thoughts: a workshop where
thought is tempered and shaped. This page says what the forge is,
what it is not, and why it is so. It is written for anyone who meets
the forge for the first time: someone who will use it, someone who
will extend it, or someone who is judging whether it fits.

## What it is

The forge is a general engine for forging any thought. An idea of
any kind travels a chain of versioned documents, starting from the
idea put together. Along the way it is reviewed by reviewers kept
apart from the working conversation. The subject matter is
deliberately unconstrained. Examples of a subject:

- a process redesign;
- a platform initiative;
- an organisational topic;
- anything else.

The forge is bound to no person and to no management relationship.
It began as one person's tool. That origin is now an instance fact
(a fact of one installation), not a property of the system.

Two roles work in it:

- **The principal:** whoever's thinking is being forged. The
  principal supplies ideas, answers and decisions, and has final
  authority on all content.
- **Claude:** the principal's cognitive extension, not a supplier.
  It owns structure, order, process discipline and the hygiene of
  the documents.

Those who receive what the forge produces are the recipients. They
may be teams, colleagues, or the principal's own future self.

"Cognitive extension" means an amplifier of the principal's
thinking, never its substitute. Claude criticises, challenges,
inspires and lays out options. The principal composes. Content
enters only when the principal takes it up, never on Claude's
proposal alone.

The forge runs in Claude Code, Anthropic's agent for the command
line. The slash commands, skills, agents and hooks are the mechanisms
of Claude Code. The forge is what those mechanisms are told.

## What it is not

- **Not a program.** Nothing is implemented in the forge. The engine
  specifies.
- **Not a delivery tool.** A run of the forge ends where its owner is
  satisfied. The outcome is an artefact (a document of the chain) that
  the principal stands behind, and nothing further. An intent may be
  immaterial and carry no delivery at all. Sponsorship, funding,
  adoption and delivery outcomes are outside the forge's scope and
  outside its sight.
- **Not a chat.** State lives in files, never only in the
  conversation. What is in a file survives the session (one sitting
  of work with Claude). What lives only in the conversation does not.
- **Not tied to one domain.** The mechanics of the chain are the same
  whatever the subject. The machinery that forges a platform
  assignment would equally forge a tabletop role-playing campaign: an
  intent of the story, then materials made from it for the one who
  runs the game.

The door to delivery stays open, not closed. The forge may one day
feed a delivery chain. Whether a delivery side would be grown as
layers of the forge or as a separate framework is deliberately left
undecided.

## How it works

A chain starts at a brief (the idea put together), and its trunk is
the intent: the document that holds what the principal wants and
why. Below the intent a project takes the layers it needs, such as
an assignment, a business requirements document, user stories or a
solution design. None of them is a condition of another. A layer
that a project does not have is not missing.

The chain grows by adding the definition of a layer, without
reworking anything that already exists. Files and IDs are numbered
with gaps. That way a layer can be added without renaming anything.

[How a thought travels through the forge](how-a-thought-travels.md)
follows one thought along this course.
[The principal and Claude](the-principal-and-claude.md) sets out the
two roles and the rule between them.

## Why

**Why a general engine.** The founding framing named the forge as
one person's tool for briefing the people who reported to him. That
framing was dropped as the identity of the system. The recorded
reason: it describes the first instance, not the engine.

**Why the chain ends where the project needs it to.** The primary
ambition is the full chain: from a raw idea, layer by layer, to a
specification ready for implementation. Yet a run ends where its
owner is satisfied, and its outcome is an artefact the principal
stands behind. Many projects therefore end at the intent. Every
design decision is made with the possible growth in mind.

**Why the name.** Thoughts are the raw material, of whatever kind,
and nothing is presumed about them. Forged artefacts are the product.
The name was chosen with the full chain in view, from the assignment
through a business requirements document and a solution design to a
full deck ready for realisation. In daily speech the short form
"Forge" is expected.

**Why "thought" and not "assignment".** An assignment is one place a
chain may end. It is not the goal. So any subtitle or one-line
description of the forge presents it as a place where thoughts are
forged, and never names the assignment as the goal. The forge's own
subtitle is "*A workshop where thought is tempered and shaped.*"

**Why not the other names.** Several names were considered:

- "Cascade": rejected. It literally names the waterfall.
- "Foundry": rejected. It collides with the names of existing
  products.
- "Continuum", "Strata", "Idea Forge", and one name in a language
  other than English: considered. Why they were not chosen is not
  recorded.

**Why sponsorship, funding, adoption and delivery lie outside.** The
forge's scope is drawn so that they lie outside it and outside its
sight. The reason is not recorded.

## A worked example

A principal has one invented thought: the weekly planning of a small
team wastes time, and could be run differently. The thought becomes a
project with the placeholder slug `example-planning`.

```
brief ──> intent ──> (assignment) ──> (further layers)
            ▲
            └── this run ends here
```

1. The principal puts the idea together as a brief.
2. With Claude, the principal works the thought into an intent:
   what is wanted, why, and what is decided. Claude asks, challenges
   and lays out options. The principal decides each one.
3. The principal reads the intent and stands behind it. The change
   to planning is something the principal will carry out with the
   team directly.

The run ends at the intent. No assignment is written, and none is
missing. The project does not need one. If the thought later grows
into work that others must take up, an assignment can be added below
the same intent without reworking it.

## See also

- [How a thought travels through the forge](how-a-thought-travels.md):
  the course of one thought through the forge.
- [The principal and Claude](the-principal-and-claude.md): the two
  roles and the rule between them.
- [Where the forge is going](where-it-is-going.md): the direction the
  forge is developed in.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
