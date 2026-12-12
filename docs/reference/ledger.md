---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: d75874bc23e35a05
inputs:
  - templates/ledger.md
  - CLAUDE.md#Ledger
  - scripts/forge-ledger.py
---

# Ledger

The ledger is the file `ledger.md` of a project: the one place where
the state of the project's documents is read, made from the documents
themselves each time it is wanted. This page is for the user and the
extender who need its header, its tables, its columns and the place
each column is read from.

## How it is made

- The ledger is made by `python scripts/forge-ledger.py <slug>`.
- The argument may also be the path of a project's directory.
- `--out PATH` writes the ledger to that file instead of the project's
  `ledger.md`, as a dry run.
- It is never kept in git. Where `ledger.md` is tracked by git, or is
  the hand-kept ledger of a project not yet migrated, the script prints
  the ledger and does not write the file.
- Nobody writes a row by hand. Every command that changes state
  remakes the ledger by the script.
- A file the script cannot parse never stops it: the exit code is 0 and
  the file is named in the header (see below).

Reading the ledger through `/ledger` is described in
[See where a project stands](../use/see-where-a-project-stands.md).
Why it is made from the records is described in
[The ledger, made from the records](../about/the-ledger.md).

## Header

The header is front-matter, followed by the title `# Ledger` and the
project's slug.

| Line | Holds |
|---|---|
| `project` | the project's slug |
| `updated` | the day the ledger was made |
| `kind` | the project's kind, read from the project file |
| `language` | the project's language, read from the project file |
| `shape` | only for a project not yet migrated: it says the ledger is read from the hand-kept ledger as the archive |
| `unparsed: <file>:<line> (<what>)` | one line per file the script could not parse; there is no row for it |

## Kinds of project and the tables they keep

- A project of kind `thought` keeps every table below.
- A project of kind `library` keeps only Renders, Sources,
  Dependencies, Research and Waiting on principal. The Findings table
  returns with a check's first finding.

## The archive

`ledger.archive.md` is the hand-kept ledger as it stood at the
migration, and it is immutable. Its Briefs, Work, Findings and
Challenges rows are read for every item without a record of the new
shape. A newer record overrides the archive row. Its Documents,
Published, Sources and Dependencies rows fill in what a document or
an index entry does not carry.

## Tables

### Briefs

One row per brief (`00-brief.md` and `00-brief-<name>.md`).

| Column | Read from |
|---|---|
| File | the brief's file name |
| Version | the brief's header |
| Status | the brief's header |
| Mined | the newest mining record of the intent's history; `pending` until one exists |
| Note | the same record; `—` until one exists |

State words of Mined:

- `pending`: the intent has not absorbed the brief.
- `partial`: it has absorbed part; Note says what remains.
- `mined`: it has absorbed all of it.
- `dropped`: it was set aside; Note gives the rejection.

### Documents

One row per layer of the chain below the briefs. A layer the project
does not have gets no row.

| Column | Read from |
|---|---|
| File | the document's file name |
| Version | the document's header |
| Status | the document's header |
| Date | the newest content record of the document's history; a state record (a mining, a work state, a closing) does not move it |

### Renders

One row per render file.

| Column | Read from |
|---|---|
| Render | the render's path |
| Audience | the audience of the render's recipe |
| Recipe | the render's own provenance front-matter (a translation cites the primary render) |
| Inputs | the provenance front-matter |
| Generated | the provenance front-matter |

The documentation index has a row of its own, read from its
front-matter:

- Render: `docs/README.md`, the documentation index.
- Audience: the three readers of the documentation.
- Recipe: `none: derived by scripts/docs-index.py`.
- Inputs: the map and the intent's version.
- Generated: the index's own generation date.

### Published

One row per designed file, from its companion `published/<recipe>.md`.

| Column | Read from |
|---|---|
| File | the companion |
| Recipe | the companion |
| From render | the companion |
| Model | the companion |
| Published | the companion |
| State | computed |

