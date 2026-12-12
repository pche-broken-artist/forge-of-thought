---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: b3bea4bb29891b99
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

This page states the version scheme of the forge and the header fields (the front-matter) of each kind of versioned document: an artefact, a brief, a recipe, a work specification and a resource index. It is for anyone who reads or writes these headers. The principal is the person whose thinking is being forged.

## The version scheme

Integers denote signed-off versions.

| Version | Meaning |
|---|---|
| `0.1`, `0.2`, ... | drafts before the first approval |
| `1.0` | approved |
| `1.1`, `1.2`, ... | changes made after approval, not yet approved themselves |
| `2.0` | the next approved version, incorporating all changes since `1.0` |

## What a header carries

A header carries nothing that changes with an operation. It carries `version` and `status`, beside what does not change with the work: `project`, a brief's `title` and `author`, an index's `directory`.

The date and the last change of a document are computed from its history by whatever reads them (`/history`, the ledger). They are never carried in a header.

## The status rule

`status` is one of `draft`, `approved`, `superseded`.

Status must agree with the number: an integer version is `approved`, anything else is not.

A recipe carries no status. It stays at `0.x` unless the principal names an integer, from which the count goes on. Claude never proposes one.

## The history companion

Every versioned document keeps its history in an append-only companion file beside it, named `<file>.history.md`. The history is never kept in the body. The record's shape is on [History companion](history-companion.md).

## Fields by kind of document

### Artefact (intent and the layers below it)

The intent's template has these fields:

| Field | Value |
|---|---|
| `version` | the number, `0.1` on a new document |
| `status` | `draft`, `approved` or `superseded` |
| `project` | the project slug |
| `audience` | who reads the document |

A BRD and the user stories add `parent`:

| Document | `parent` takes |
|---|---|
| BRD | `20-assignment.md` or `10-intent.md` |
| User stories | `30-brd.md` or `10-intent.md` (a small change, on the principal's word) |

A BRD or user stories made from a source is a work product, not an artefact of the chain.

Their companions are named after the file: `30-brd.history.md` for the BRD, `35-user-stories.history.md` for the user stories.

### Brief

| Field | Value |
|---|---|
| `project` | the project slug |
| `title` | the working title |
| `author` | the principal's handle |
| `version` | the number, `0.1` on a new brief |
| `status` | `draft`, `approved` or `superseded` |

Only this header is fixed. The text below it is free-form.

### Recipe

| Field | Value |
|---|---|
| `project` | the project slug |
| `purpose` | the purpose of the render |
| `audience` | who the render is for |
| `version` | the number, `0.1` on a new recipe |
| `output` | optional: overrides the default `renders/<recipe>.md`; where the format makes a file of its own, a video or a picture, the place of that file; read relative to the project root, a leading slash meaning the engine root |
| `languages` | optional: the first is primary, the rest its translations; one render per language, `renders/<recipe>.<lang>.md` |

A recipe has no `status`.

### Work specification

| Field | Value |
|---|---|
| `version` | the number, `0.1` on a new specification |
| `status` | `draft`, `approved` or `superseded` |
| `project` | the project slug |
| `file` | the file this specification makes, `work/<name>.<ext>`, named by the work alone |

### Resource index

| Field | Value |
|---|---|
| `project` | the project slug |
| `directory` | `sources` or `research` |

An index carries no `version` and no `status`. The front-matter of a research note and plan, which carry no version, is on [Research note and bundle](research-bundle.md).

## See also

- [History companion](history-companion.md): the record's shape, and the archive of a history written before the log.
- [Versioning and history](../about/versioning-and-history.md): why.
- [Research note and bundle](research-bundle.md): the front-matter of a research note and plan, which carry no version.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
