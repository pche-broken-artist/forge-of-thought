---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: a3a966a5c79b0375
inputs:
  - templates/history.md
  - CLAUDE.md#Versioning & status
  - .claude/reference/project-layout.md
---

# History companion

The history companion is the file `<file>.history.md` that sits beside a versioned document and records every change of it, one line each. This page is for the user and the extender who need the exact shape of that file and of its records.

## The files

```
<file>.history.md           # history companion
<file>.history.archive.md   # a history table before the log, immutable
```

- The companion is part of its document. It is not a row of the ledger (the state of a project, made at read time) and it travels with the document through git.
- The body of the document is its current state. The companion is the record of how it came to be.
- The archive beside it holds a history table from before the log. It is immutable.

## The front-matter

```
---
project: <slug>
document: <file>
---
```

- `project` is the slug of the project.
- `document` is the versioned document the history belongs to.

The heading below it is `# History — <file>`.

## The record

One record is one line, appended at the end of the file and never rewritten. Lines are not wrapped.

```
- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <what the user must do> | Was: <wording that ceased to hold>
```

| Field | What it holds |
|---|---|
| date | the date of the change, `YYYY-MM-DD` |
| version | the version of the document after the change |
| author | the handle of the one who decided the change, the handle the instance file gives its principal (the principal is whoever's thinking is being forged) |
| subject | what changed (see Subject) |
| kind | one of the kinds below |
| reason | why it changed |
| `Action:` | what the user must do because of the change |
| `Was:` | the wording that ceased to hold |

### Kinds

- `created`
- `changed`
- `closed`
- `removed`
- `approved`

### Subject

The subject is one of these:

- an ID
- several IDs, where the whole line holds for each
- a place without an ID: a section, or the file
- in the forge's own project, the operating layer

### When a field is left out

- `reason` is left out on `created`.
- `Action` and `Was` stand only where the record has them.
- `Was` is always last. Paragraphs inside it are divided by `<br>`.

### The author

The author is never guessed. Where the instance file gives the principal no handle, a write that would append a record stops before it writes and offers `/setup`, which adds the line.

## The records at a document's birth

At the birth of a document two records are written:

- one record of the file
- one record naming every item born with it

```
- YYYY-MM-DD | 0.1 | <author> | <file> | created
- YYYY-MM-DD | 0.1 | <author> | <ID>, <ID>, <ID> | created
```

## Records of state

A record of state carries the current version and does not raise it. Its shapes:

| What | Where it stands | Record |
|---|---|---|
| the mining of a brief | the intent's history, the brief's file as subject | `00-brief-<name>.md \| changed \| mined: pending \| partial \| mined \| dropped, <note>` |
| a finding settled | the history of the artefact whose version settled it; the intent's history where no version did or the check was of the engine | `<finding ID> \| closed \| <what fixed it>`, with `resolved` as the state |
| a challenge settled | the same places | `<challenge ID> \| closed \| <what fixed it>`, with `accepted` as the state |
| a work product made | the specification's history | `<file> \| changed \| state: current; made <date> from <the inputs with their versions>` |
| a specification written after a making | the specification's history | `<file> \| changed \| state: stale` |
| the principal's word that the file is his | the specification's history | `<file> \| changed \| state: by hand` |

The records of a thread's birth and closing are defined by the thread command.

## What is not a record

`rejected`, `parked` and `obsolete` are the verdict of a decision (see the decisions template). They are never a record in a history.

## How a record is written

A record is appended at the end of the file through the record script, in the same step as the change:

```
python scripts/forge-record.py
```

It is never written by an edit of the file.

## See also

- [Versioning and front-matter](versioning-and-front-matter.md): the fields the companion feeds.
- [Read the history of an item](../use/read-the-history-of-an-item.md): reading one item's records by command.
- [Scripts](scripts.md): the record script, its two forms and what it refuses.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
