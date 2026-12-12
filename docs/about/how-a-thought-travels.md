---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 94873452563db785
inputs:
  - CLAUDE.md#Document chain
  - projects/forge/40-solution-design.md#How the parts work together
  - projects/forge/10-intent.md#POS.0110
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.0130
  - projects/forge/10-intent.md#POS.1800
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#POS.1400
  - projects/forge/10-intent.md#POS.2230
  - projects/forge/10-intent.md#POS.0400
  - projects/forge/10-intent.md#POS.0540
  - projects/forge/10-intent.md#POS.1860
  - projects/forge/10-intent.md#POS.0710
  - projects/forge/10-intent.md#POS.0180
  - projects/forge/10-intent.md#POS.1100
  - projects/forge/10-intent.md#POS.1520
---

# How a thought travels through the forge

A thought in the forge is a piece of someone's thinking that travels a
chain of versioned documents, from a rough brief to a saved release.
This page follows one invented, generic thought through every station
it can meet, in the order it meets them. It is for anyone who wants to
see the whole journey before reading about any one part: a user, an
extender or an evaluator.

## What it is

The journey belongs to the principal, that is, the person whose
thinking is being forged. Claude works beside the principal through
the whole journey. It proposes, and the principal decides.

The thought passes through these stations:

- a brief, where it arrives rough;
- the intent, where it is chiselled into positions;
- the layers below the intent, as many as the project needs;
- the reviewers, who press on the documents and the thinking at every
  layer;
- research, where a position will rest on what the world already
  knows;
- outputs for every audience, generated from the documents;
- git, where everything is saved and released.

Sources (external files such as transcripts, offers, documents and
standards) and research can arrive at any stage of the journey. They
are not one station on the way.

The documents of the chain are called artefacts. The chain as a whole
is described on [The document chain](the-document-chain.md). Every
term used here has one line in the [Glossary](../reference/glossary.md).

## How it works

### The brief

The thought arrives as a brief. A brief is the principal's own text of
one whole of thinking: what he wants and why, with what he chose to
take from what was found around it. It is free-form, with no required
content and no IDs, only a small header. It holds thoughts to be
processed, not decisions. Its thoughts may be changed, reworked or
dropped later.

A brief can arrive in three ways, all equally valid:

- finished outside the forge, and stored as it came;
- begun outside and finished with Claude;
- born with Claude from the first word.

A brief is rough on purpose. It is composed in a round or two and
then mined into the intent.

### The intent

The intent is the trunk of the chain. It is the consolidated current
state of what the principal wants, in items with stable IDs called
positions. Each position says what the principal holds and why, and
names what it comes from: a brief or a source.

The thought is chiselled into the intent by elicitation, that is, by
Claude asking questions that draw out what the principal has not yet
put into words. The intent is not an append-only log. It is rewritten
for coherence every round. The way to each change (why it changed,
what was said, which research turned it) goes into the intent's
history companion, a separate file beside it.

A matter set aside to be worked later waits in a thread, a file of its
own beside the intent. The intent says what holds.

### The layers below the intent

Below the intent a project takes the layers it needs. None is a
condition of another, and a layer a project does not have is not
missing. Many projects end at the intent.

The layers the forge knows are these:

- **The assignment:** the distilled handover document for the
  recipients, carrying the whole in-scope substance of the intent.
- **The BRD:** the business requirements, below the assignment and
  above the solution design.
- **The user stories:** behaviour seen from the outside, between the
  BRD and the solution design. They are described on
  [The user stories](the-user-stories.md).
- **The solution design:** how the things wanted are realised. It is
  derived from the lowest layer the project has above it.
- **The SAD:** what one solution is built from, and what that does to
  the architecture as it stands. It is described on
  [The SAD](the-sad.md).

Each artefact names its inputs in its definition. The number in a
file name orders the files and prescribes no sequence.

The diagram shows the artefacts with their inputs. A solid arrow is
the usual input. A dashed arrow is an input taken where the layers in
between are not there.

```mermaid
flowchart TD
    SRC[Sources] -.-> BRIEF
    RES[Research] -.-> BRIEF
    SRC -.-> INTENT
    RES -.-> INTENT
    BRIEF[Brief] --> INTENT[Intent]
    INTENT --> ASSIGN[Assignment]
    ASSIGN --> BRD[BRD]
    BRD --> US[User stories]
    US --> SD[Solution design]
    INTENT -.-> US
    INTENT -.-> SD
    ASSIGN -.-> SD
    BRD -.-> SD
    SD --> SAD[SAD]
    BRD -.-> SAD
```

The SAD cites what the layers above it already hold (a part of the
solution design, a requirement, a decision) and adds only what is its
own. It may also be made before the solution design. Its elements are
then carried in full.

### The reviewers

At every layer, blind reviewers press on what was written. They are
isolated subagents, that is, separate runs of Claude that read the
files they are given and never see the working conversation. There
are three kinds, each with a strictly separate job:

- **The critic** (`/critique`): reads the quality of the documents.
- **The challenger** (`/challenge`): reads the substance of the
  thinking.
- **The checks** (`/check`): read mechanical conformance with the
  conventions.

