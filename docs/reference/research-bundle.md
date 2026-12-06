---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: eb0c45418f1267dd
inputs:
  - .claude/skills/research/SKILL.md#Target
  - templates/research-plan.md
  - templates/research.md
  - templates/index.md
---

# Research note and bundle

This page lists exactly where a research lands, and the front-matter
and sections of its files: the research note, the research bundle with
its plan, and the research entry of the resource index. It is for
anyone who reads a research file or who extends the forge and has to
know its shape. The principal is the person whose thinking is being
forged.

## Where a research lands

| Research | Lands as |
|----------|----------|
| Several cards or several engines | A bundle `research/YYYY-MM-DD-<topic>/` |
| One card on one engine | A single note `research/YYYY-MM-DD-<topic>.md` |

- A bundle holds `00-plan.md` at its head and one note per card per
  engine, named `<card>.<engine>.md`.
- Each bundle has one entry in `research/00-INDEX.md`.
- A note and a bundle are immutable from the filing, and written in
  English.
- A plan is `draft` from its confirmation and `immutable` from the
  filing of its synthesis. After that nothing in the bundle changes.
- The working files of a run live under `tmp/research/<run>/`, one
  packet folder per card. They are no source of truth.

## The plan: `00-plan.md`

### Front-matter

| Key | Holds |
|-----|-------|
| `date` | Date of the plan, `YYYY-MM-DD` |
| `project` | The project's slug |
| `topic` | The topic in a few words |
| `status` | `draft`, then `immutable` |
| `engines` | The engines the plan went to |
| `derived_from` | The principal's word, the notes and sources the plan names, the second engine's review of the draft plan |

The title is the topic.

### Sections, in order

| Section | Holds |
|---------|-------|
| Summary | Written at the synthesis and placed first: what the research says, where the engines differ, what it suggests for the project, what was unexpected. Empty until the synthesis. |
| Plan (confirmed YYYY-MM-DD) | The plan word for word, in the subsections below |
| Deviations from the plan | Every difference between the plan and the run, with its reason; "None" is a legitimate entry |
| Synthesis (YYYY-MM-DD) | Made when every note has returned, in the subsections below |
| Notes | One line per file of the bundle, `<card>.<engine>.md`, with the packet folder under `tmp/research/<run>/` it was made from |

### Subsections of the plan

| Subsection | Holds |
|------------|-------|
| Purpose | What the research serves, and the notes and sources already known that it builds on |
| Perspectives | The standpoints, one line each, with the cards that serve them, or "no card" |
| Assumptions | What the plan takes for granted, what would make it rethink, and the premortem answered once by Claude |
| Left out | Fields and questions considered and not pursued |
| Cards | The cards, as the fields below give |
| Agents | How many agents, the rule that fixed the count, the engines, whether a second round is allowed and for what |
| The second engine's review of the draft | What the second engine said the draft missed, and what of it the principal took in |

### Fields of a card

A card is a subsection `Card N: <the question in a few words>` with
these fields:

| Field | Holds |
|-------|-------|
| Question | What is asked, about what, in what context, against what alternative |
| Why it matters | The decision or artefact it serves, in one sentence |
| What would answer it | One kind of evidence, and the kind of source it lives in |
| Where to look | Source kinds, more than one route, and the known items that must turn up |
| Disconfirming query | One search written to find the opposite of what is expected, and what is expected |
| Stop rule | Nothing new from a differently-worded query, every perspective of the card has a primary source, and the opening budget |

### Subsections of the synthesis

| Subsection | Holds |
|------------|-------|
| Completeness, card by card | Per card: answered or not found; the stop rule met or why searching ended; what the disconfirming query found |
| Answers side by side | Per card, the engines' answers beside each other; differences spelled out; two engines citing the same copy count as one source |
| Unexpected, gathered | The Unexpected sections of every note, sorted into finds that reconfigured a question and finds that add a source to a point already made |
| Not found, gathered | What every note reported not finding |
| Claude's view | Last and apart: what Claude makes of it, marked as its own, and what it proposes to change in the chain |

## The note: `<card>.<engine>.md`

### Front-matter

| Key | Holds |
|-----|-------|
| `date` | Date of the note, `YYYY-MM-DD` |
| `project` | The project's slug |
| `topic` | The card's question in a few words |
| `status` | `immutable` |
| `engine` | The engine that made the note: the forge names engines, never models |
| `model` | As the engine's envelope reports it, or "engine default" |
| `usage` | The envelope's usage, compact; "-" for a session agent |
| `run` | The packet folder under `tmp/research/<run>/<card>` the note was made from |
| `derived_from` | The plan, `research/YYYY-MM-DD-<topic>/00-plan.md`, card N; the known notes the card named; the web sources |

The title is the card's question as a statement. A single research of
one card on one engine uses the same shape, with `run` and `engine`
as they are.

### Sections, in order

| Section | Holds |
|---------|-------|
| In short | The answer in a few sentences: what was found, how sure, what the disconfirming query did to it, the one unexpected thing if any. Written last, placed first. |
| Question | The card verbatim, then one paragraph on what the note must beat (the baseline) |
| Key findings | Numbered F1, F2, and so on: a statement in bold, its epistemic status in brackets, the kind of evidence, then the substance with sources cited inline as [n] |
| Unexpected | Leads, never conclusions, one paragraph each with its provenance; "None" is a legitimate entry |
| Not found | What was looked for and not found, and where |
| Options | The distinct ways the project could act, each with its trade-offs; left out when the card asked for a fact |
| Relevance to this project | The recommendation, what it rests on and what it is chosen against; ends with "Consult when:" |
| Sources | Numbered as cited, with the fields below |
| Opened and not used | One line per source opened and left out, with the reason |
| Search record | The queries in order, the pages opened, what the disconfirming query found, and the reason the run ended |

### Epistemic status of a finding

One of: consensus, emerging, contested, single source, vendor claim.

### Fields of a source

| Field | Holds |
|-------|-------|
| Title, author or organisation | As the source gives them |
| Date | With how it was dated: byline, structured data, archive snapshot, undated |
| URL | The address |
| Kind | primary, secondary or tertiary |
| How read | in full, partially (with which part), summarised fetch, or not opened (with why) |
| Original or copy | And of what, for a copy |

A source that could not be opened is listed as not opened and is
never cited for content.

## The research entry of the resource index

One entry per bundle or per single note in `research/00-INDEX.md`. The
heading is the file name `YYYY-MM-DD-<topic>.md`, and the fields are:

| Field | Holds |
|-------|-------|
| Question | What the note set out to answer |
| Answer in short | Two or three lines of the conclusion, drawn from the Summary of the plan |
| Consult when | The situations in which the note is worth opening |

The index file carries `project` and `directory: research` in its
front-matter.

## See also

- [Research a topic](../use/research-a-topic.md): the command that makes them.
- [How a research is made](../about/the-research.md): why a plan comes first and what the sections are for.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
