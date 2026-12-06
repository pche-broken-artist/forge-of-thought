---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: c2610d5c680bee1b
inputs:
  - CLAUDE.md#Document chain
  - projects/forge/40-solution-design.md#How the parts work together
  - projects/forge/10-intent.md#POS.0110
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.0130
  - projects/forge/10-intent.md#POS.1800
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.0400
  - projects/forge/10-intent.md#POS.0540
  - projects/forge/10-intent.md#POS.1860
  - projects/forge/10-intent.md#POS.0710
  - projects/forge/10-intent.md#POS.0180
  - projects/forge/10-intent.md#POS.1100
  - projects/forge/10-intent.md#POS.1520
---

# How a thought travels through the forge

The forge is a workshop where one idea is turned into a chain of
versioned documents, reviewed blind and saved. This page follows one
invented thought from the rough text where it starts to the release
that carries it. It is for anyone who wants the whole journey in one
picture before reading about any single station: a person who uses
the forge, a person who extends it, or a person who evaluates it.

## What it is

The journey belongs to the principal (the person whose thinking is
being forged). Claude works beside the principal. It proposes, keeps
order and writes, and the principal decides. The journey is a
sequence of documents, each one made from the one above it, together
called the [document chain](the-document-chain.md). Every document of
the chain is an artefact. Every artefact has a definition that says
what it is and how it is found. Terms of the forge are listed one
line each in the [Glossary](../reference/glossary.md).

Not every station is a document of the chain. Beside the chain stand
these:

- reviews (blind readings of the documents and of the thinking);
- research (answers about what the world already knows);
- renders (outputs for an audience, generated from the artefacts);
- work products (outputs made with work of their own);
- the documentation (pages generated the same way as renders);
- git (where everything is saved and released).

## How it works

### The brief

A thought arrives as a brief. A brief is the principal's text of one
whole of thinking: what the principal wants and why. It is free-form.
It needs no structure, no IDs and only a minimal header. It holds
thoughts to be processed, not decisions. It is rough on purpose:
neither perfect nor detailed. It may come in one of three ways:

- finished from outside, stored as it came;
- begun outside and finished with Claude;
- born with Claude from the first word.

### The intent

The brief is mined into the intent. The intent is the working
document: the current state of what the principal wants, as items
with stable IDs. Claude draws out by questions what the principal has
not yet put into words, and the brief's thoughts are sifted. Not all
of them survive. In the owners' image the thought is chiselled.

The intent is rewritten for coherence every round. It is not a log.
What changed and why goes into a history beside it, written in the
same step as the change. A matter that is still being worked waits
in a thread (a file of its own beside the intent).

### The layers below the intent

Below the intent a project takes the layers it needs. None is a
condition of another. Many projects end at the intent, where what is
wanted needs no solution written down. A layer a project does not
have is not missing.

The layers the forge knows are these:

- **the assignment**: the handover document for the recipients,
  complete and self-contained, carrying the whole in-scope substance
  of the intent;
- **the BRD**: the business requirements, below the assignment;
- **the [user stories](the-user-stories.md)**: behaviour seen from
  the outside, made from the BRD or, for a small change, from the
  intent;
- **the solution design**: how the things wanted are realised, made
  from the lowest layer the project has above it.

Which artefacts the forge has is given by the listing of their
definitions. The files of the chain are numbered with gaps of ten.
Because of the gaps, a layer can be added without renaming anything.

```mermaid
flowchart TD
    SRC[sources and research<br/>arrive at any stage] -.-> B
    SRC -.-> I
    B[brief] --> I[intent]
    I --> A[assignment]
    A --> BRD[BRD]
    BRD --> US[user stories]
    I -. small change .-> US
    I -. lowest layer above .-> SD[solution design]
    A -.-> SD
    BRD -.-> SD
    US -.-> SD
```

A solid arrow is the input of a layer. A dotted arrow into the
solution design means that the design is made from whichever of those
layers is the lowest the project has.

### Sources and research, at any stage

External inputs, such as transcripts, offers, documents and
standards, are registered as sources. They may arrive at any stage:
before the brief as material for writing it, during the work on the
intent, or after. A source is immutable once registered. Registering
it does not mean taking it in. The principal alone decides how and
when a source is used. What someone said in a meeting never becomes
the principal's own position in silence. When it enters the intent,
it is the principal's explicit act, cited with its file.

Research is run where a position, a layer of the chain or a design
will rest on what the world already knows. A research is planned
before anything is searched. The principal confirms the plan in a
walkthrough (one item at a time, with a verdict on each). How the
plan is made is on [How a research is made](the-research.md).

### Blind reviewers at every layer

At every layer, reviewers press on the documents and on the thinking.
Each reviewer runs as a subagent (a separate run of Claude that sees
only the files it is given and never the working conversation).
There are three kinds:

