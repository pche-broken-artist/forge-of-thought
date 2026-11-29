---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 26cae1369ad186e3
inputs:
  - templates/ledger.md
  - CLAUDE.md#Ledger
  - scripts/forge-ledger.py
---

# Ledger

The ledger is the file `ledger.md` of a project: one place that says
what state every document, render, finding and open matter of the
project is in. This page lists its header, its tables, where each
column is read from and the words its states use. It is for the user
who reads a ledger and for the extender who needs to know where a
value comes from.

The ledger is made at read time from the project's documents and the
records beside them (a record is a line of a history, a decisions
file or a thread that says what changed and why). Nobody writes a
row by hand. It is never kept in git.

## How it is made

Run the script with the project's slug or with the path of the
project's directory:

```
python scripts/forge-ledger.py <slug>
python scripts/forge-ledger.py <path-of-the-project-directory>
python scripts/forge-ledger.py <slug> --out tmp/<slug>-ledger.md
```

- Without `--out` the script writes `ledger.md` into the project.
- With `--out PATH` it writes there instead, a dry run, and the
  project's own `ledger.md` is not touched.
- On a project still in the shape before the migration, or where
  `ledger.md` is tracked by git, the script prints the ledger and
  does not write it.
- A file the script cannot parse never stops it. The exit code stays
  0 and the file is named in the header.

Every command that changes state makes the ledger again by this
script. The command that shows it is described in
[See where a project stands](../use/see-where-a-project-stands.md);
the reasons for making it this way are in
[The ledger, made from the records](../about/the-ledger.md).

## The header

| Line | Holds | Read from |
|---|---|---|
| `project` | the project's slug | the project file |
| `updated` | the day the ledger was made | the day of the run |
| `kind` | `thought` or `library` | the project file, echoed |
| `language` | the project's language | the project file, echoed |
| `shape` | present only for a project before the migration | the hand-kept ledger, read as the archive |
| `unparsed: <file>:<line> (<what>)` | one line per file the script could not parse | the run |

## The tables

A project of kind `thought` keeps every table below. Each table
keeps the columns named here, in this order.

| Table | Columns |
|---|---|
| Briefs | File, Version, Status, Mined, Note |
| Documents | File, Version, Status, Date |
| Renders | Render, Audience, Recipe, Inputs, Generated |
| Published | File, Recipe, From render, Model, Published, State |
| Work | File, Specification, Inputs, Made, State |
| Sources | File, Date, Date origin, Form |
| Dependencies | Path, Library, Used by, Note |
| Research | File, Date, Derived from |
| Findings | ID, Severity, Category, State, Source review, Resolution |
| Challenges | ID, State, Headline, Source review, Resolution |

### Briefs

One row per brief (`00-brief.md` and each `00-brief-<name>.md`).

| Column | Read from |
|---|---|
| File | the brief's file name |
| Version, Status | the brief's header |
| Mined | the newest mining record of the intent's history; `pending` until one exists |
| Note | the same record; `—` until one exists |

Mined holds one of these words:

- `pending`: nothing of the brief is absorbed yet.
- `partial`: part is absorbed; Note says what remains.
- `mined`: the intent has absorbed it.
- `dropped`: it is not taken up; Note names the rejected direction.

### Documents

One row per layer of the chain below the briefs. A layer the project
does not have gets no row.

| Column | Read from |
|---|---|
| File | the layer's file name |
| Version, Status | the layer's header |
| Date | the newest content record of the layer's history; a state record does not move it |

### Renders

One row per render file.

| Column | Read from |
|---|---|
| Render | the render's path |
| Audience | the recipe the render names |
| Recipe, Inputs, Generated | the render's own provenance front-matter; a translation cites the primary render |

The documentation index has a row of its own, read from its own
front-matter. Its Recipe is `none: derived by scripts/docs-index.py`
and its Inputs are the documentation map and the intent's version.

### Published

One row per designed file, from its companion
`published/<recipe>.md`.

| Column | Read from |
|---|---|
| File, Recipe, From render, Model, Published | the companion |
| State | compared with the render's generated date |

State holds one of these words:

- `current`: the render's generated date is the one the companion
  names.
- `stale`: the render is newer, or missing.

### Work

One row per work product.

