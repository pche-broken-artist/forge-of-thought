---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 685c7af0e2cb06b9
inputs:
  - templates/history.md
  - CLAUDE.md#Versioning & status
  - .claude/reference/project-layout.md
---

# History companion

The history companion is the file `<file>.history.md` that lies beside
a versioned document and records what changed in it, one line per
change. This page is for the user and the extender who read or write
such a file, and it gives its shape record by record. The terms of the
forge are in the [Glossary](glossary.md).

## The files

```
<file>.history.md            # history companion
<file>.history.archive.md    # a history table before the log, immutable
```

- The companion is append-only. It is the record of its document, and
  the body of the document is the current state.
- Every versioned document has one: every artefact, every recipe and
  every work specification.
- The archive is a history table from before the log was kept as
  records. It is immutable.
- A record is appended at the end of the companion through
  `python scripts/forge-record.py`, never by an edit. The script is
  described in [Scripts](scripts.md).

## The front-matter

| Key | Holds |
|---|---|
| `project` | the slug of the project |
| `document` | the versioned document this history belongs to |

The title is `# History - <file>`. The line `<!-- Shape:
templates/history.md -->` follows it.

## The record line

One record is one line, appended at the end and never rewritten. Lines
are not wrapped.

```
- <date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <what the user must do> | Was: <wording that ceased to hold>
```

| Field | Holds |
|---|---|
| date | the date of the record, `YYYY-MM-DD` |
| version | the version of the document the record carries |
| author | the handle the instance gives its principal (the person whose thinking is forged); the one who decided the change |
| subject | what changed (see Subject) |
| kind | one of the five kinds |
| reason | why it changed |
| `Action:` | what the user must do |
| `Was:` | the wording that ceased to hold |

### The five kinds

- `created`
- `changed`
- `closed`
- `removed`
- `approved`

### The subject

The subject is one of:

- an ID
- several IDs, where the whole line holds for each
- a place without an ID: a section, the file, or in the forge's own
  project the operating layer

### What is left out

- The reason is left out on `created`.
- `Action` and `Was` stand only where the record has them.
- `Was` is always last. Paragraphs in it are divided by `<br>`.
- Where the instance gives its principal no handle, a write that would
  append a record stops before it writes and offers `/setup`, which
  adds the line. The handle is never guessed.

## The two records at a document's birth

At the birth of a document there are two records:

- one of the file
- one naming every item born with it

```
- YYYY-MM-DD | 0.1 | <author> | <file> | created
- YYYY-MM-DD | 0.1 | <author> | <IDs of the items> | created
```

## Records of state

A record of state carries the current version and does not raise it.
Its shapes:

| What | Where it stands | Shape |
|---|---|---|
| the mining of a brief | the history of the intent, the brief's file as subject | `00-brief-<name>.md \| changed \| mined: pending \| partial \| mined \| dropped, <note>` |
| a finding settled | the history of the artefact whose version settled it, or of the intent where no version did or the check was of the engine | the finding's ID `\| closed \| <what fixed it>`, the reason word `resolved` |
| a challenge settled | the same places | the challenge's ID `\| closed \| <what fixed it>`, the reason word `accepted` |
| a work product made | the history of its specification | `<file> \| changed \| state: current; made <date> from <the inputs with their versions>` |
| a work product's specification written after a making | the same | `<file> \| changed \| state: stale` |
| a work product worked by the principal's word | the same | `<file> \| changed \| state: by hand` |

## Not a record

`rejected`, `parked` and `obsolete` are the verdict of a decision.
They are never a record in a history.

## See also

- [Versioning and front-matter](versioning-and-front-matter.md): the fields the companion feeds.
- [Read the history of an item](../use/read-the-history-of-an-item.md): reading one item's records by command.
- [Scripts](scripts.md): the record script, its two forms and what it refuses.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
