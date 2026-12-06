---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 0096fa8efbface21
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

This page lists the artefacts of today's chain, one row per
definition: the file each is kept in, its template, what it is made
from, the prefixes of its items and the command that works it. It is
for the user, the extender and the evaluator who look up an artefact.
The principal (the person whose thinking is forged) works each one
through its command.

The listing of `.claude/skills/forge/states/` is the one list of the
artefacts, one definition each. The order below is the order of the
file numbers. How the chain is built is explained in
[The document chain](../about/the-document-chain.md).

## Overview

| Artefact | File | Description | Template | Command |
|---|---|---|---|---|
| Brief | `00-brief.md` or `00-brief-<name>.md` | Compose or finish a brief: the principal's idea put together, found with Claude or handed over, approved when done | `templates/brief.md` | `/forge brief` |
| Intent | `10-intent.md` | Iterate 10-intent.md: the briefs chiselled into what the principal holds | `templates/intent.md` | `/forge intent` |
| Assignment | `20-assignment.md` | Iterate 20-assignment.md: the intent's in-scope substance carried to the recipients in a joint pass | `templates/assignment.md` | `/forge assignment` |
| BRD | `30-brd.md` | Iterate 30-brd.md: the business requirements: the assignment or the intent broken into rules, behaviour and qualities the stakeholders can review and the delivery can estimate; a source put in yields a draft BRD as a work product | `templates/brd.md` | `/forge brd` |
| User stories | `35-user-stories.md` | Iterate 35-user-stories.md: the requirements broken into stories of behaviour that the stakeholders approve as a whole, the delivery builds from and the testers test from | `templates/user-stories.md` | `/forge user-stories` |
| Solution design | `40-solution-design.md` | Iterate 40-solution-design.md: how the things wanted are realised, part by part, with the choices they rest on | `templates/solution-design.md` | `/forge solution-design` |

A layer a project does not have is not missing.

## Brief

- File: `00-brief.md` (bare) or `00-brief-<name>.md` (with a name, for
  a later whole of thinking born during the project's life).
- Description: Compose or finish a brief: the principal's idea put
  together, found with Claude or handed over, approved when done.
- Template: `templates/brief.md`.
- Inputs: the principal's thought, however it arrives. Around it,
  gathered during the elicitation: research notes (`research/`),
  sources (`sources/`) and Claude's own proposals. The existing intent
  and the ledger are read only to know what already stands.
- Prefixes: none.
- Command: `/forge brief [name] [slug]`.

## Intent

- File: `10-intent.md`.
- Description: Iterate 10-intent.md: the briefs chiselled into what
  the principal holds.
- Template: `templates/intent.md`.
- Inputs: the briefs the principal says to mine (`00-brief.md` and
  any `00-brief-<name>.md`, approved or not), `decisions.md`, the
  ledger; sources only as the principal directs. The intent as it
  stands is read with the project's threads, `threads/`.
- Prefixes: POS, FCT, THR, REJ.
- Command: `/forge intent [slug]`.

## Assignment

- File: `20-assignment.md`.
- Description: Iterate 20-assignment.md: the intent's in-scope
  substance carried to the recipients in a joint pass.
- Template: `templates/assignment.md`.
- Inputs: `10-intent.md`, `decisions.md`, the ledger. The intent is
  read with the project's threads, `threads/`.
- Prefixes: REQ, OOS, CON, ASM, DEL, TBC, SCR.
- Command: `/forge assignment [slug]`.

## BRD

- File: `30-brd.md`. A draft made from a file someone else wrote is
  a work product in `work/`, never `30-brd.md`.
- Description: Iterate 30-brd.md: the business requirements: the
  assignment or the intent broken into rules, behaviour and qualities
  the stakeholders can review and the delivery can estimate; a source
  put in yields a draft BRD as a work product.
- Template: `templates/brd.md`.
- Inputs: one parent, named by the principal when he asks for the
  BRD.
  - `20-assignment.md`, read with `10-intent.md` and `threads/`.
  - `10-intent.md` with `threads/`, where the project has no
    assignment.
  - Around the parent: `decisions.md`, the ledger, the DEL items of
    an assignment, the roster of areas of the instance (the areas of
    the enterprise a BRD must consider and which of them are
    mandatory; a library document of the instance, cited by path; a
    project with no enterprise around it says `Roster: none`), the
    group's standard where the instance has one (a library document
    likewise), the indexes of the project's resources and of every
    library it depends on, and sources and research as the principal
    directs.
- Prefixes: BR, UC, DEP, NFR, OOS, ASM, TBC, SCR. BR, UC, DEP and NFR
  are the BRD's own.
- Command: `/forge brd [slug]`.
- Read more: [The BRD](../about/the-brd.md).

## User stories

- File: `35-user-stories.md`. Stories made from a requirements
  document of someone else are a work product in `work/`, never
  `35-user-stories.md`.
- Description: Iterate 35-user-stories.md: the requirements broken
  into stories of behaviour that the stakeholders approve as a whole,
  the delivery builds from and the testers test from.
- Template: `templates/user-stories.md`.
- Inputs: one parent, named by the principal when he asks for the
  stories.
  - `30-brd.md`, read with the layers above it.
  - `10-intent.md` with `threads/`, for a small change when the
    principal says so.
  - Around the parent: `decisions.md`, the ledger, the indexes of the
    project's resources, sources and research as the principal
    directs.
- Prefixes: US, TBC. US is the layer's own.
- Command: `/forge user-stories [slug]`.
- Read more: [The user stories](../about/the-user-stories.md).

## Solution design

- File: `40-solution-design.md`.
- Description: Iterate 40-solution-design.md: how the things wanted
  are realised, part by part, with the choices they rest on.
- Template: `templates/solution-design.md`.
- Inputs: the lowest layer the project has above it (the intent
  alone, the assignment, the BRD or the user stories, and whatever
  stands above that), `decisions.md`, the ledger. The intent is read
  with the project's threads, `threads/`. Where the thing already
  exists, what realises it is read as it stands. Research and sources
  as the principal directs.
- Prefixes: SOL, TBC.
- Command: `/forge solution-design [slug]`.

## See also

- [The document chain](../about/the-document-chain.md): why the listing of that directory is the one list.
- [The BRD](../about/the-brd.md): what the BRD holds and why.
- [The user stories](../about/the-user-stories.md): what the stories hold and why.
- [ID scheme](id-scheme.md): the table of prefixes, each with what it means and where its items live.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
