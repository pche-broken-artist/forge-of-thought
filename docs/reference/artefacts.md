---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: a07715e49f5e24ef
inputs:
  - .claude/skills/forge/states/brief.md
  - .claude/skills/forge/states/intent.md
  - .claude/skills/forge/states/assignment.md
  - .claude/skills/forge/states/brd.md
  - .claude/skills/forge/states/user-stories.md
  - .claude/skills/forge/states/solution-design.md
  - .claude/skills/forge/states/sad.md
  - .claude/reference/id-prefixes.md
  - .claude/skills/forge/SKILL.md
---

# Artefacts

This page lists the artefacts of today's chain, one row per definition, with the file each is kept in, its template, its inputs, the prefixes of its items and the command that works it. It is for anyone who needs to know which artefacts the forge has and what each one is made from. A definition is the state file that says what an artefact is and how it is found. The principal is the person whose thinking is forged.

The artefacts are the files in `.claude/skills/forge/states/`, one definition each, listed here in the order of their file numbers. Why that directory is the one list is explained in [The document chain](../about/the-document-chain.md).

## Overview

| Artefact | File | Template | Prefixes of its items | Command |
|---|---|---|---|---|
| Brief | `00-brief.md` or `00-brief-<name>.md` | `templates/brief.md` | none | `/forge brief` |
| Intent | `10-intent.md` | `templates/intent.md` | POS, FCT, THR, REJ | `/forge intent` |
| Assignment | `20-assignment.md` | `templates/assignment.md` | REQ, OOS, CON, ASM, DEL, TBC, SCR | `/forge assignment` |
| BRD | `30-brd.md` | `templates/brd.md` | BR, UC, DEP, NFR, OOS, ASM, TBC, SCR | `/forge brd` |
| User stories | `35-user-stories.md` | `templates/user-stories.md` | US, TBC | `/forge user-stories` |
| Solution design | `40-solution-design.md` | `templates/solution-design.md` | SOL, TBC | `/forge solution-design` |
| SAD | `50-sad.md` | `templates/sad.md` | BB, INT, TBC | `/forge sad` |

A layer a project does not have is not missing.

The meaning of each prefix and where its items live is in [ID scheme](id-scheme.md). The terms of the forge are in the [Glossary](glossary.md).

## Brief