| Column | Read from |
|---|---|
| File, Specification | the specification's header |
| Inputs, Made, State | the newest state record of the specification's history |

State holds one of these words:

- `current`: the file matches its specification and inputs.
- `stale`: it does not; also the state while no record exists, with
  `—` in the other columns.
- `by hand`: the file was changed by hand.

### Sources

Registration only: one row per entry of `sources/00-INDEX.md`. What
a source is and is for stays in the index.

| Column | Read from |
|---|---|
| File | the entry's heading |
| Date, Date origin | the entry's Date field |
| Form | the entry's Form field |

### Dependencies

Registration only: one row per cited directory of another project,
a library's or any other's. The citations are found in the chain,
the indexes, the recipes, the work and the research. No version is
kept, because the owner of the other project maintains its documents.

| Column | Read from |
|---|---|
| Path | the cited directory |
| Library | the cited project's slug |
| Used by | the citing files |
| Note | the archive, where it has one |

### Research

Registration only: one row per note in `research/`, or one per
bundle of one research. A bundle is read by its head `00-plan.md`;
a bundle without one gets a row that says so. What a note answers
stays in `research/00-INDEX.md`.

| Column | Read from |
|---|---|
| File | the note, or the bundle's directory |
| Date, Derived from | the front-matter of the note, or of the bundle's head |

### Findings

The findings of the critic and of the checks, in one sequence.

| Column | Read from |
|---|---|
| ID, Severity, Category | the finding's heading in its report; the category of a check's finding is `conformance` |
| Source review | the first report that names the finding |
| State, Resolution | the newest of the sources listed below |

A finding is `open` when its report is filed. State and Resolution
then come from the newest of these:

- A `closed` record with the finding as its subject: State
  `resolved`, Resolution the record's reason.
- A decision's verdict line: State `rejected`, `parked` or
  `obsolete`, Resolution the decision.
- A later report that names the finding as reopened under Known as:
  State `open` again.

An older record that says `overruled` reads as `rejected`.

### Challenges

| Column | Read from |
|---|---|
| ID, Headline | the challenge's heading in its report, the severity in brackets after the headline |
| Source review | the report in `challenges/` |
| State, Resolution | the newest of the sources listed below |

A challenge is `open` when its report is filed. State and Resolution
then come from the newest of these:

- A `closed` record: State `accepted`, Resolution the record's
  reason.
- A decision's verdict line: State `rejected`, `parked` or
  `obsolete`, Resolution the decision.

## Waiting on principal

One line per matter that waits on the principal, the person whose
thinking is forged. A line cites its matter and never copies it. The
section holds, in this order:

1. The open threads. Those something waits on come first, then the
   rest by priority, by number within a priority. Each line gives the
   thread's priority and what waits on it in brackets, then its first
   sentence and its last dated paragraph.
2. The open questions (the TBCs) a document is not finished with.
   The unowned and the blocking come first: one written
   `owner: unassigned`, or one whose brackets say `blocker: yes`
   whoever owns it. Each of these carries `no owner` or `blocks` in
   brackets. Then come the ones written `owner: principal`. Each is
   given by its first sentence. A question with another owner that
   blocks nothing has no line.
3. The open findings of a critic and the open challenges.
4. Under the heading Parked, with their decision, the parked
   findings and challenges.

Free text without an ID has no place in this section. Where nothing
waits, the section says so in one line.

## Reports

What the merged files cannot say alone. The section stands only when
there is something to report. It has three reports:

- An ID defined twice, with the files that define it.
- A closed thread touched by a later commit.
- A thread cited by its ID with neither a thread file nor a closed
  record.

A file the script could not parse is not a row here. It is an
`unparsed:` line of the header.

## What a library keeps

A project of kind `library` keeps these tables only: Renders,
Sources, Dependencies, Research and Waiting on principal. The
Findings table returns with a check's first finding.

## The archive

`ledger.archive.md` is the hand-kept ledger as it stood at the
migration, and it is immutable. Its Briefs, Work, Findings and
Challenges rows are read for every item that has no record of the
new shape. A newer record overrides the archive.

## See also

- [See where a project stands](../use/see-where-a-project-stands.md): reading the ledger through `/ledger`.
- [The ledger, made from the records](../about/the-ledger.md): why the ledger is made from the records.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
