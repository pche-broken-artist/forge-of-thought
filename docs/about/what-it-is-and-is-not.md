---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: f9cb6cc1afaa175a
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

Forge of Thought is a workshop for forging thoughts: an engine in
which any idea is worked into a chain of versioned documents under
review. This page explains what the forge is, what it is not, and
why it is so. It is written for anyone who meets the forge for the
first time: someone who will use it, someone who will extend it, or
someone who is judging whether it fits.

## What it is

The forge is a general engine for forging any thought. The owners
describe it as "a place for forging thoughts", "a workshop where
thought is tempered and shaped". In plain words, an idea is worked
step by step into documents that say precisely what is wanted.

The forge is bound to no person and to no management relationship.
It began as one person's tool. That origin is now an instance fact
(a fact of one installation), not a property of the system.

Two roles meet in it:

- **The principal:** whoever's thinking is being forged. The
  principal supplies ideas, answers and decisions, and has the final
  word on all content.
- **Claude:** the principal's cognitive extension. Claude owns
  structure, order, process discipline and the hygiene of the
  documents. It criticises, challenges, inspires and lays out
  options. It proposes and never decides.

"Cognitive extension" means an amplifier of the principal's
thinking, never its substitute. Nothing enters the content because
Claude proposed it. It enters only because the principal took it
up. The page [The principal and Claude](the-principal-and-claude.md)
explains the two roles and the rule between them.

The subject matter is deliberately unconstrained. Process redesign,
platform initiatives and organisational topics are examples, and so
is anything else. The recipients of an assignment (the document that
hands the substance of a thought to whoever acts on it) may be
teams, colleagues, or the principal's own future self. Every term of
the forge has its line in the [Glossary](../reference/glossary.md).

The forge is not:

- **A program that builds what it describes.** Nothing is
  implemented in the forge. The engine specifies.
- **A delivery tool.** A run of the forge ends where its owner is
  satisfied. The outcome is an artefact (a document of the chain)
  that the principal stands behind, and nothing further. An intent
  may be immaterial and carry no delivery at all. Sponsorship,
  funding, adoption and the outcomes of delivery lie outside the
  forge's scope and outside its sight.
- **A chat.** State lives in files, never only in the conversation.
  What is in a file survives the session (one sitting of work with
  Claude). What lives only in the conversation does not.
- **Tied to one domain.** The mechanics of the chain are the same
  whatever the subject. The machinery that forges an assignment for
  a platform would forge a tabletop role-playing campaign just as
  well: an intent of the story, then materials made from it for the
  game master.

## How it works

An idea travels a chain of versioned documents. The trunk of the
chain is the intent: the document that says what the principal wants
and why. Below the intent, a project takes the layers it needs. The
full chain the forge is built towards runs from a raw idea to a deck
ready for realisation:

```
raw idea
  -> intent
     -> assignment
        -> business requirements
           -> user stories
              -> solution design
                 -> specification ready for implementation
```

The chain ends where the project needs it to. Many projects end at
the intent. The chain grows by adding the definition of a layer,
without reworking anything that exists. Isolated reviewers (agents
that run apart from the working conversation and see nothing of it)
put adversarial pressure on the documents from different angles. The
page [How a thought travels through the forge](how-a-thought-travels.md)
follows one thought through that course.

The forge does not close the door to delivery. It may one day feed a
delivery chain. Experience from use flows back through the principal,
as input like any other. Whether a delivery side would be grown as
layers of the forge or as a separate framework is deliberately left
undecided. The page [Where the forge is going](where-it-is-going.md)
describes the direction the forge is developed in.

## Why

**Why a general engine.** The first framing of the forge named the
one person and the one relationship it was first made for. That
framing was dropped because it describes the first instance, not the
engine.

**Why the name.** Thoughts are the raw material, of whatever kind,
and nothing is presumed about them. Forged artefacts are the product,
and an assignment is one of them. The name was chosen with the whole
chain in mind, from the assignment down to a deck for full
realisation. The short form "Forge" is expected in daily speech.

**Why "thought" and not "assignment".** An assignment is one place a
chain may end, not the goal. For that reason no subtitle or one-line
description of the forge names the assignment as the goal. Each
presents the forge as a place where thoughts are forged. Every design
decision is made with the growth of the chain in mind, and that
growth is why the name says thought.

**Why the chain ends where the project needs it to.** A run ends
where its owner is satisfied. The outcome the forge aims at is an
artefact the principal stands behind, not a delivery. So a project
takes only the layers it needs. Files and identifiers are numbered
with gaps so that a layer can be added later without renaming
anything.

**Why the other names were not chosen.**

- "Cascade" was rejected because it literally names the waterfall.
- "Foundry" was rejected because the name collides with existing
  products.
- "Continuum", "Strata", "Idea Forge" and a name in a language other
  than English were considered. Why each was not chosen, the reason
  is not recorded.

**Why sponsorship, funding, adoption and delivery lie outside.** The
reason is not recorded. What is recorded is the boundary itself: a
run ends with the artefact the principal stands behind.

**Why state lives in files.** What is in a file survives the session.
What lives only in the conversation does not.

## A worked example

A principal has one thought: the weekly planning meeting of a team
should become a written, asynchronous exchange. The thought becomes a
project under a placeholder slug such as `weekly-planning`.

1. The principal and Claude work the thought into an intent. Claude
   asks, challenges and lays out options. The principal decides what
   the intent says.
2. Isolated reviewers read the intent apart from the conversation.
   The principal judges what they raise.
3. The intent now says plainly what the principal wants and why.
   The principal stands behind it and needs nothing more.

The run ends there, at the intent. No assignment is written, no
further layer is added, and nothing is delivered by the forge.
Whether the team adopts the change lies outside the forge. Had the
principal wanted to hand the thought to others, the same project
could later grow an assignment below the intent, without reworking
the intent.

## See also

- [How a thought travels through the forge](how-a-thought-travels.md):
  the course of one thought through the forge.
- [The principal and Claude](the-principal-and-claude.md): the two
  roles and the rule between them.
- [Where the forge is going](where-it-is-going.md): the direction the
  forge is developed in.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
