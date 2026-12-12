---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 2a668643cb0e12aa
inputs:
  - .claude/skills/forge/states/intent.md
  - templates/intent.md
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.0230
  - projects/forge/10-intent.md#POS.1390
  - projects/forge/10-intent.md#REJ.0010
---

# The intent

The intent is the document of a project that says what the principal
holds now: what is wanted, why, what is the case and what was
dropped. The principal is the person whose thinking is being forged.
This page explains what the intent holds, why it is rewritten every
round instead of growing as a log, and why it never says how a thing
is built. It is written for anyone who works with the intent and for
anyone weighing how the forge keeps its thinking.

## What it is

The intent is the file `10-intent.md` of a project. It is the working
document: the consolidated current state of what the principal
holds. It is not a log that only grows. It is rewritten for coherence
every round, and what changed is recorded in its history companion
(the file beside it that keeps the record of every change, described
in [Versioning and history](versioning-and-history.md)).

A chain of documents starts at a brief and its trunk is the intent.
The intent chisels the briefs into what the principal holds: from the
briefs, the sources and the conversation it keeps only what matters,
coherent and said once.

## Who writes and reads it

Claude and the principal write it together. Claude composes the
wording; the principal decides the substance. Its header names its
audience as the principal and Claude only: it is a working document,
not one handed to recipients.

It is read whenever someone returns to the project, and it is the
input of every layer that is derived below it.

## Made from

- the briefs the principal says to mine, approved or not;
- the project's decisions file;
- the ledger (the state of the project, built from its documents by a
  script and never written by hand);
- sources, only as the principal directs;
- the conversation with the principal.

The intent as it stands is always read together with the project's
threads.

## What it holds

The template gives the intent these parts:

- **Essence:** a few sentences of what the principal wants and why,
  as of today.
- **Positions** (prefix POS): what the principal currently holds or
  wants.
- **Facts** (prefix FCT): what is the case, on the principal's word or
  on a source cited to its file.
- **Rejected directions** (prefix REJ): what was considered and
  dropped, and why.
- **Candidate structure for the layer below:** an optional place for
  what the next layer will need (the recipients, the objective, the
  success criteria) as soon as the principal sees it.

Every item carries an ID from birth, and the history records it by
that ID.

A position says what the principal holds and why it holds. It takes
as many words as it needs to be understood without loss of meaning.
It names what it comes from, a brief or a source. It carries one
date: the day it took its present shape.

What does not belong in a position is the way to it. That way covers:

- why it was changed;
- what was said on the way;
- trials, measurements and counts;
- findings settled;
- what others do;
- which research turned it.

All of that goes into the history, in the same step that writes the
position. A number stays in a position only where it is the rule or a
threshold, never as a measurement. Text leaves a position only into
the history, word for word.

Where the principal sees a horizon, ideas are placed on it: a proof of
concept, the first version, a later one, or good but far away. What
was deferred is not dropped.

### What is being worked: the threads

What is still undecided lives in threads. Each is a file of its own
beside the intent, and they are read with it. The intent says what
holds, and the threads say what is being worked; what a thread is
and why it is a file of its own is described in [Threads](threads.md).

### What it does not hold: the solution

An intent says what the principal wants and why, and it does not
solve. How the things wanted are realised belongs to the solution
design, described in [The solution design](the-solution-design.md).

The test of a sentence is one question: would it still hold if the
thing were realised in a wholly different way? If it would, it is
intent. If not, it is solution.

- A principle the principal sets for the solution is intent. The
  mechanism that honours it is solution.
- What the principal wants a user to be able to do, and what must be
  true when it is done, is intent. How it is done, what it is built
  of, its steps and their order, is solution.
- The division is by kind of content, never by who said it. An idea
  of the principal's about how to build something is solution too.

An item says what is to be achieved and why. What realises it is
named in the solution design where the project has one. Where the
project has none, the item names what realises it.

### A worked example

A generic position, in the shape the template gives, with its reason
and its provenance:

```
- **POS.0010** Every request a team receives is answered within one
  working day, at least with an acknowledgement. Reason: a request
  left unanswered is asked again through other channels, and the
  team loses more time than the answer would have cost. From the
  brief.
```

It says what is wanted and why. It would still hold whether the
answer came from a person on duty, an automatic reply or a shared
queue: that choice belongs to the solution. The discussions that led
to "one working day" rather than another figure stay out of it: they
are in its history, under its ID. The one day stays because it is the
threshold, not a measurement.

## Complete when

The intent is complete for now when no thread blocks the next layer.
It is never finished. Before a lower layer is derived, the whole is
passed through a final reality check with the principal. Many
projects end at the intent.

## How it is found

The intent is found in conversation, by elicitation: Claude draws out
by questions what the principal has not yet put into words, as
[Elicitation](elicitation.md) describes. Claude mines the briefs with
the principal one brief at a time. It probes contradictions, gaps and
unstated assumptions. It challenges an idea on two questions kept
apart: whether it is good, and whether it is feasible.

A round runs one theme at a time and ends with one write, on the
principal's word. On that write, settled threads move into positions
or rejected directions, the version is raised and the changes are
recorded. How to run a round is the subject of
[Forge the intent](../use/forge-the-intent.md).

## Why

The intent exists because the context of a conversation dies, and
anything of value must live in a file. It is the document to read
when returning to a project after weeks, instead of digging through
old conversations.

It is one consolidated document because an append-only log of
questions and answers was tried and rejected. That log left the
current state scattered across brief, log and assignment, with no
single place answering "what do I want now".

The way to a position is written into the history in the same step
as the position, because then the whole context is at hand. Why the
way is kept out of the position itself is not recorded beyond that
split.

Facts have a prefix of their own. Without it, a fact would pass for a
position.

The intent does not solve because an intent that carries the solution
cannot be read as what is wanted. Nobody could then be asked for a
proposal of the whole solution over it.

## See also

- [Forge the intent](../use/forge-the-intent.md): iterating it.
- [Threads](threads.md): what a thread is, what it holds and why
  threads are files of their own.
- [Elicitation](elicitation.md): how the intent is found.
- [Versioning and history](versioning-and-history.md): the history
  companion a position's past lives in.
- [The solution design](the-solution-design.md): where the solution
  goes instead.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
