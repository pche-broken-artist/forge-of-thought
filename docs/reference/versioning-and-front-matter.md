---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 8a7087b63fa2fc09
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

This page states the version scheme of the forge and the header
fields (the front-matter) of an artefact, a brief, a recipe, a work
specification and a resource index. It is for anyone who reads or
writes these headers. The principal is whoever's thinking is being
forged.

## The version scheme

Integers denote signed-off versions.

| Version | Meaning |
|---|---|
| `0.1`, `0.2`, ... | drafts before the first approval |
| `1.0` | approved |
| `1.1`, `1.2`, ... | changes made after approval, not yet approved themselves |
| `2.0` | the next approved version, incorporating all changes since `1.0` |

## What a header carries

A header carries nothing that changes with a round of work.

- It carries `version` and `status`.
- It carries what does not change with the work: `project`, the
  `title` and `author` of a brief, the `directory` of an index.
- The date and the last change of a document are not in its header.
  Whatever reads them computes them from the document's history.

## The status rule

- `status` is one of `draft`, `approved`, `superseded`.
- Status agrees with the number: an integer version is `approved`,
  anything else is not.
- A recipe carries no status. It stays at `0.x` unless the principal
  names an integer, from which the count goes on. Claude never
  proposes an integer for a recipe.

## The companion's file name

Every versioned document keeps its history in an append-only
companion named `<file>.history.md`, beside the document and never in
its body. This holds for every artefact, every recipe and every work
specification. The templates give the names of the chain's own, for
example `30-brd.history.md` and `35-user-stories.history.md`.

## Fields by document

### Artefact (intent, BRD, user stories)

Template of the intent: `templates/intent.md`.

| Field | Value |
|---|---|
| `version` | `0.1` at birth |
| `status` | `draft \| approved \| superseded` |
| `project` | the project's slug |
| `audience` | the intent's template gives `principal + Claude only` |

A BRD (`templates/brd.md`) and the user stories
(`templates/user-stories.md`) carry `version`, `status` and `project`,
and add `parent:`.

| Document | `parent:` takes |
|---|---|
| BRD | `20-assignment.md` or `10-intent.md` |
| User stories | `30-brd.md` or `10-intent.md` (a small change, on the principal's word) |

A BRD or stories made from a source is a work product, not an
artefact of the chain.

### Brief

Template: `templates/brief.md`. Only the header is fixed; the text
below it is free-form.

| Field | Value |
|---|---|
| `project` | the project's slug |
| `title` | the working title |
| `author` | the principal's handle |
| `version` | `0.1` at birth |
| `status` | `draft` at birth |

### Recipe

Template: `templates/recipe.md`.

| Field | Value |
|---|---|
| `project` | the project's slug |
| `purpose` | the purpose of the render |
| `audience` | the audience of the render |
| `version` | `0.1` at birth; no `status` |
| `output:` | optional; a path that overrides the default `renders/<recipe>.md`, read relative to the project root, a leading slash meaning the engine root |
| `languages:` | optional; a list such as `cs, en`, the first primary and the rest its translations, one render per language as `renders/<recipe>.<lang>.md` |

### Work specification

Template: `templates/work.md`.

| Field | Value |
|---|---|
| `version` | `0.1` at birth |
| `status` | `draft \| approved \| superseded` |
| `project` | the project's slug |
| `file:` | the file the specification makes, `work/<name>.<ext>`, named by the work alone |

### Resource index

Template: `templates/index.md`.

| Field | Value |
|---|---|
| `project` | the project's slug |
| `directory` | `sources` or `research` |

An index carries no `version` and no `status`. A research note and
plan carry no version either; their front-matter is on the page
linked below.

## See also

- [History companion](history-companion.md): the record's shape, and the archive of a history written before the log.
- [Versioning and history](../about/versioning-and-history.md): why.
- [Research note and bundle](research-bundle.md): the front-matter of a research note and plan, which carry no version.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
