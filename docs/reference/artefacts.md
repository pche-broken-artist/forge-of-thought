---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 1abc4e5c97f112db
inputs:
  - .claude/skills/forge/states/brief.md
  - .claude/skills/forge/states/intent.md
  - .claude/skills/forge/states/assignment.md
  - .claude/skills/forge/states/brd.md
  - .claude/skills/forge/states/user-stories.md
  - .claude/skills/forge/states/solution-design.md
  - .claude/reference/id-prefixes.md
  - .claude/skills/forge/SKILL.md
---

# Artefacts

This page lists the artefacts of today's chain, one row per definition, with the file of each, its template, its inputs, the prefixes of its items and the command that works it. It is for the user, the extender and the evaluator who need to look up one artefact. An artefact is a versioned document of the chain, and a definition is the state file that says how it is found. The listing of the directory `.claude/skills/forge/states/` is the one list of the artefacts; why that is so is explained in [The document chain](../about/the-document-chain.md).

Every artefact is worked with `/forge <state>`, where `<state>` is the name in the first column. The principal is the one whose thinking is being forged.

| Artefact | File | Template | Prefixes of its items | Command |
|---|---|---|---|---|
| brief | `00-brief.md` or `00-brief-<name>.md` | `templates/brief.md` | none | `/forge brief` |
| intent | `10-intent.md` | `templates/intent.md` | POS, FCT, THR, REJ | `/forge intent` |
| assignment | `20-assignment.md` | `templates/assignment.md` | REQ, OOS, CON, ASM, DEL, TBC, SCR | `/forge assignment` |
| BRD | `30-brd.md` | `templates/brd.md` | BR, UC, DEP, NFR, OOS, ASM, TBC, SCR | `/forge brd` |
| user stories | `35-user-stories.md` | `templates/user-stories.md` | US, TBC | `/forge user-stories` |
| solution design | `40-solution-design.md` | `templates/solution-design.md` | SOL, TBC | `/forge solution-design` |

The prefixes are defined in [ID scheme](id-scheme.md). The terms of this page are in the [Glossary](glossary.md).

## brief

- Description: compose or finish a brief, the principal's idea put together, found with Claude or handed over, approved when done.
- File: `00-brief.md`, or `00-brief-<name>.md` for a later whole of thinking born during the project's life.
- Template: `templates/brief.md`, a YAML header and then free form. The brief is kept in whatever language it is written in, the one artefact that is not bound to the project's language.
- Inputs: the principal's thought, however it arrives. Around it, gathered during the elicitation, the research notes in `research/`, the sources in `sources/` and Claude's own proposals. The existing intent and the ledger are read only to know what already stands.
- Prefixes: none. A brief carries no IDs.
- Command: `/forge brief`.

## intent

- Description: iterate `10-intent.md`, the briefs chiselled into what the principal holds.
- File: `10-intent.md`, with its threads in `threads/`.
- Template: `templates/intent.md`.
- Inputs: the briefs the principal says to mine (`00-brief.md` and any `00-brief-<name>.md`, approved or not), `decisions.md` and the ledger. Sources are used only as the principal directs. The intent as it stands is read with the project's threads.
- Prefixes: POS (position), FCT (fact), THR (thread), REJ (rejected direction).
- Command: `/forge intent`.

## assignment

- Description: iterate `20-assignment.md`, the intent's in-scope substance carried to the recipients in a joint pass.
- File: `20-assignment.md`.
- Template: `templates/assignment.md`.
- Inputs: `10-intent.md`, `decisions.md` and the ledger. The intent is read with the project's threads.
- Prefixes: REQ (requirement), OOS (out of scope), CON (constraint), ASM (assumption), DEL (deliverable), TBC (open question), SCR (success criterion).
- Command: `/forge assignment`.

## BRD

- Description: iterate `30-brd.md`, the business requirements, that is the assignment or the intent broken into rules, behaviour and qualities that the stakeholders can review and the delivery can estimate. A source put in yields a draft BRD as a work product.
- File: `30-brd.md`.
- Template: `templates/brd.md`.
- Inputs: one parent, named by the principal when he asks for the BRD.
  - `20-assignment.md`, read with `10-intent.md` and `threads/`. The parent of an item is a REQ.
  - `10-intent.md` with `threads/`, where the project has no assignment. The parent of an item is a POS.
  - A file the principal puts in is a third way in, not a parent. Registered through `/ingest` and cited by path, it yields a draft BRD that is a work product in `work/`, never `30-brd.md`.
- Around the parent: `decisions.md`, the ledger, the DEL items of an assignment, the indexes of the project's resources and of every library it depends on, and sources and research as the principal directs.
- The roster of areas: the areas of the enterprise a BRD must consider, and which of them are mandatory, are a library document of the instance, cited by path. A project with no enterprise around it has no roster and says `Roster: none`. The group's standard, where the instance has one, is a library document likewise.
- Prefixes: BR, UC, DEP and NFR are the BRD's own. OOS, ASM, TBC and SCR are shared with other layers.
- Command: `/forge brd`.
- What the BRD holds and why: [The BRD](../about/the-brd.md).

## user stories

- Description: iterate `35-user-stories.md`, the requirements broken into stories of behaviour that the stakeholders approve as a whole, the delivery builds from and the testers test from.
- File: `35-user-stories.md`.
- Template: `templates/user-stories.md`.
- Inputs: one parent, named by the principal when he asks for the stories.
  - `30-brd.md`, read with the layers above it. A story cites the BR, NFR, UC or DEP it serves.
  - `10-intent.md` with `threads/`, for a small change on the principal's word, where the ask is precise and without further impact. A story cites the POS it serves.
  - A requirements document of someone else, put in through `/ingest` and cited by path, yields stories that are a work product in `work/`, never `35-user-stories.md`.
- Around the parent: `decisions.md`, the ledger, and the indexes of the project's resources, sources and research as the principal directs.
- Prefixes: US, the layer's own, and TBC for a story's questions.
- Command: `/forge user-stories`.
- What the stories hold and why: [The user stories](../about/the-user-stories.md).

## solution design

- Description: iterate `40-solution-design.md`, how the things wanted are realised, part by part, with the choices they rest on.
- File: `40-solution-design.md`.
- Template: `templates/solution-design.md`.
- Inputs: the lowest layer the project has above it (the intent alone, the assignment, the BRD or the user stories) and whatever stands above that, `decisions.md` and the ledger. The intent is read with the project's threads. Where the thing already exists, what realises it is read as it stands. Research and sources as the principal directs.
- Prefixes: SOL (part of the solution) and TBC.
- Command: `/forge solution-design`.

A layer a project does not have is not missing.

## See also

- [The document chain](../about/the-document-chain.md): why the listing of that directory is the one list.
- [The BRD](../about/the-brd.md): what the BRD holds and why.
- [The user stories](../about/the-user-stories.md): what the stories hold and why.
- [ID scheme](id-scheme.md): the table of prefixes, each with what it means and where its items live.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