State words:

- `current`: the render's generated date is the one the companion
  names.
- `stale`: the render is newer, or missing.

### Work

One row per work product.

| Column | Read from |
|---|---|
| File | the specification's header |
| Specification | the specification's header |
| Inputs | the newest state record of the product's history |
| Made | the same record |
| State | the same record |

Until a state record exists, Inputs and Made are `—` and State is
`stale`.

State words:

- `current`
- `stale`
- `by hand`

### Sources

Registration only: one row per entry of `sources/00-INDEX.md`. What a
source is and is for stays in the index.

| Column | Read from |
|---|---|
| File | the index entry |
| Date | the entry's Date field |
| Date origin | the entry's Date field |
| Form | the entry's Form field |

### Dependencies

Registration only. A dependency is a citation of another project's
documents, a library's or any other's, found in the chain, the indexes,
the recipes, the work and the research. There is one row per cited
directory. No version is kept, because the owner maintains the other
project's documents.

| Column | Read from |
|---|---|
| Path | the cited directory |
| Library | the cited project's slug |
| Used by | the citing files |
| Note | the archive row of the same path, else `—` |

### Research

Registration only: one row per note in `research/`, or per bundle of
one research, read by its head `00-plan.md`. What a note answers stays
in `research/00-INDEX.md`.

| Column | Read from |
|---|---|
| File | the note, or the bundle's directory |
| Date | the note's front-matter |
| Derived from | the note's front-matter |

### Findings

The findings of the critic and of the checks, in one sequence.

| Column | Read from |
|---|---|
| ID | the finding's heading in a report in `reviews/` |
| Severity | the heading |
| Category | the heading; a check's category is `conformance` |
| State | see below |
| Source review | the first report that names the finding |
| Resolution | see below |

A finding is born by its report, with State `open`. State and
Resolution then come from the newest of these:

- a `closed` record with the finding as its subject: `resolved`, with
  the record's reason;
- a decision's Verdict line: `rejected`, `parked` or `obsolete`, with
  the decision's ID;
- a later report that names the finding as reopened under Known as:
  `open` again.

The word `overruled` in an older record reads as `rejected`.

### Challenges

| Column | Read from |
|---|---|
| ID | the challenge's heading in a report in `challenges/` |
| State | see below |
| Headline | the heading, with the severity in brackets |
| Source review | the report |
| Resolution | see below |

A challenge is born by its report, with State `open`. State and
Resolution then come from the newest of these:

- a `closed` record: `accepted`, with the record's reason;
- a decision's Verdict line: `rejected`, `parked` or `obsolete`, with
  the decision's ID.

## Waiting on principal

This section lists what waits on the principal, one line per matter.
A line cites its matter and never copies it. Free text without an ID
has no place here.

The lines stand in this order:

1. The open threads. Those something waits on come first, then the
   rest by priority. Each line gives its priority and what waits on it
   in brackets, the thread's first sentence and its last dated
   paragraph.
2. The TBCs a document is not finished with. The unowned and the
   blocking come first:
   - one written `owner: unassigned`, marked `no owner`;
   - one whose brackets say `blocker: yes`, whoever owns it, marked
     `blocks`;
   - then one written `owner: principal`.
   Each line gives the TBC's first sentence. A TBC with another owner
   that blocks nothing has no line.
3. The open findings of a critic and the open challenges.
4. Under Parked, the parked findings and challenges, each with its
   decision.

Where nothing waits, the section says so in one line.

## Reports

This section holds what the merged files cannot say. It stands only
when there is something to report:

- an ID defined twice;
- a closed thread touched by a later commit;
- a THR cited with neither a thread file nor a closed record.

A file the script could not parse is not a row here: it is an
`unparsed:` line of the header.

## See also

- [See where a project stands](../use/see-where-a-project-stands.md): reading the ledger through `/ledger`.
- [The ledger, made from the records](../about/the-ledger.md): why the ledger is made from the records.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
