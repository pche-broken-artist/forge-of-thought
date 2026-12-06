---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 09defd4c918ea83b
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

This page lists the version scheme and the header fields (the
front-matter) of an artefact, a brief, a recipe, a work specification
and a resource index, for anyone who writes, reads or checks these
documents. The principal is whoever's thinking is being forged.

## The version scheme

Integers denote signed-off versions.

| Version | Meaning |
|---|---|
| `0.1`, `0.2`, ... | drafts before the first approval |
| `1.0` | approved |
| `1.1`, `1.2`, ... | changes made after approval, not yet approved themselves |
| `2.0` | the next approved version, incorporating all changes since `1.0` |

## What a header carries

A header carries nothing that changes with a round of work. It holds
`version` and `status`, and beside them what does not change with the
work: `project`, a brief's `title` and `author`, an index's
`directory`.

The date and the last change of a document are computed from its
history by whatever reads them. They are never carried in the header.

## The status rule

The status words are `draft`, `approved` and `superseded`.

Status must agree with the number: an integer version is `approved`,
and anything else is not.

## The history companion

Every versioned document keeps its history in an append-only companion
named `<file>.history.md`, beside the document and never in its body.
The body is the current state, the companion the record. For the
shape of a record, see [History companion](history-companion.md).

## The header fields by document

### Artefact

An artefact is a document of the chain, such as the intent.

| Field | Value |
|---|---|
| `version` | the version, as in the scheme above |
| `status` | `draft`, `approved` or `superseded` |
| `project` | the project's slug |
| `audience` | who reads the document |

### BRD and user stories

A BRD and a set of user stories carry the four fields of an artefact
and add one.

| Field | Value |
|---|---|
| `parent` | the document the BRD or the stories are made from |

For a BRD the parent is the assignment or the intent. For user stories
the parent is the BRD, or the intent where the principal says a small
change needs no BRD. A BRD or stories made from a source are a work
product, not an artefact of the chain.

### Brief

| Field | Value |
|---|---|
| `project` | the project's slug |
| `title` | the working title |
| `author` | the principal |
| `version` | the version, as in the scheme above |
| `status` | `draft`, `approved` or `superseded` |

Only this header is fixed. The text below it is free-form.

### Recipe

A recipe carries no `status`.

| Field | Value |
|---|---|
| `project` | the project's slug |
| `purpose` | what the render is for |
| `audience` | who reads the render |
| `version` | stays `0.x` unless the principal names an integer, from which the count goes on |
| `output` | optional: a path that overrides the default `renders/<recipe>.md`, read relative to the project root |
| `languages` | optional: the first language is primary, the rest are its translations, one render per language as `renders/<recipe>.<lang>.md` |

An integer version of a recipe is the principal's own mark, not an
approval. Claude never proposes one.

### Work specification

A work specification carries the four fields of an artefact and adds
one.

| Field | Value |
|---|---|
| `file` | the path of the file the specification makes, `work/<name>.<ext>`, named by the work alone |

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

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