- File: `00-brief.md` (bare) or `00-brief-<name>.md` (with a name: a later whole of thinking born during the project's life).
- Description: compose or finish a brief - the principal's idea put together, found with Claude or handed over, approved when done.
- Template: `templates/brief.md`, a YAML header and then free form, with no IDs.
- Inputs: the principal's thought, however it arrives; research notes (`research/`), sources (`sources/`) and Claude's own proposals gathered during the elicitation. The existing intent and the ledger (the file that holds the state of the documents, made by `python scripts/forge-ledger.py <slug>`) are read only to know what already stands.
- Prefixes: none.
- Command: `/forge brief`, with the name, then the slug, as its arguments.

## Intent

- File: `10-intent.md`.
- Description: iterate the intent - the briefs chiselled into what the principal holds.
- Template: `templates/intent.md`.
- Inputs: the briefs the principal says to mine (`00-brief.md` and any `00-brief-<name>.md`, approved or not), `decisions.md`, the ledger, and sources only as the principal directs. The intent as it stands is read with the project's threads (`threads/`, one file per open matter).
- Prefixes: POS, FCT, THR, REJ.
- Command: `/forge intent`.

## Assignment

- File: `20-assignment.md`.
- Description: iterate the assignment - the intent's in-scope substance carried to the recipients in a joint pass.
- Template: `templates/assignment.md`.
- Inputs: `10-intent.md`, `decisions.md`, the ledger. The intent is read with the project's threads.
- Prefixes: REQ, OOS, CON, ASM, DEL, TBC, SCR.
- Command: `/forge assignment`.

## BRD

What the BRD holds and why is explained in [The BRD](../about/the-brd.md).

- File: `30-brd.md`.
- Description: iterate the BRD - the business requirements: the assignment or the intent broken into rules, behaviour and qualities the stakeholders can review and the delivery can estimate; a source put in yields a draft BRD as a work product.
- Template: `templates/brd.md`.
- Inputs: one parent, named by the principal when he asks for the BRD.
  - `20-assignment.md`, read with `10-intent.md` and `threads/` for the reasons the assignment does not carry.
  - `10-intent.md` with `threads/`, where the project has no assignment.
  - Around the parent: `decisions.md`, the ledger, the DEL items of an assignment, the roster of the instance (the areas of the enterprise a BRD must consider and which of them are mandatory, a library document of the instance cited by path), the group's standard where the instance has one (a library document likewise), the indexes of the project's resources and of every library it depends on, and sources and research as the principal directs.
  - A project with no enterprise around it has no roster and says `Roster: none`.
  - A file the principal puts in (a transcript, an offer, a document of someone else) is not a parent. It is registered through `/ingest` and yields a draft BRD that is a work product in `work/`, never `30-brd.md`.
- Prefixes: BR, UC, DEP, NFR, OOS, ASM, TBC, SCR. Of these, BR, UC, DEP and NFR are the BRD's own.
- Command: `/forge brd`.

## User stories

What the stories hold and why is explained in [The user stories](../about/the-user-stories.md).

- File: `35-user-stories.md`.
- Description: iterate the user stories - the requirements broken into stories of behaviour that the stakeholders approve as a whole, the delivery builds from and the testers test from.
- Template: `templates/user-stories.md`.
- Inputs: one parent, named by the principal when he asks for the stories.
  - `30-brd.md`, read with the layers above it. A story cites the BR, NFR, UC or DEP it serves.
  - `10-intent.md` with `threads/`, where the change is small, the ask precise and without further impact, and the principal says so.
  - Around the parent: `decisions.md`, the ledger, and the indexes of the project's resources, sources and research as the principal directs.
  - A requirements document of someone else, put in through `/ingest`, yields stories that are a work product in `work/`, never `35-user-stories.md`.
- Prefixes: US, the layer's own, and TBC for a story's questions.
- Command: `/forge user-stories`.

## Solution design

- File: `40-solution-design.md`.
- Description: iterate the solution design: how the things wanted are realised, part by part, with the choices they rest on.
- Template: `templates/solution-design.md`.
- Inputs: the lowest layer the project has above it (the intent alone, the assignment, the BRD or the user stories, and whatever stands above that), `decisions.md`, the ledger and the project's threads. Where the thing already exists, what realises it is read as it stands. Research and sources as the principal directs.
- Prefixes: SOL, TBC.
- Command: `/forge solution-design`.

## SAD

What the SAD holds and why is explained in [The SAD](../about/the-sad.md).

- File: `50-sad.md`.
- Description: iterate the SAD - what one solution is built from, its building blocks and interfaces classified by their role in the change, and what that does to the architecture as it stands.
- Template: `templates/sad.md`.
- Inputs: one parent, the lowest layer the project has above it (the intent alone, the assignment, the BRD or the user stories, and whatever stands above that). The solution design, where the project has one, is not its parent but a sibling it cites. Also `decisions.md`, the ledger and the project's threads. The architecture as it stands is what the principal says of it and what the sources he directs hold (an export of the organisation's model, an earlier SAD, an inventory, or the answer of a connector), each put in through `/ingest`. The principles the organisation's architecture is held to are put in the same way where the principal directs a source that holds them.
- Prefixes: BB, INT, TBC.
- Command: `/forge sad`.

## See also

- [The document chain](../about/the-document-chain.md): why the listing of that directory is the one list.
- [The BRD](../about/the-brd.md): what the BRD holds and why.
- [The user stories](../about/the-user-stories.md): what the stories hold and why.
- [The SAD](../about/the-sad.md): what the SAD holds and why.
- [ID scheme](id-scheme.md): the table of prefixes, each with what it means and where its items live.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
