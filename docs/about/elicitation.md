---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 21b5433fa1c652d5
inputs:
  - projects/forge/10-intent.md#Elicitation
  - templates/artefact-definition.md
  - CLAUDE.md#Document chain
---

# Elicitation

Elicitation is the process by which the principal (the person whose
thinking is being forged) and Claude find an artefact together and
form the knowledge it holds. This page explains what elicitation is,
what a definition is and how its Map is walked. It is for anyone who
works an artefact, writes a definition of their own or judges how
the forge finds what it writes down.

## What it is

Elicitation is not every conversation between the principal and
Claude. In its meaning it is not a conversation at all. The
conversation is the medium. The interview (Claude drawing out by
questions what the principal has not yet put into words) is one
instrument. Research and sources are others.

Three things are kept apart:

- the map: what must be found for the artefact to be complete;
- the process: how the map is walked;
- the template: the skeleton where the result lands.

Elicitation differs by artefact. The talk over a brief, the talk
over an intent and the talk over a BRD are three different talks.
So every kind of artefact has a definition of its own.

A definition is the file that says what an artefact is and how it is
found, by questions, research and sources. It also owns the rules of
that artefact. Each definition is a state file in
`.claude/skills/forge/states/`, worked through `/forge <state>`.
It stands beside the artefact's template as a pair. The definition
says how the principal and Claude get there. The template says what
is to come out. Which artefacts exist is the listing of that folder,
one definition each, and they are listed nowhere else. How the
definitions together shape the chain is told in
[The document chain](the-document-chain.md).

Some work is not elicitation:

- composing a recipe (the versioned file a render is made from): it
  is configuration from known options, not the finding of knowledge;
- `/setup`: the reason is not recorded;
- a walkthrough of a reviewer's findings (the list worked one item
  per message, each closed by the principal's verdict): it has its
  shape already, and nothing in it depends on the artefact.

## How it works

### The seven blocks of a definition

Every definition has seven blocks, in this reading order:

- **Target**: the artefact's file and its template.
- **Inputs**: what the finding starts from.
- **Aim**: what the elicitation achieves and when the artefact is
  complete. This is the one place where completion is stated.
- **Partner**: Claude's stance. It says what Claude does, what it
  does not do, who steers the finding and who makes the decisions.
- **Map**: what must be found.
- **Instruments**: only the mechanisms of the forge that this
  artefact uses in a way of its own. They are cited, never
  described.
- **Course**: the ways in, the order, and what is offered when the
  Aim's completion is reached. It states no completion of its own.

Every definition carries all seven blocks. A block that is empty on
purpose says so, with the reason. It is never silently left out.

Aim and Partner do not repeat each other. Aim says what is true of
the artefact at the end. Partner says what Claude does beyond that,
and cites the Aim.

What every artefact shares stays outside the definition. It is
cited there and never repeated:

- the form of the conversation;
- one write per round;
- versioning with history and the ledger (the state of a project,
  built from its documents);
- creation from the template;
- the language of the artefact;
- ending by naming the state.

The skeleton a new definition starts from is
`templates/artefact-definition.md`. How to write one is told in
[Add an artefact](../extend/add-an-artefact.md).

### The Map

A Map is a map of what must be found, not a questionnaire. It names,
in the artefact's own words, what the finding looks at or
consciously verifies. It does not prescribe the headings of the
document. It does not prescribe the order of the conversation. It is
neither a list of questions nor a list of criteria.

The Map is walked at the moments its definition names. The walk asks
whether each area has been consciously considered. An area may stay
empty when it was considered and found not to apply.

At the walk Claude says how each area stands:

- found;
- considered and left open;
- considered and found not to apply;
- not looked at.

This is said aloud, and nothing is recorded. How an area is found
depends on the situation: a question, a research step or a source.

### Found together or handed over

How an artefact is composed is the principal's choice, artefact by
artefact. He finds it with Claude by elicitation. Or he hands it
over with a few sentences of what he wants, and Claude composes the
whole and returns it for his judgement.

Found together, where Claude is unsure it asks and fills no gap by
assumption.

Handed over, Claude works the definition alone. The Map says what
must be found. Claude finds it from what it was given, from research
and from the sources. It says what it assumed and what it chose,
each with what it was chosen against. This stands in a short list
with what it returns. It also stands in plain words in the artefact,
at the place each choice stands, until the principal has judged it.
Work handed over keeps the bounds the principal sets and comes back
as a proposal. Nothing is derived from it and nothing is done on it
before he has judged it.

Every definition is written so that it can be worked either way.
Authorship is the principal's either way.

## Why

The map stands before the template. A template can be filled and
still miss what the artefact is for. The map says what has to be
found; the template says only where it lands.

Every definition carries all seven blocks so that the shape can be
checked.

Authorship stays with the principal because the author is the one
who sends a thing into the world and answers for it. Claude is a
tool.

The choice between finding an artefact together and handing it over
is the principal's. His attention is the scarce thing, and whether a
matter deserves it is his to say, not the forge's.

Handed-over work names what Claude assumed and chose so that the
principal judges decisions and not prose.

Why a Map is a map of areas rather than a list of questions: the
reason is not recorded.

## A worked example

An invented artefact, a team retrospective, shows the shape. Its
definition might carry this Map:

- what the period set out to do;
- what happened against it;
- what the team wants to keep;
- what the team wants to change;
- who the result is for.

Neither the order of the list nor the headings of the retrospective
come from it. The conversation may start anywhere. At a moment the
definition names, Claude walks the Map and says:

- what the period set out to do: found;
- what happened against it: found;
- what the team wants to keep: considered and left open;
- what the team wants to change: not looked at;
- who the result is for: considered and found not to apply, because
  the retrospective stays within the team.

Nothing of this walk is written down. The principal now sees which
area is still untouched, and the talk can turn to it. Where the
findings land in the document is decided by the template.

## See also

- [The document chain](the-document-chain.md): how the definitions
  make the chain a star.
- [Add an artefact](../extend/add-an-artefact.md): writing a
  definition of one's own.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