- **the critic**: reads the quality of the documents;
- **the challenger**: reads the substance of the thinking;
- **the checks**: read mechanical conformance with the conventions.

The critic and the challenger each produce a dated report that is
never changed. Their results are settled with the principal by
walkthrough. The checks only report and propose. The principal
decides what is fixed. Why the reviewers never see the conversation
is on [The isolated reviewers](isolated-reviewers.md).

### Outputs, work products and the documentation

Outputs for every audience are generated from the artefacts through
recipes. A recipe holds the inputs, the audience, the instructions and
the output template in one versioned file. The output is called a
render, and it is never edited by hand. What is iterated is the
recipe, and the render is generated again from it. A render assigns
nothing and is not part of the chain. See
[Renders and recipes](renders-and-recipes.md).

Where the project needs work of its own, such as a model, an analysis
or a worked task, a work product is made beside the renders. It takes
its inputs from the chain and the resources, adds work of its own and
is iterated. What it shows flows back into the intent. See
[The work product](the-work-product.md).

The documentation is generated the same way: pages of one topic each,
made from a documentation map and never composed by hand.

### Saved and released

Everything is saved to git. A save runs a light check, commits and
pushes, in seconds. A release runs its checks and settles them with
the principal. It regenerates the README and the release notes, and
then saves with the release message and a tag.

### The main courses of events

- **A round of work**: Claude reads the definition of the target
  artefact, the conversation runs, and one write at the round's end
  changes the artefact, appends its records to the history and brings
  the ledger (the file of the project's state, made from the
  documents) up to date.
- **A review**: one isolated agent is launched, its report is filed,
  and its results are settled by walkthrough and written in one round.
- **A render**: an isolated agent generates the output from a recipe
  and its inputs, and the designed file is made from the render later,
  only on the principal's command.
- **Persistence**: a save checks, commits and pushes, and a release
  checks, regenerates the README and the release notes and saves with
  the release message.

## Why

- **The brief is rough on purpose.** A required structure would force
  premature tidiness. The chiselling belongs to the intent. A brief
  polished until the intent has nothing left to do has gone too far.
- **The intent lives in a file.** Chat context dies, and anything of
  value must live in a file. The intent is the document to read when
  returning to a project after weeks, instead of digging through old
  conversations.
- **The assignment leaves nothing out.** A silent omission is a
  defect. Leaving a matter out is legitimate only as an explicit
  delegation.
- **The layers are taken, not required.** A solution design is worth
  writing where the way is not obvious, where a choice has a price, or
  where two hands would solve the same matter differently if it were
  not written down. Whether it is written, the principal says.
- **The reviewers are blind.** That blindness is the source of their
  value. They run only on the principal's word. That is because a run
  costs tokens, and what is spent is the principal's to decide.
- **Research is planned first.** The quality of a research is made by
  breaking the topic into questions, not by the searching. The plan is
  where the principal sees the questions before they cost anything.
- **Renders are generated, never edited.** The artefacts stay the one
  source of truth.
- **A work product is a kind of its own.** Stretching the render to
  cover it was weighed and dropped. It would have cost the rule that a
  render is never edited by hand.
- **Save and release are two steps.** The renders cost minutes and
  tokens beyond reason at every save. With the renders made at the
  release only, the README is current at every release, and stale in
  between visibly, never silently.
- **The documentation is generated.** The reason is not recorded.

## A worked example

An invented thought: a team wants to replace its weekly status
meeting with a written update.

1. The principal writes a brief of a few paragraphs: what is wrong
   with the meeting, what the written update should give, and what is
   still open. Two transcripts of past meetings are registered as
   sources beside it.
2. With Claude, the brief is mined into the intent. Claude asks what
   the update must answer and for whom, and some thoughts of the brief
   are dropped. The question of who reads the update first waits in a
   thread.
3. A challenger reads the intent blind and asks what happens to the
   decisions the meeting used to take. The principal settles it by
   walkthrough, and the intent changes in the next round.
4. The principal wants to know how other teams run written updates.
   A research is planned, confirmed and run, and one position of the
   intent now rests on it.
5. The team is to receive the change, so an assignment is written
   from the intent. No BRD, no user stories and no solution design are
   needed. The chain ends at the assignment.
6. A short pitch for the team is generated from the intent through a
   recipe.
7. The work is saved, and a release records it.

## See also

- [The document chain](the-document-chain.md): the chain as a star.
- [The user stories](the-user-stories.md): the stories, the layer
  between the BRD and the solution design.
- [The isolated reviewers](isolated-reviewers.md): why the reviewers
  never see the conversation.
- [How a research is made](the-research.md): how a research is
  planned before it is searched.
- [Renders and recipes](renders-and-recipes.md): how an output is
  generated from the artefacts.
- [The work product](the-work-product.md): an output made with work
  of its own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
