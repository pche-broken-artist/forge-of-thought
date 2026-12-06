---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 849fa9e359b17d60
inputs:
  - projects/forge/10-intent.md#Elicitation
  - templates/artefact-definition.md
  - CLAUDE.md#Document chain
---

# Elicitation

Elicitation is the process by which the principal (the person whose
thinking is being forged) and Claude find an artefact together. This
page explains what elicitation is, how a definition shapes it and why
it is built this way. It is written for anyone who uses the forge,
extends it with an artefact of their own or evaluates how it works.

## What it is

An artefact is a document of the chain: one of the versioned
documents that an idea travels through, from a brief onward (see
[The document chain](the-document-chain.md)). Other terms used on
this page are explained in one line each in the
[Glossary](../reference/glossary.md). Elicitation is how the
principal and Claude find what such a document holds and form the
knowledge in it.

Elicitation is not any conversation between the two. The
conversation is only its medium. Elicitation uses several
instruments:

- the interview: Claude draws out by questions what the principal
  has not yet put into words;
- research: Claude looks up what is known about a topic;
- sources: external inputs, such as transcripts or documents,
  registered in the project.

Elicitation differs by artefact. The talk over a brief, the talk
over an intent and the talk over a business requirements document
are three different talks. For this reason every kind of artefact
has a definition of its own.

### Three things kept apart

Elicitation keeps three things separate:

- the map: what must be found for the artefact to be complete;
- the process: how the map is walked;
- the template: the skeleton where the result lands.

The map comes before the template.

### What is not elicitation

Some work in the forge looks like a conversation but is not
elicitation:

- composing a recipe (the instructions from which a render is
  made);
- `/setup`, which prepares the forge on a new machine;
- the walkthrough of a reviewer's findings (a walkthrough is the
  way a list of items is worked with the principal, one item per
  message, each closed with a verdict).

### Found together or handed over

The principal chooses, artefact by artefact, how an artefact is
composed. He can find it with Claude by elicitation. He can also
hand it over with a few sentences of what he wants. Claude then
composes the whole and returns it as a proposal for his judgement.
Authorship is the principal's either way.

## How it works

### The definition

Every artefact of the chain has a definition. A definition is a
file, `.claude/skills/forge/states/<state>.md`, worked through the
command `/forge <state>`. It is paired with the artefact's template.
The definition says what the artefact is and how it is found, by
questions, research and sources, and it holds the artefact's rules.
The template says what comes out. Together they are a pair: how to
get there, and what is to come out.

Which artefacts the forge has is the listing of the folder of
definitions. They are listed nowhere else.

### The seven blocks

Every definition has seven blocks, in this reading order:

- **Target**: the artefact's file and its template.
- **Inputs**: what the finding starts from.
- **Aim**: what the elicitation achieves and when the artefact is
  complete. This is the one place where completion is stated.
- **Partner**: Claude's stance. It says what Claude does beyond the
  Aim and what it does not do, who steers the finding and who makes
  the decisions.
- **Map**: what must be found.
- **Instruments**: the mechanisms of the forge that this artefact
  uses in a way of its own. They are cited, never described.
- **Course**: the ways in, the order, and what is offered when the
  Aim's completion is reached. It states no completion of its own.

Every definition carries all seven blocks. A block left empty on
purpose says so, with the reason. It is never silently left out.

Aim and Partner do not repeat each other. Aim says what is true of
the artefact at the end. Partner says what Claude does beyond that.

Some mechanism is shared by every artefact and stays outside the
definition. A definition cites it and never repeats it:

- the form of the conversation;
- one write per round of work;
- versioning with history;
- creation from the template;
- the question of language;
- ending by naming the state the artefact is in.

The skeleton for a new definition is
`templates/artefact-definition.md`. How to write one of your own is
the subject of [Add an artefact](../extend/add-an-artefact.md).

### The Map

A Map is a map of what must be found, not a questionnaire. It names,
in the artefact's own words, the areas the finding looks at or
consciously verifies. It does not prescribe the headings of the
document. It does not prescribe the order of the conversation. It is
neither a list of questions nor a list of criteria.

A Map is walked at the moments its definition names. Walking it means
asking, for each area, whether it has been consciously considered.
At the walk Claude says of each area how it stands:

- found;
- considered and left open;
- considered and found not to apply;
- not looked at.

An area may stay empty when it was considered and found not to apply.
The walk is said aloud, and nothing of it is recorded. How an area is
found depends on the situation: a question, a research step or a
source.

### Work handed over

When the principal hands an artefact over, Claude works the
definition alone. The Map says what must be found. Claude finds it
from what it was given, from research and from the sources. It says
what it assumed and what it chose, with what each choice was chosen
against. It says this in two places:

- in what it returns, as a short list of what the principal might
  have decided otherwise;
- in the artefact, in plain words where each choice stands, until
  the principal has judged it.

Work handed over keeps the bounds the principal sets. Nothing is
derived from it and nothing is done on it before he has judged it.
Every definition is written so that it can be worked either way.

When the artefact is found together, the usual rule holds: where
Claude is unsure, it asks, and it fills no gap by assumption.

## Why

The map stands before the template because a template can be filled
and still miss what the artefact is for. The map says what has to be
found. The template says only where it lands.

Every artefact has a definition of its own because elicitation
differs by artefact.

Every definition carries all seven blocks so that its shape can be
checked.

Why a Map is a map and not a questionnaire, and why its walk is said
aloud and not recorded: the reason is not recorded.

Composing a recipe is not elicitation because it is configuration
from known options, not the finding of knowledge.

The walkthrough of a reviewer's findings is not elicitation because it
has its shape already and nothing in it differs by artefact.

Why `/setup` is not elicitation: the reason is not recorded.

Authorship stays with the principal because the author is the one
who sends a thing into the world and answers for it. Claude is a
tool.

The principal chooses between finding together and handing over
because his attention is the scarce thing. Whether a matter deserves
it is for him to say, not for the forge.

## A worked example

This example is invented. It shows the shape of a Map walk, not any
real artefact of the forge.

Suppose a definition for an artefact called a "team charter" has a
Map with four areas:

- why the team exists;
- who belongs to it;
- what it decides on its own;
- how often it meets.

The principal and Claude have talked over the charter for a while.
The definition says the Map is walked before each write. Claude
walks it aloud:

| Area | How it stands |
|---|---|
| why the team exists | found: the principal stated it in his own words |
| who belongs to it | considered and left open: two roles are still undecided |
| what it decides on its own | not looked at |
| how often it meets | considered and found not to apply: the team meets only on demand |

The walk shows one area not yet looked at. The principal can take it
up now, or leave it for later. Nothing of the walk is written into
the charter or into any record. The template of the charter decides
where the findings land, whatever order they were found in.

## See also

- [The document chain](the-document-chain.md): how the definitions
  make the chain a star.
- [Add an artefact](../extend/add-an-artefact.md): writing a
  definition of one's own.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
