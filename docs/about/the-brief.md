---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 7b507951c142a7cf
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

A brief is the principal's own text of one whole of thinking: what
he wants and why, put together in whatever form serves the thought.
The principal is the person whose thinking is forged. This page is
for anyone who uses the forge or weighs it: it says what a brief is,
who writes it, what it holds, and why it is rough on purpose.

## What it is

A brief is an [artefact](../reference/glossary.md) (a document of
the chain the forge carries an idea along). It is where a chain
starts. It holds the idea put together: what the principal wants,
why, and what he chose to take from the research, sources and ideas
gathered around it.

A brief is free form. Only a minimal header is fixed. Below it the
principal may use any headings, tables, lists or prose he finds
useful. It carries no IDs and none of the conventions of the chain.

Nothing in a brief is yet a position (a stated and recorded item of
the intent). Its thoughts are to be processed, not decisions. They
may be changed, reworked or dropped when the brief is mined, that
is, when its thoughts are worked into
[the intent](the-intent.md). Only the intent turns them into
positions.

A brief is rough on purpose, neither perfect nor detailed. The
chiselling is the intent's work. A brief polished until the intent
has nothing left to do has gone too far.

A brief is not the record of the search around it. That search is
wide: research, sources, the principal's ideas and Claude's. What
goes into the brief and what stays out is the principal's decision,
made on what was found. What stays out lives in `research/` or
`sources/` where it is a research note or a source, and otherwise
nowhere.

## Who writes and reads it

The brief is the principal's. What is in it he approved, whoever
first said it. Claude (the AI the forge runs on) helps him find and
word it: it inspires, verifies, proposes research and writes down
what the two of them arrived at, on his word. Claude does not decide
what goes in, and it does not chisel the brief into an intent. How
you compose one is on [Write a brief](../use/write-a-brief.md).

A brief may arrive in three ways, and all three are equally
legitimate:

- finished outside the forge, and stored as it came;
- begun outside, and finished with Claude in the forge;
- born in the forge from the first word.

The forge does not distinguish them.

The brief is read when it is mined into the intent. Positions mined
from it cite it with its version. It is the provenance of its whole.

## Made from

The principal's thought, however it arrives. Around it stand
research notes in `research/`, sources in `sources/` and Claude's
proposals. The existing intent and the
[ledger](../reference/glossary.md) (the project's state, built from
its documents by a script) are read only to know what already
stands, never to shape the text.

## What it holds

The header of `templates/brief.md`, and nothing else is fixed:

```
---
project: <slug>
title: <working title>
author: <principal>
version: 0.1
status: draft
---
```

Its usual shape is light:

- the topics of the whole, each with a few sentences of what the
  principal wants of it;
- the research that verifies or limits a topic, cited beside it;
- what is still open.

Nothing in a brief marks who wrote what. Two marks may stand,
because they carry something other than authorship:

- `(source: <path>)`: stands where the identity of a source
  supports, limits or contradicts the thought. At mining it becomes
  a fact with provenance.
- `(remark: …)`: a short note where a reservation or an uncertainty
  must stay visible. It is named by what it is, not by who made it.

What merely inspired a thought carries no mark. It stays
discoverable through the research note. A suggestion or an
alternative the principal did not take is gone, unless he says it
stays.

A brief is kept in whatever language it is written in. It is the
one exception among the artefacts to the project's language, as
[Languages](languages.md) says. The reason is not recorded.

## Complete when

The brief is complete when the principal says so and approves it.
Approval happens only on his explicit word. A brief is versioned
like every artefact: a draft (0.1, 0.2, ...) until he approves it as
1.0, and changed after that as any artefact is. It is not locked and
not immutable. What it said at any version stands in its history and
in git.

A brief may be mined when the principal says so, approved or not.

## How it is found

The founding brief of a project is `00-brief.md`. A project may have
more than one brief. Every later whole of thinking that would
otherwise land in the intent as a batch of unproven positions is
born as `00-brief-<name>.md`. It has the same header, the same
states and the same rules.

Each brief is mined into the one intent of the project. How far each
is mined is written in the record of the mining in the intent's
history; the shape of that record is on
[History companion](../reference/history-companion.md). The ledger
shows one row per brief in its Briefs table, read from that record.
How much is mined is a judgement, never a metric. Why the record
stands in the intent's history rather than elsewhere is not
recorded.

A whole that dies on the way leaves the brief as it stands, and one
rejected direction in the intent gives the reason. The trace
survives either way.

## Why

- **Free form.** No structure is required, because a required one
  would force premature tidiness. None is forbidden. A templated
  brief with chapters (goal, high-level idea and so on) was
  rejected for this reason.
- **Rough on purpose.** The sifting and the chiselling belong to the
  intent. A brief is where thoughts are thrown in before they are
  sifted, and not all of them survive.
- **No second home for what is left out.** A draft intent beside a
  draft brief, a notes record or a new artefact before the brief
  were rejected. The brief holds the principal's choice, and what he
  does not take needs no home: a research finding or a source has
  `research/` and `sources/`, and what merely fell by in the
  conversation is gone with it.
- **No marks of authorship.** Whatever is in the brief the principal
  approved, whoever first said it. A mark naming a model would read
  differently on every model the forge runs on. A remark is named by
  what it is so that it reads the same whatever model the forge runs
  on.
- **More than one brief.** A big new whole needs a place where the
  thought can be tempered before it enters the intent, as a git
  branch does for code, without a new kind of document. A thread
  (one matter set aside for later) was wrong for it, because a
  thread is a question, not a body of work. A working space holding
  positions before they join the intent was judged heavy for now.

## A worked example

A generic brief, five lines below its header:

```
---
project: <slug>
title: Shorter onboarding
author: <principal>
version: 0.1
status: draft
---

Onboarding takes too long; I want a new colleague productive in a week.
Why: the first month is spent finding where things are, not working.
Keep the mentor; drop the slide deck nobody reads.
Peers cut it with a starter task (source: sources/<slug>.md).
Open: who owns the starter tasks (remark: not yet verified anyone can).
```

It is rough: one thought per line, a source cited where it limits
the thought, one remark left visible, and an open question kept for
the intent to settle.

## See also

- [Write a brief](../use/write-a-brief.md): composing one.
- [The intent](the-intent.md): where the brief is mined.
- [Languages](languages.md): which language each kind of document
  carries, the brief the one exception.
- [History companion](../reference/history-companion.md): the shape
  of the mining record.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
