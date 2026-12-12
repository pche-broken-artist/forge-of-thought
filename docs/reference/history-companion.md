---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: e57350796ffb7d92
inputs:
  - templates/history.md
  - CLAUDE.md#Versioning & status
  - .claude/reference/project-layout.md
---

# History companion

The history companion is the file `<file>.history.md` that sits beside a versioned document and records every change of it, one line each. This page gives its shape record by record, for the user who reads it and the extender who writes tools or definitions that append to it.

## The files

```
<file>.history.md           # history companion
<file>.history.archive.md   # a history written before the log: its
                            # table as it stood, immutable, the log
                            # beginning with the next version, the
                            # history of an item a search of both
```

The companion holds the history of its document and is not part of the document's body: the body is the current state, the companion is the record. It is appended at the end and never rewritten. Every versioned document has one: every artefact, every recipe and every work specification.

## Front-matter

| Key | Value |
|---|---|
| `project` | the slug of the project |
| `document` | the versioned document the history belongs to |

The heading is `# History - <file>`. The line `<!-- Shape: templates/history.md -->` follows it.

## The record line

One record is one line, not wrapped:

```
- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <what the user must do> | Was: <wording that ceased to hold>
```

| Field | Content |
|---|---|
| date | the date of the change, `YYYY-MM-DD` |
| version | the version of the document after the change |
| author | the handle that the instance file gives the principal (the person whose thinking is forged) |
| subject | an ID, several IDs where the whole line holds for each, or a place without an ID |
| kind | one of the kinds below |
| reason | why the change was made |
| `Action:` | what the user must do |
| `Was:` | the wording that ceased to hold |

### Kinds

| Kind | Meaning |
|---|---|
| `created` | the subject was born |
| `changed` | the subject was changed |
| `closed` | the subject was settled |
| `removed` | the subject was taken away |
| `approved` | the version was signed off |

### Subject

The subject is one of:

- an ID
- several IDs, where the whole line holds for each
- a place without an ID: a section, the file, or, in the forge's own project, the operating layer

### Fields left out

- `reason` is left out on `created`.
- `Action:` and `Was:` stand only where the record has them.
- `Was:` is always last.
- Paragraphs inside `Was:` are divided by `<br>`.

### Author

The author is the handle the instance file gives its principal. Where the file gives none, a write that would append a record stops before it writes and offers `/setup`, which adds the line. The handle is never guessed.

## Records at a document's birth

At the birth of a document two records are written:

```
- YYYY-MM-DD | 0.1 | <author> | <file> | created
- YYYY-MM-DD | 0.1 | <author> | POS.0010, POS.0020, THR.0010 | created
```

The first is the record of the file. The second names every item born with it. The IDs above are the template's own placeholders.

## Records of state

A record of state carries the current version and does not raise it. These are its shapes:

| What | Where it is written | Record |
|---|---|---|
| the mining of a brief | the intent's history, with the brief's file as subject | `00-brief-<name>.md \| changed \| mined: pending \| partial \| mined \| dropped, <note>` |
| a finding settled | the history of the artefact whose version settled it; the intent's history where no version did or the check was of the engine | `FND.NNNN \| closed \| <what fixed it>`, with `resolved` for a finding |
| a challenge settled | as for a finding | `FND.NNNN \| closed \| <what fixed it>`, with `accepted` for a challenge |
| the making of a work product | the specification's history | `<file> \| changed \| state: current; made <date> from <the inputs with their versions>` |
| a write of the specification after a making | the specification's history | `<file> \| changed \| state: stale` |
| the principal's word that the product is made by hand | the specification's history | `<file> \| changed \| state: by hand` |

The records a thread's birth and closing get are defined in the thread skill (`.claude/skills/thread/SKILL.md`).

## What is never a record

`rejected`, `parked` and `obsolete` are the verdict of a decision, written in the decision log (`templates/decisions.md`). They are never a record of a history.

## How a record is written

A record is appended at the end of the file through `python scripts/forge-record.py`, never by an edit. It is written in the same step as the change it records.

## The archive

`<file>.history.archive.md` holds a history table written before the log existed, as it stood. It is immutable. The log begins with the next version. A search of the history of an item reads both files.

## See also

- [Versioning and front-matter](versioning-and-front-matter.md): the fields the companion feeds.
- [Read the history of an item](../use/read-the-history-of-an-item.md): reading one item's records by command.
- [Scripts](scripts.md): the record script, its two forms and what it refuses.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
