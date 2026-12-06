---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: a1b0c3efcda43b74
inputs:
  - .claude/skills/research/SKILL.md#Target
  - templates/research-plan.md
  - templates/research.md
  - templates/index.md
---

# Research note and bundle

This page lists the places, the front-matter and the sections of a
research note, of a research bundle and of its plan, exactly. It is for
the user who reads a research and for the extender who checks one. The
command that makes them is [Research a topic](../use/research-a-topic.md),
and the reasons for the shape are in
[How a research is made](../about/the-research.md). A term of the forge
is found in the [Glossary](glossary.md). In this page an engine is a
model runner that carries out a card (for example `claude` or
`antigravity`), and the principal is the person whose thinking is
forged.

## Where a research lands

| Case | Place |
|---|---|
| A research of several cards or engines | A bundle: the folder `research/YYYY-MM-DD-<topic>/` |
| The head of the bundle | `00-plan.md` in the folder |
| A note of the bundle | `<card>.<engine>.md`, one per card per engine |
| The bundle in the index | One entry in `research/00-INDEX.md` |
| A research of one card on one engine | A single note `research/YYYY-MM-DD-<topic>.md` in the note's shape |

Every file of a research is written in English. The bundle is immutable
from the filing of the synthesis. The plan is `draft` from its
confirmation and `immutable` from the filing of the synthesis. After
that nothing in the bundle changes.

## The plan: `00-plan.md`

### Front-matter

| Key | Holds |
|---|---|
| `date` | `YYYY-MM-DD` |
| `project` | The project's slug |
| `topic` | The topic in a few words |
| `status` | `draft` from the plan's confirmation, `immutable` from the synthesis's filing |
| `engines` | The engines the plan went to |
| `derived_from` | The principal's word and its date; the notes and sources the plan names; the second engine's review of the draft plan, kept under `tmp/research/<run>/plan-review/` |

### Sections, in order

The title is the topic. Then:

1. `Summary`: written at the synthesis and placed first. It holds what
   the research says, where the engines differ and what that means,
   what it suggests for the project and what was unexpected. It is
   empty until the synthesis. The index entry's "Answer in short" is
   drawn from it.
2. `Plan (confirmed YYYY-MM-DD)`: the plan as confirmed, word for word,
   with these subsections:
   - `Purpose`: what the research serves in the project, and what is
     already known (the notes in `research/` and the sources in
     `sources/` the plan builds on).
   - `Perspectives`: the standpoints from which the topic is treated,
     one line each, with the cards that serve it, or "no card" where
     a perspective is left empty on purpose.
   - `Assumptions`: what the plan takes for granted about where the
     answer lives, what would make it rethink, and the premortem
     (answered once by Claude and marked as its own).
   - `Left out`: the fields and questions considered and not pursued.
   - `Cards`: one `Card N` heading per card, with the fields below.
   - `Agents`: how many agents, the rule that fixed the count, the
     engines, and whether a second round is allowed and for what.
   - `The second engine's review of the draft`: what the second engine
     said the draft plan missed or assumed, and what of it the
     principal took into the plan.
3. `Deviations from the plan`: every difference between the plan as
   confirmed and the run as it went, with its reason. "None" is a
   legitimate entry.
4. `Synthesis (YYYY-MM-DD)`: made when every note has returned, with
   these subsections:
   - `Completeness, card by card`
   - `Answers side by side`
   - `Unexpected, gathered`
   - `Not found, gathered`
   - `Claude's view`: last and apart, marked as Claude's own.
5. `Notes`: the files of the bundle, one line each (`<card>.<engine>.md`),
   with the packet folder under `tmp/research/<run>/` it was made from.

### The fields of a card

Each card is headed `Card N: <the question in a few words>` and has
these fields in this order:

| Field | Holds |
|---|---|
| Question | What is asked, about what, in what context, against what alternative |
| Why it matters | The decision or artefact it serves, in one sentence |
| What would answer it | One kind of evidence, and the kind of source it lives in |
| Where to look | Source kinds, more than one route; the known items that must turn up |
| Disconfirming query | One search written to find the opposite of what is expected, and what is expected |
| Stop rule | Nothing new from a differently-worded query, and every perspective of the card has a primary source; the opening budget |

## The note: `<card>.<engine>.md`

One card, one engine, one note. A note is written in English, hard-wrapped
and immutable from its filing. A single research of one card on one engine
uses the same shape.

### Front-matter

| Key | Holds |
|---|---|
| `date` | `YYYY-MM-DD` |
| `project` | The project's slug |
| `topic` | The card's question in a few words |
| `status` | `immutable` |
| `engine` | The engine that made the note; the forge names engines, never models |
| `model` | As the engine's envelope reports it, or "engine default" |
| `usage` | The envelope's usage, compact; "-" for a session agent |
| `run` | `tmp/research/<run>/<card>`: the packet folder the note was made from |
| `derived_from` | The plan (`research/YYYY-MM-DD-<topic>/00-plan.md`, card N); the known notes the card named; the web sources |

### Sections, in order

The title is the card's question as a statement. Then:

| Section | Holds |
|---|---|
| In short | The answer to the card in a few sentences: what was found, how sure it is, what the disconfirming query did to it, and the one unexpected thing if there is one. Written last, placed first |
| Question | The card verbatim, then one paragraph on what the note must beat (the baseline) |
| Key findings | Numbered F1, F2 and so on. Each is a statement in bold, then its epistemic status in brackets, then the substance with sources cited inline as [n] |
| Unexpected | Leads, never conclusions, one paragraph each with its provenance [n]. "None" is a legitimate entry |
| Not found | What was looked for and not found, with where it was looked |
| Options | The distinct ways the project could act on the findings, each with its trade-offs. Left out when the card asked for a fact, not a choice |
| Relevance to this project | The recommendation, what it rests on and what it is chosen against; the agent's own inferences marked as its own. Ends with "Consult when:" |
| Sources | Numbered as cited |
| Opened and not used | One line per source opened and left out, with the reason |
| Search record | The queries run, in order; the pages opened; what the disconfirming query found; the reason the run ended |

The epistemic status of a finding is one of:

- consensus
- emerging
- contested
- single source
- vendor claim

Each status names the kind of evidence (for example controlled study,
audit, standard, vendor report, practitioner claim). A time-sensitive
figure carries the date of its youngest source.

Each entry of `Sources` gives:

- title, author or organisation, date and how it was dated (byline,
  structured data, archive snapshot or undated), and URL
- kind: primary, secondary or tertiary
- how read: in full, partially (with which part), summarised fetch, or
  not opened (with why)
- original or copy (and of what)

## The entry in the resource index

Each bundle or single note has one entry in `research/00-INDEX.md`,
headed by the file name in backticks (`YYYY-MM-DD-<topic>.md` for a
note). The entry has three fields:

| Field | Holds |
|---|---|
| Question | What the note set out to answer |
| Answer in short | Two or three lines of the conclusion |
| Consult when | The situations in which the note is worth opening |

The index front-matter has `project` (the slug) and `directory`
(`research` here).

## The working files of a run

The packets, envelopes and plan reviews of a run lie under
`tmp/research/<run>/`. They are no source of truth. The `run` key of a
note and the `Notes` section of a plan point into this folder.

## See also

- [Research a topic](../use/research-a-topic.md): the command that makes them.
- [How a research is made](../about/the-research.md): why a plan comes first and what the sections are for.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
