---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: c45822031a58fb3b
inputs:
  - .claude/skills/forge/states/brief.md
  - templates/brief.md
  - projects/forge/10-intent.md#POS.0110
  - projects/forge/10-intent.md#POS.0920
  - projects/forge/10-intent.md#REJ.0040
  - projects/forge/10-intent.md#REJ.0180
  - projects/forge/10-intent.md#REJ.0220
  - CLAUDE.md#Prime directives
---

# The brief

A brief is the principal's own text of one whole of thinking: what he
wants and why, in any form he likes. The principal is the person whose
thinking is being forged, and the final authority on what the
documents say. This page explains what a brief holds, who writes it,
how it relates to the intent, and why it is deliberately rough. It is
for anyone using the forge and for anyone weighing how the forge
treats the start of an idea.

## What it is

A brief is the first artefact of a chain. It puts an idea together:
what the principal wants, why he wants it, and what he chose to take
from the research, sources and ideas gathered around it.

A brief holds thoughts to be processed, not decisions. Nothing in it
is yet a position. Its thoughts may be changed, reworked or dropped
when the brief is mined, that is, when its content is worked into the
intent. Only the [intent](the-intent.md) turns them into positions.

A brief is not the record of everything explored around the idea.
The exploration is wide: research, sources, the principal's ideas and
Claude's. What goes into the brief and what stays out is the
principal's decision, made on what was found. What stays out lives in
`research/` where it is a research finding, in `sources/` where it is
a source, and otherwise nowhere.

## Who writes and reads it

The brief belongs to the principal. What is in it he approved,
whoever first said it. Claude helps compose it: it inspires, verifies
what can be verified, proposes research, and writes down what the
conversation arrived at on the principal's word to write. Claude does
not decide what goes in. It does not chisel the brief into an intent
either.

A brief can arrive in three ways, and all three are equally
legitimate:

- finished outside: it is stored as it came;
- begun outside: it is finished with Claude in the forge;
- born in the forge: it is composed with Claude from the first word.

The forge does not distinguish between them. How to compose one is
described in [Write a brief](../use/write-a-brief.md).

The intent reads the brief when it is mined. The ledger (the table of
the state of every document of a project, built from the documents
when it is read) shows one row per brief in its Briefs table.

## Made from

A brief is made from the principal's thought, however it arrives.
Around it, during the composing, research notes, registered sources
and Claude's own proposals are gathered. The existing intent and the
ledger are read only to know what already stands, never to shape the
text.

## What it holds

A brief file has a fixed header and a free body. The header, from
`templates/brief.md`, carries these fields:

- `project`: the slug of the project;
- `title`: a working title;
- `author`: the principal;
- `version`: the version number, `0.1` for a new brief;
- `status`: `draft`, then `approved`.

Below the header the text is free-form. It may use any headings,
tables or lists the principal finds useful. It has no required
content, no IDs and none of the conventions of the chain.

Its usual shape is light:

- the topics of the whole, each with a few sentences of what the
  principal wants of it;
- the research that verifies or limits each topic, cited beside it;
- what is still open.

Nothing in a brief marks who wrote which part. Two marks may stand,
because they carry something other than authorship:

- `(source: <path>)`: where the identity of a source supports, limits
  or contradicts the thought. At mining it becomes a fact with
  provenance. What merely inspired the thought carries no mark and
  stays discoverable through the research note.
- `(remark: …)`: a short note where a reservation or an uncertainty
  must stay visible. It is named by what it is, not by who made it.

A suggestion or an alternative the principal did not take is gone,
unless he says it stays.

A brief is kept in whatever language it is written in. This is the
one exception among the artefacts to the rule that the artefacts of
the chain are in the project's language. The reason for the exception
is not recorded. Which language each kind of document carries is
described in [Languages](languages.md).

## Complete when

A brief is complete when the principal says so and approves it.
Before the approval is offered, Claude walks the Map of the brief's
definition once. The walk asks whether each area of the exploration
was consciously considered:

- the thought: what the principal wants, why, and what prompted it;
- the boundaries: what he does not want, and what is out of scope;
- the world around it: what already exists that does the same or the
  opposite;
- the material: the sources and research the thought rests on;
- what is still open.

An area may leave nothing in the brief. The walk asks and does not
mend.

A brief is versioned like every artefact. It is a draft until the
principal approves it as `1.0`. After that it is changed as any
artefact is. It is never locked and never immutable. What it said at
any version stands in its history companion (the append-only file
beside it that records every change) and in git.

## How it is found

The founding brief of a project is `00-brief.md`. A project may have
more than one brief. Every later whole of thinking that would
otherwise land in the intent as a batch of unproven positions is born
as `00-brief-<name>.md`, under the same header, states and rules.

A brief is mined into the single intent when the principal says so,
approved or not. A position mined from it cites the brief as its
provenance. The version it was mined at is held in the record of the
mining, which stands in the intent's history. The shape of such a
record is described in
[History companion](../reference/history-companion.md).

The ledger shows how far each brief is mined, read from that record.
How much is mined is a judgement recorded in the record of the mining
and in the provenance of the positions. It is never a metric.

A whole that dies on the way leaves the brief as it stands. The intent
then carries one rejected item with the reason, so the trace survives
either way.

## Why

- **No required structure.** A required structure would force
  premature tidiness. None is forbidden either. For the same reason a
  templated brief with fixed chapters (goal, high-level idea and so
  on) was rejected.
- **Rough on purpose.** The chiselling is the intent's work. A brief
  is where thoughts are thrown in before they are sifted, and not all
  of them survive. A brief polished until the intent has nothing left
  to do has gone too far.
- **Not the record of the exploration.** The brief holds the
  principal's choice. What he does not take needs no second home: a
  research finding has `research/`, a source has `sources/`, and what
  merely fell by in the conversation is gone with it.
- **No marks of authorship.** What is in a brief the principal
  approved, whoever first said it. A mark that names a model would
  also read differently on every model the forge runs on. A remark is
  named by what it is so that it reads the same whatever model the
  forge runs on.
- **More than one brief.** A big new whole needs a place where the
  thought can be tempered before it enters the intent, much like a git
  branch. A later brief gives it that place without a new kind of
  document.
- **One language exception.** The reason a brief stays in the language
  it is written in is not recorded.

## A worked example

A small brief for a placeholder project, header and five lines of
body:

```markdown
---
project: <slug>
title: Shorter onboarding
author: <principal>
version: 0.1
status: draft
---

New colleagues need three weeks before they are productive; I want one.
Why: the long ramp-up delays every team that hires.
Not wanted: a new tool; the existing wiki stays.
(source: sources/onboarding-survey.md) most time goes to finding who owns what.
Open: whether mentoring counts as onboarding. (remark: not yet verified)
```

It states what is wanted, why, and what is not wanted. It cites one
source where the source limits the thought, and leaves one question
open. Everything in it is still to be sifted in the intent.

## See also

- [Write a brief](../use/write-a-brief.md): composing one.
- [The intent](the-intent.md): where the brief is mined.
- [Languages](languages.md): which language each kind of document
  carries, the brief the one exception.
- [History companion](../reference/history-companion.md): the shape of
  the mining record.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
