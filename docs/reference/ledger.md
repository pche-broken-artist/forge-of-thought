---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 22b45f95ec31312a
inputs:
  - templates/ledger.md
  - CLAUDE.md#Ledger
  - scripts/forge-ledger.py
---

# Ledger

The ledger is the file `ledger.md` of a project: its state in one place, made from the project's documents each time it is read. This page lists its header, its tables and columns, the state words and the reports, and says where each column is read from. It is for the user who reads a ledger and for the extender who needs to know what feeds it. The principal (the person whose thinking is being forged) is the one the ledger's last section waits on.

## How it is made

The command is one line:

```
python scripts/forge-ledger.py <slug>
```

The argument is the project's slug, or the path of the project's directory. The option `--out PATH` writes the ledger to another file, as a dry run.

The ledger is never kept in git and nobody writes a row of it. The script writes it as a gitignored file. Where a `ledger.md` is hand-kept or tracked by git, the script does not overwrite it: it prints the ledger to the screen or to the `--out` file instead.

## Header

The header is the front-matter of the file.

| Line | Holds | Read from |
|---|---|---|
| `project` | the project's slug | the project file |
| `updated` | the day the ledger was made | the day of the run |
| `kind` | the kind of the project | the project file, echoed |
| `language` | the language of the project's documents | the project file, echoed |
| `unparsed:` | one line per file the script could not parse, as `<file>:<line>` with the cause | the run; the line is not a table row |
| `shape` | a note that the project is of the shape before the migration and is read from its hand-kept ledger | the project file |

The `unparsed:` lines and the `shape` line appear only when they apply. A file that cannot be parsed never stops the run.

## Tables

### Briefs

One row per brief (`00-brief.md` and `00-brief-<name>.md`).

| Column | Read from |
|---|---|
| File | the brief's file name |
| Version | the brief's header |
| Status | the brief's header |
| Mined | the newest mining record in the history of the intent; `pending` until one exists |
| Note | the same record; `—` until one exists |

Mined holds one of these words, which say how far the intent has absorbed the brief:

- `pending`: not yet mined.
- `partial`: mined in part; Note says what remains.
- `mined`: absorbed.
- `dropped`: left out; Note gives the rejected direction.

### Documents

One row per layer of the chain below the briefs. A layer the project does not have has no row.

| Column | Read from |
|---|---|
| File | the document's file name |
| Version | the document's header |
| Status | the document's header |
| Date | the newest content record in the document's history; a state record does not move it |

### Renders

One row per render file.

| Column | Read from |
|---|---|
| Render | the render's file |
| Audience | the audience of the render's recipe |
| Recipe | the render's own provenance front-matter; a translation cites the primary render |
| Inputs | the same provenance |
| Generated | the same provenance |

The documentation index has a row of its own, read from its front-matter. Its Recipe is "none: derived by scripts/docs-index.py". Its Inputs are the documentation map and the version of the intent.

### Published

One row per designed file, read from its companion file `published/<recipe>.md`.

| Column | Read from |
|---|---|
| File | the companion |
| Recipe | the companion |
| From render | the companion |
| Model | the companion |
| Published | the companion |
| State | the render's generated date against the one the companion names |

State holds one of two words:

- `current`: the render's generated date is the one the companion names.
- `stale`: the render is newer, or missing.

### Work

One row per work product.

| Column | Read from |
|---|---|
| File | the specification's header |
| Specification | the specification's header |
| Inputs | the newest state record in the specification's history; `—` until one exists |
| Made | the same record; `—` until one exists |
| State | the same record; `stale` until one exists |

State holds `current`, `stale` or `by hand`.

### Sources

Registration only: one row per entry of `sources/00-INDEX.md`. What a source is and is for stays in the index.

| Column | Read from |
|---|---|
| File | the entry of the index |
| Date | the entry's Date field |
| Date origin | the entry's Date field |
| Form | the entry's Form field |

### Dependencies

Registration only: one row per cited directory of another project, a library's or any other's. The citations are found in the chain, the indexes, the recipes, the work and the research. No version is kept, because the owner of the other project maintains its documents.

| Column | Read from |
|---|---|
| Path | the cited directory |
| Library | the slug of the cited project |
| Used by | the files that cite it |
| Note | the hand-kept ledger of the archive, `—` otherwise |

### Research

Registration only: one row per note in `research/`. A research bundle is one row, read by its head file `00-plan.md`. A bundle without that head is named as such in the row. What a note answers stays in `research/00-INDEX.md`.

| Column | Read from |
|---|---|
| File | the note, or the bundle's directory |
| Date | the front-matter of the note or of the head |
| Derived from | the same front-matter |

### Findings

The findings of the critic and of the checks form one sequence. A finding is born by its report in `reviews/`, with State `open`.

| Column | Read from |
|---|---|
| ID | the finding's heading in the report |
| Severity | the same heading |
| Category | the same heading; a check's category is `conformance` |
| State | the newest of the sources below |
| Source review | the first report that names the finding |
| Resolution | the newest of the sources below |

State and Resolution come from the newest of these:

- a `closed` record that has the finding as its subject: State `resolved`, Resolution the record's reason.
- the Verdict line of a decision: State `rejected`, `parked` or `obsolete`, Resolution the decision.
- a later report that names the finding as reopened under "Known as": State `open` again.

An `overruled` in an older record is read as `rejected`.

### Challenges

The challenges form one sequence, born by the report in `challenges/` with State `open`.

| Column | Read from |
|---|---|
| ID | the challenge's heading in the report |
| State | the newest of the sources below |
| Headline | the heading, with the severity in brackets |
| Source review | the report |
| Resolution | the newest of the sources below |

State and Resolution come from the newest of these:

- a `closed` record: State `accepted`, Resolution the record's reason.
- the Verdict line of a decision: State `rejected`, `parked` or `obsolete`, Resolution the decision.

## Waiting on principal

This section lists what waits on the principal, one line per matter. A line cites its source and never copies it. The section has these parts, in this order.

1. The open threads. Those something waits on come first, then the rest by priority. Each line gives the priority and what waits on it in brackets, the thread's first sentence and its last dated paragraph.
2. The open questions (the TBCs a document is not finished with). The unowned and the blocking come first. The line of an unowned one says `no owner` in brackets, the line of a blocking one says `blocks`. The one written `owner: principal` follows, by its first sentence. A TBC with another owner that blocks nothing has no line.
3. The open findings of the critic and the open challenges.
4. Under the heading Parked, the parked findings and challenges, each with its decision.

Free text without an ID has no place in this section.

## Reports

The section Reports holds what the merged files cannot say. It stands only when there is something to report. There are three reports:

- an ID defined twice.
- a closed thread touched by a later commit.
- a thread cited by its ID with neither a thread file nor a closed record.

## The ledger of a library

A project of the kind `library` keeps only these tables and sections:

- Renders
- Sources
- Dependencies
- Research
- Waiting on principal

The Findings table returns with a check's first finding. A project of the kind `thought` keeps every table.

## The archive

`ledger.archive.md` is the hand-kept ledger as it stood at the migration of the project; it is never changed. Its rows of Briefs, Work, Findings and Challenges are read for every item that has no record of the present shape. A newer record overrides the archive.

## See also

- [See where a project stands](../use/see-where-a-project-stands.md): reading the ledger through `/ledger`.
- [The ledger, made from the records](../about/the-ledger.md): why the ledger is made from the records.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
