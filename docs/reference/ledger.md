---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 10418982377159fc
inputs:
  - templates/ledger.md
  - CLAUDE.md#Ledger
  - scripts/forge-ledger.py
---

# Ledger

This page states the shape of the ledger: its header, its tables with their columns, the state words, the report section and where each column is read from. It is for the user who reads a ledger and for the extender who needs to know which record or field feeds which column. The ledger is the single source of truth for the state of a project. The principal is the person whose thinking is being forged.

## How it is made

- The ledger is `ledger.md` in the project's directory.
- It is made at read time by `python scripts/forge-ledger.py <slug>`. The argument may also be the path of a project's directory.
- The option `--out PATH` writes to that file instead.
- It is never kept in git. The script writes `ledger.md` only where the file is out of git's index. Where a ledger is tracked, or kept by hand in a project of the older shape, the script prints to standard output or to the `--out` file and leaves `ledger.md` alone.
- Nobody writes a row. What a document's body does not say is kept in a record, a field of an index entry, a published companion or the Verdict line of a decision.
- Every command that changes state remakes the ledger with the script.
- A conversation left unfinished is saved into a thread, never into the ledger.
- The exit code of the script is 0 in every case.

## The header

- The front-matter carries `project` (the slug) and `updated` (the day the ledger was made).
- The title is `Ledger - <Project>`.
- The kind and the language of the project are read from the project file and echoed under the header.
- A file the script could not parse is a line `unparsed: <file>:<line>` in the header. It is not a row.

## Which tables a project keeps

| Kind of project | Tables |
|---|---|
| thought | every table below |
| library | Renders, Sources, Dependencies, Research and Waiting on principal |

A library's Findings table returns with a check's first finding.

## The tables

### Briefs

One row per brief (`00-brief.md` and `00-brief-<name>.md`).

| Column | Read from |
|---|---|
| File | the brief's file name |
| Version | the brief's header |
| Status | the brief's header |
| Mined | the newest mining record in the history of the intent; `pending` until one exists |
| Note | the same record; `-` until one exists |

State words of Mined:

| Word | Meaning |
|---|---|
| pending | the intent has not absorbed the brief yet |
| partial | partly absorbed; Note says what remains |
| mined | absorbed |
| dropped | not taken up; Note names the rejected direction |

### Documents

One row per layer of the chain below the briefs. A layer the project does not have gets no row.

| Column | Read from |
|---|---|
| File | the layer's file name |
| Version | the header |
| Status | the header |
| Date | the newest content record of the history; a state record does not move it |

### Renders

One row per render file.

| Column | Read from |
|---|---|
| Render | the render file |
| Audience | the render's recipe |
| Recipe | the render's provenance front-matter; a translation cites the primary render |
| Inputs | the provenance front-matter |
| Generated | the provenance front-matter |

The documentation index has a row of its own, read from its own front-matter. Its Recipe is `none: derived by scripts/docs-index.py`. Its Inputs are the documentation map and the version of the intent.

### Published

One row per designed file, from its companion `published/<recipe>.md`.

| Column | Read from |
|---|---|
| File | the companion |
| Recipe | the companion |
| From render | the companion |
| Model | the companion |
| Published | the companion |
| State | compared with the render's generated date |

State words of Published:

| Word | Meaning |
|---|---|
| current | the render's generated date is the one the companion names |
| stale | the render is newer, or missing |

### Work

One row per work product.

| Column | Read from |
|---|---|
| File | the specification's header |
| Specification | the specification's header |
| Inputs | the newest state record of the specification's history |
| Made | the same record |
| State | the same record |

State words of Work: `current`, `stale`, `by hand`. Until a record exists, Inputs and Made are `-` and State is `stale`.

### Sources

Registration only, one row per entry of `sources/00-INDEX.md`. What a source is and is for stays in the index.

| Column | Read from |
|---|---|
| File | the index entry |
| Date | the entry's Date field |
| Date origin | the entry's Date field |
| Form | the entry's Form field |

### Dependencies

Registration only. A dependency is a citation of another project's documents, a library's or any other's. The script finds it in the chain, the indexes, the recipes, the work and the research. There is one row per cited directory. No version is shown, because the owner maintains those documents.

| Column | Read from |
|---|---|
| Path | the cited directory |
| Library | the slug of the cited project |
| Used by | the citing files |
| Note | where the document is used |

### Research

Registration only, one row per note in `research/`, or per bundle of one research, which is read by its head `00-plan.md`. What a note answers stays in `research/00-INDEX.md`.

| Column | Read from |
|---|---|
| File | the note, or the bundle's head |
| Date | the front-matter |
| Derived from | the front-matter |

### Findings

The findings of the critic and of the checks form one sequence. A finding is born by its report in `reviews/`.

| Column | Read from |
|---|---|
| ID | the heading in the report |
| Severity | the heading in the report |
| Category | the heading in the report; the category of a check is `conformance` |
| State | the newest of the sources below; `open` at birth |
| Source review | the first report that names the finding |
| Resolution | the newest of the sources below |

State and Resolution come from the newest of these:

- a `closed` record with the finding as its subject gives `resolved` and the record's reason;
- the Verdict of a decision gives `rejected`, `parked` or `obsolete` and the decision;
- a later report that names the finding as reopened under Known as gives `open again`.

`overruled` in an older record reads as `rejected`.

### Challenges

One sequence, born by the report in `challenges/`.

| Column | Read from |
|---|---|
| ID | the heading in the report |
| State | the newest of the sources below; `open` at birth |
| Headline | the heading, with the severity in brackets |
| Source review | the report |
| Resolution | the newest of the sources below |

State and Resolution come from the newest of these:

- a `closed` record gives `accepted` and the record's reason;
- the Verdict of a decision gives `rejected`, `parked` or `obsolete` and the decision.

## Waiting on principal

One line per matter. A line cites its matter and never copies it. Free text without an ID has no place here. The lines come in this order:

1. The open threads. Those something waits on come first, then the rest by priority. Each line gives the priority and what waits on it in brackets, the thread's first sentence and its last dated paragraph.
2. The TBCs a document is not finished with. The unowned and the blocking come first:
   - one written `owner: unassigned`, with `no owner` in brackets;
   - one whose brackets say `blocker: yes`, whoever owns it, with `blocks` in brackets;
   - one written `owner: principal`, by its first sentence.

   A TBC with another owner that blocks nothing has no line.
3. The open findings of a critic and the open challenges.
4. Under Parked, the parked findings and challenges, each with its decision.

## Reports

What the merged files cannot say, found by the script. The section stands only when there is something to report:

- an ID defined twice;
- a closed thread touched by a later commit;
- a thread cited with neither a thread file nor a closed record.

## The archive

`ledger.archive.md` is the hand-kept ledger as it stood at the migration of a project. It is immutable. Its Briefs, Work, Findings and Challenges rows are read for every item that has no record of the new shape. A newer record overrides the archive row. A project not yet migrated is read whole from its hand-kept ledger as the archive.

## See also

- [See where a project stands](../use/see-where-a-project-stands.md): reading the ledger through `/ledger`.
- [The ledger, made from the records](../about/the-ledger.md): why the ledger is made from the records.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
