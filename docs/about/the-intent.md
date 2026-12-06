---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 08dd17c399ca668d
inputs:
  - .claude/skills/forge/states/intent.md
  - templates/intent.md
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.0230
  - projects/forge/10-intent.md#POS.1390
  - projects/forge/10-intent.md#REJ.0010
---

# The intent

The intent is the document that holds what the principal (the person
whose thinking is being forged) wants and why, as it stands today.
This page explains what the intent holds, why it is rewritten every
round instead of growing as a log, and why it does not say how
anything is realised. It is written for the user who works an intent
with Claude and for the evaluator who wants to judge the idea behind
it.

## What it is

The intent is an artefact of the chain, the file `10-intent.md` of a
project. It is the trunk of the chain: a chain starts at a brief, and
below the intent a project takes only the layers it needs. Many
projects end at the intent.

The intent is the consolidated current state of what the principal
holds. It is not an append-only log. Each round of work rewrites it
so that it reads as one coherent whole, with nothing said twice. What
changed, and why, is recorded in its history companion
(`10-intent.history.md`), never in the body. How that companion works
is explained in
[Versioning and history](versioning-and-history.md).

An intent says what is wanted and why, and it does not solve. What
the principal wants, what he does not want, what is the case, what is
open and what he dropped belong to it. How the things he wants are
realised belongs to [the solution design](the-solution-design.md).

The test of a sentence is one question: would it still hold if the
thing were realised in a wholly different way? If it would, it is
intent. If not, it is solution. A few cases follow from the test:

- A principle the principal sets for the solution, which the
  realisation must respect whatever its shape: intent.
- The mechanism that honours that principle: solution.
- What the principal wants the user to be able to do, and what must
  be true when it is done, a command he asks for by name among it:
  intent.
- How that command does it, what it is built of, its steps, their
  order and the checks it runs: solution.

The division is by kind of content, never by who said it. An idea of
the principal's about how to build something is solution too.

## Who writes and reads it

The principal writes the intent with Claude. The principal composes
the substance and has the final word on it. Claude composes the
wording, keeps the structure, and proposes without deciding.

The template marks its audience as the principal and Claude only.
The intent is the working document: the one to read when returning
to a project after weeks, instead of digging through old
conversations. It is read together with the project's threads.

## Made from

The intent is made from the briefs the principal says to mine (the
main brief and any further named brief, approved or not), from the
project's decisions and from the ledger (the single source of truth
for a project's state, built from the documents whenever it is
read). Sources enter only as the principal directs. The conversation
itself is the remaining input: what the principal says in a round of
work.

The intent "chisels" the briefs into what the principal holds. In
plain words: from the briefs, the sources and the conversation, it
keeps only what matters, sorted by what kind of statement it is.

## What it holds

The template gives the intent these sections:

- **Essence:** a few sentences on what the principal wants and why,
  as of today.
- **Positions** (prefix `POS`): what the principal currently holds
  or wants.
- **Facts** (prefix `FCT`): what is the case, stated by the
  principal on his word or by a source cited to its file.
  Verification is never demanded.
- **Rejected directions** (prefix `REJ`): what was considered and
  dropped, and why.
- **Candidate structure for the layer below:** an optional staging
  area for what the next layer will need, such as the recipients,
  the objective and the success criteria, as positions with IDs.

Every item carries a stable ID from birth. A fact has a prefix of its
own because without it a fact would pass for a position. Making a
source's fact the principal's own stance is a new position.

Rejected directions stay in the intent. They prevent old ground from
being argued again and keep the reasoning for a later return to the
project.

Where the principal sees a horizon, ideas are placed on it: a proof
of concept, the first version, a later one, or good but far away.

### What a position carries

A position says what the principal holds and why he holds it. It
takes as many words as it needs to be understood without loss of
meaning. It names what it comes from (a brief or a source). It
carries one date: the day the position took its present shape.

A position says what is to be achieved and why. Where the project has
a solution design, what realises the position is named there. Where it
has none, the position names the file that realises it.

What does not belong in a position is the way to it:

- why it was changed;
- what was said on the way;
- trials, measurements and counts;
- findings that were settled;
- what others do;
- which research turned it.

All of that goes into the history, in the same step that writes the
position, while the whole context is at hand. Earlier shapes of a
position are found by searching the history for its ID. A number
stays in a position only where it is the rule or a threshold, never
as a measurement.

### What is being worked: the threads

Threads (prefix `THR`) are files of their own beside the intent, one
thread per file, and they are read with it: the intent says what
holds, the threads say what is being worked. What a thread is and
why it lives in its own file is explained in [Threads](threads.md).
When a thread is settled, its outcome moves into the intent as a
position or a rejected direction.

## Complete when

The intent is complete for now when no thread blocks the next layer.
It is never finished: the next round may change it substantially.

Before a lower layer is derived, the whole intent passes through a
final reality check: what of it is feasible, and where the wheel
already exists. When completion is reached, Claude names the layers
that can follow, or offers the approval where the principal takes
none. This is a recommendation, never a gate.

## How it is found

The intent is found by elicitation: Claude draws out by questions
what the principal holds, including what he has not yet put into
words. How that works is explained in
[Elicitation](elicitation.md). How to run a round of it is the job
[Forge the intent](../use/forge-the-intent.md).

In a round, Claude mines the briefs with the principal one whole at a
time. It probes contradictions, gaps and unstated assumptions. It
challenges an idea on two questions kept apart: whether it is good,
and whether it is feasible. It reflects a brain-dump back as
structure before anything is written, and offers options with their
trade-offs. Where an open matter needs outside grounding, it proposes
research. An independent reality check by a challenger can be offered
once the joint check is done.

The rewriting happens once per round, on the principal's word. One
version bump covers the whole round, and its changes go into the
history.

## Why

The intent exists because the context of a conversation dies, and
anything of value must live in a file. The intent is that file.

It is the current state, not a log, because a log scatters the answer.
An earlier design kept an append-only log of questions and answers.
It was rejected because it left the current state spread across the
brief, the log and the assignment, with no single place answering
"what do I want now". The intent replaced it. Rewriting the intent
for coherence every round keeps that single place true.

The way to a position goes into the history so that the position
stays readable as what holds, while nothing of the path is lost. The
history is written in the same step because the whole context is at
hand then.

The intent does not solve because an intent that carries the solution
cannot be read as what is wanted. Nobody could then be asked for a
proposal of the whole solution over it.

## A worked example

A generic position in the shape the template gives, taken from no
project:

```
- **POS.NNNN** Every team sees the same figures for the same week,
  whoever prepared them. Reason: two versions of one number cost a
  meeting each time they meet. From: the main brief.
```

The sentence passes the test: it would still hold whether the figures
came from a shared spreadsheet, a database or a report sent by mail.
"The figures are kept in one shared spreadsheet" would fail the test.
It is solution, and it belongs in the solution design. That the first
draft of this position said "every department" and the principal
narrowed it after a meeting is not in the position. It goes into the
history.

## See also

- [Forge the intent](../use/forge-the-intent.md): iterating it.
- [Threads](threads.md): what a thread is, what it holds and why
  threads are files of their own.
- [Elicitation](elicitation.md): how the intent is found.
- [Versioning and history](versioning-and-history.md): the history
  companion a position's past lives in.
- [The solution design](the-solution-design.md): where the solution
  goes instead.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