Each runs by hand, on the principal's word. Each files an immutable,
dated report. Its findings are settled by walkthrough, that is, one
item at a time, each closed by the principal's verdict, and written in
one round. Why they never see the conversation is described on
[The isolated reviewers](isolated-reviewers.md).

### The research

Research is run where a position, a layer of the chain or a design
will rest on what the world already knows. Claude first shows a plan:
the purpose, the angles from which the topic is looked at, the
assumptions, what is left out, and the questions, each answered by one
kind of evidence. The principal confirms the plan in a walkthrough
before anything is searched. A quick research answers one question. A
deep one sends one isolated agent per question and ends with Claude's
synthesis of their notes. How a plan is made is described on
[How a research is made](the-research.md).

### The outputs

Outputs for every audience are generated from the artefacts through
recipes. A recipe is a versioned file that holds the inputs, the
audience, the instructions and the output template of one output. The
output it makes is a render: a pitch, an architecture picture, an
executive summary, the repository README. A render is never edited by
hand. What is iterated is its recipe. How this works is described on
[Renders and recipes](renders-and-recipes.md).

Where the project needs work of its own, Claude makes a work product
beside the renders: a model, an analysis, a worked task, in whatever
form the work needs. It takes its inputs from the chain and the
resources, adds its own work, and what it shows flows back into the
intent. It is described on [The work product](the-work-product.md).

The documentation of a project is generated the same way, never
composed by hand.

### Saving and releasing

Everything is saved to git and released. A save runs a light check
and commits and pushes the work. A release runs its checks, has them
settled, regenerates the README and the release notes, and then saves
with a release message and a tag of its version. The documentation is
offered in a release.

### The main courses of events

- **A round of work:** Claude reads the definition of the target
  artefact, the conversation runs, and one write at the round's end
  changes the artefact, appends its records and brings the ledger
  current.
- **A review:** one isolated agent runs, its report is filed with IDs,
  and its findings are settled by walkthrough and written in one round.
- **A render:** an isolated subagent generates the output from a
  recipe and its inputs and writes where they came from.
- **Persistence:** a save checks, commits and pushes, and a release
  checks, regenerates and saves with its tag.

The ledger is the overview of a project's state, made from its
documents and their records whenever it is read.

## Why

- **The brief is rough** because a required structure would force
  premature tidiness. The chiselling belongs to the intent, and a
  brief polished until the intent has nothing left to do has gone too
  far.
- **The intent lives in a file** because chat context dies, and
  anything of value must live in a file. It is the document to read
  when returning to a project after weeks, instead of digging through
  old conversations.
- **The way to a position stays out of it** so that the intent says
  what holds. The way is written into the history in the same step,
  while the whole context is at hand.
- **The assignment leaves nothing out in silence** because a silent
  omission is a defect. Leaving a matter out is legitimate only as an
  explicit delegation.
- **A layer is written only where it is worth it.** A solution design
  is worth writing where the way is not obvious, where a choice has a
  price, or where two hands would solve the same matter differently if
  it were not written down. The principal says whether it is.
- **The reviewers are blind** because that blindness is the source of
  their value.
- **A reviewer runs only on the principal's word** because a run costs
  tokens, some checks a great deal. What is spent is the principal's to
  decide.
- **A research is planned first** because its quality is made by how
  the topic is broken into questions, not by the searching. The plan
  is where the principal sees the questions before they cost anything.
- **A source does not enter the intent by being registered.** When
  its content does enter, it is the principal's explicit act, cited
  with provenance. What someone said in a meeting is never silently
  made into the principal's own position.
- **A render is never edited by hand** because the artefacts stay the
  source of truth. A recipe fixes the structure, never the wording,
  because fixed text would turn the recipe into the render.
- **A work product is its own kind** because stretching the render to
  cover it would have cost the rule that a render is never edited by
  hand.
- **Save and release are two commands.** The reason is not recorded.

## A worked example

An invented thought: a team wants new colleagues to get their access
on their first day.

1. The principal writes a brief of a few topics: what he wants, why,
   and what is still open.
2. With Claude he mines it into the intent. Over several rounds the
   topics become positions, each with its reason. A question nobody
   can answer yet waits in a thread.
3. One position will rest on how other organisations handle first-day
   access. Claude proposes a research plan, the principal confirms
   it, and the notes are filed in the project's research.
4. A challenger reads the intent without the conversation and asks
   what happens when a colleague's manager is away. The principal
   settles the challenge by walkthrough, and the intent changes.
5. The project needs no solution of its own written down, so its
   chain ends at the intent. Another project might go on to an
   assignment, a BRD or a solution design.
6. A recipe generates a one-page summary of the intent for the team.
7. The work is saved, and a release tags its version.

## See also

- [The document chain](the-document-chain.md): the chain as a star.
- [The user stories](the-user-stories.md): the stories, the layer
  between the BRD and the solution design.
- [The SAD](the-sad.md): the SAD, what one solution is built from and
  what the change does to the architecture as it stands.
- [The isolated reviewers](isolated-reviewers.md): why the reviewers
  never see the conversation.
- [How a research is made](the-research.md): how a research is planned
  before it is searched.
- [Renders and recipes](renders-and-recipes.md): how an output is
  generated from the artefacts.
- [The work product](the-work-product.md): an output made with work of
  its own.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
