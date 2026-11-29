---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 6d326643488173cf
inputs:
  - templates/history.md
  - CLAUDE.md#Versioning & status
  - CLAUDE.md#Repository layout
---

# History companion

The history companion is the file `<file>.history.md` that records every change of one versioned document, one line per change. This page gives its shape exactly, for the user who reads it and the extender who writes records into it. Terms of the forge are explained in the [Glossary](glossary.md).

## The file

Each versioned document has its companion beside it. The body of the document is its current state, the companion is the record of how it got there.

```
<file>.history.md           # history companion
<file>.history.archive.md   # a history table before the log, immutable
```

The archive is a history table from before the log. It is never edited.

## The front-matter

```
---
project: <slug>
document: <file>
---
```

- `project`: the slug of the project the document belongs to.
- `document`: the versioned document this history belongs to.

The title is `# History — <file>`. The companion is part of its document: it is not a row of the ledger and travels with the document through git.

## The record line

One record per change, one line each, appended at the end, never rewritten. Lines are not wrapped.

```
- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <what the user must do> | Was: <wording that ceased to hold>
```

| Field | Content |
|---|---|
| date | the date of the change, `YYYY-MM-DD` |
| version | the version of the document after the change |
| author | the handle that the instance file gives the principal (the person whose thinking is forged) |
| subject | what changed (see The subject) |
| kind | one of the five kinds |
| reason | why it changed; left out on `created` |
| `Action:` | what the user must do; only where the record has it |
| `Was:` | the wording that ceased to hold; only where the record has it, always last |

Paragraphs inside `Was:` are divided by `<br>`.

The author is never guessed. Where the instance file gives no handle, a write that would append a record stops before it writes and offers `/setup`, which adds the line.

## The five kinds

| Kind | Used for |
|---|---|
| `created` | the birth of a document or of items |
| `changed` | a change of a document or an item |
| `closed` | a finding or a challenge settled; a thread closed |
| `removed` | an item taken out |
| `approved` | the document approved |

## The subject

The subject is one of:

- an ID
- several IDs, where the whole line holds for each
- a place without an ID: a section, the file, or, in the forge's own project, the operating layer

## When a field is left out

- `reason` is left out on `created`.
- `Action:` and `Was:` stand only where the record has them.
- `Was:` is always the last field.

## The two records at a document's birth

At the birth of a document there are two records: one of the file, one naming every item born with it.

```
- YYYY-MM-DD | 0.1 | <author> | <file> | created
- YYYY-MM-DD | 0.1 | <author> | <ID>, <ID>, <ID> | created
```

## Records of state

A record of state carries the current version and does not raise it. Its shapes:

| What | Record |
|---|---|
| the mining of a brief, in the intent's history, with the brief's file as subject | `00-brief-<name>.md \| changed \| mined: pending \| partial \| mined \| dropped, <note>` |
| a finding or a challenge settled | `<ID> \| closed \| <what fixed it>` |
| a work product made | `<file> \| changed \| state: current; made <date> from <the inputs with their versions>` |
| the specification written after a making | `<file> \| changed \| state: stale` |
| the principal's word that the file is his | `<file> \| changed \| state: by hand` |

The work-product records stand in the history of its specification. A settled finding or challenge stands in the history of the artefact whose version settled it, or of the intent where no version did or the check was of the engine. The reason is `resolved` for a finding and `accepted` for a challenge.

## Not a record

`rejected`, `parked` and `obsolete` are the verdict of a decision. They are never a record in a history.

## How a record is written

A record is appended at the end of the file through `python scripts/forge-record.py`, in the same step as the change it records, never by an edit. The script, its two forms and what it refuses are on the page [Scripts](scripts.md).

## See also

- [Versioning and front-matter](versioning-and-front-matter.md): the fields the companion feeds.
- [Read the history of an item](../use/read-the-history-of-an-item.md): reading one item's records by command.
- [Scripts](scripts.md): the record script, its two forms and what it refuses.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
