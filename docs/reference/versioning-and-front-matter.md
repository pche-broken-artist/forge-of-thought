---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: fb6ff11f1a473b62
inputs:
  - CLAUDE.md#Versioning & status
  - templates/intent.md
  - templates/brief.md
  - templates/brd.md
  - templates/user-stories.md
  - templates/recipe.md
  - templates/work.md
  - templates/index.md
---

# Versioning and front-matter

This page states the version scheme of the forge and the header fields
(the front-matter) of an artefact, a brief, a recipe, a work
specification and a resource index, for the user, the extender and the
evaluator. The principal is whoever's thinking is being forged.

## The version scheme

Integers denote signed-off versions.

| Version | Meaning |
|---|---|
| `0.1`, `0.2`, ... | drafts before the first approval |
| `1.0` | approved |
| `1.1`, `1.2`, ... | changes made after approval, not yet approved themselves |
| `2.0` | the next approved version, incorporating all changes since `1.0` |

## What a header carries

A header carries `version` and `status`, beside what does not change
with the work: `project`, a brief's `title` and `author`, an index's
`directory`. It carries nothing that changes with a round of work. The
date and the last change of a document are computed from its history by
whatever reads them (the history command, the ledger), never carried in
the header.

## The status rule

- `status` is one of `draft`, `approved`, `superseded`.
- Status must agree with the number: an integer version is `approved`,
  anything else is not.
- A recipe carries no status.

## The history companion

Every versioned document keeps its history in an append-only companion
beside it, named `<file>.history.md`, never in its body. The body is the
current state, the companion the record. The shape of the record is on
[History companion](history-companion.md).

## The header fields by kind

### Artefact (intent and the layers below it)

Fields of the intent template:

| Field | Value |
|---|---|
| `version` | `0.1` in a new file |
| `status` | `draft`, `approved` or `superseded` |
| `project` | the project's slug |
| `audience` | who reads the artefact (the intent template has `principal + Claude only`) |

The BRD and the user stories add one field:

| Field | Value |
|---|---|
| `parent` | the document the artefact is made from |

- A BRD takes `20-assignment.md` or `10-intent.md`.
- User stories take `30-brd.md` or `10-intent.md` (a small change, on the
  principal's word).

### Brief

| Field | Value |
|---|---|
| `project` | the project's slug |
| `title` | the working title |
| `author` | the principal's handle |
| `version` | `0.1` in a new file |
| `status` | `draft` in a new file |

Only this header is fixed; the text below it is free-form.

### Recipe

| Field | Value |
|---|---|
| `project` | the project's slug |
| `purpose` | the purpose of the render |
| `audience` | who the render is for |
| `version` | `0.1` in a new file |
| `output` | optional; overrides the default `renders/<recipe>.md`; read relative to the project root, a leading slash meaning the engine root |
| `languages` | optional; the first language is primary, the rest its translations, one render per language as `renders/<recipe>.<lang>.md` |

- A recipe has a `version` and no `status`.
- A recipe stays at `0.x` unless the principal names an integer, from
  which the count goes on. Claude never proposes an integer.

### Work specification

| Field | Value |
|---|---|
| `version` | `0.1` in a new file |
| `status` | `draft`, `approved` or `superseded` |
| `project` | the project's slug |
| `file` | `work/<name>.<ext>`: the file this specification makes, named by the work alone |

### Resource index

| Field | Value |
|---|---|
| `project` | the project's slug |
| `directory` | `sources` or `research` |

An index carries no `version` and no `status`. A research note and a
research plan carry no version either; their front-matter is on
[Research note and bundle](research-bundle.md).

## See also

- [History companion](history-companion.md): the record's shape, and the archive of a history written before the log.
- [Versioning and history](../about/versioning-and-history.md): why.
- [Research note and bundle](research-bundle.md): the front-matter of a research note and plan, which carry no version.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
