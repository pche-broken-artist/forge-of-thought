---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 711fbcabc7fb6548
inputs:
  - CLAUDE.md#Ledger
  - templates/ledger.md
  - templates/history.md
  - scripts/forge-ledger.py
  - projects/forge/10-intent.md#POS.1600
  - projects/forge/10-intent.md#POS.1610
  - projects/forge/10-intent.md#POS.1620
  - projects/forge/10-intent.md#POS.1630
  - projects/forge/10-intent.md#POS.1640
  - projects/forge/10-intent.md#POS.1650
---

# The ledger, made from the records

The ledger is the one file that says where a project stands: its
briefs, documents, renders, published files, work products, sources,
research, dependencies, findings, challenges and what waits on the
principal (the person whose thinking the project forges). This page
explains what the ledger is, where the state it shows really lives
and why it is made afresh each time it is read. It is for anyone who
uses the forge, extends it or weighs it up.

## What it is

The ledger (`ledger.md` in a project) is the single source of truth
for a project's state. It is made at read time by a script,
`scripts/forge-ledger.py`, from the project's documents. It is never
kept in git: the script writes it as an ignored file.

Nobody writes a row of the ledger. Every command that changes state
makes the ledger afresh by the script. An unfinished conversation is
not saved into the ledger either. It is saved into its thread (one
matter of the project set aside to be taken up later).

The ledger holds these tables, each described by its template
(`templates/ledger.md`):

- Briefs: each brief with its version, status and how far the intent
  has absorbed it.
- Documents: each layer of the chain below the briefs, with its
  version, status and date.
- Renders: each render with its audience, recipe, inputs and the day
  it was generated.
- Published: each designed file, and whether it is current or stale
  against its render.
- Work: each work product, and whether it is current, stale or kept
  by hand.
- Sources: each registered source with its date and form.
- Dependencies: the documents of other projects that this project
  cites.
- Research: each research note or bundle with its date.
- Findings: the findings of the critic and of the checks, with their
  state.
- Challenges: the challenges, with their state.
- Waiting on principal: what needs the principal's answer.
- Reports: what the merged files cannot say by themselves.

The header carries the project's slug and the day the ledger was
made. A project of the kind `library` keeps only Renders, Sources,
Dependencies, Research and Waiting on principal. Its Findings table
returns with a check's first finding. The exact columns and state
words are on [Ledger](../reference/ledger.md). The kinds of document
the ledger is made from are explained on
[Documents and records](documents-and-records.md).

## How it works

### The script reads the documents

The script reads the project file, the headers of the artefacts, the
histories, the decisions, the index of the sources, the research
notes, the reviews and challenges, the provenance of the renders, the
companions of the published files, the work specifications and the
threads. It builds the ledger in the shape of the template and keeps
the template's comments.

```mermaid
flowchart LR
  H[histories] --> S[forge-ledger.py]
  D[decisions] --> S
  A[artefact headers] --> S
  I[source index] --> S
  P[published companions] --> S
  R[reviews and challenges] --> S
  T[threads] --> S
  S --> L[ledger.md, not in git]
```

The script does not write `ledger.md` where that file is kept by hand
or tracked by git. There it prints the ledger to the screen, or to the
file its `--out` option names, instead.

### The state lives where it belongs

The body of a document says its content. The state of a document that
its body does not say lives in records and fields where it belongs,
never in a header field:

- The mining of a brief (how far the intent has absorbed it) is a
  record in the intent's history, with the brief's file as subject.
- A finding or a challenge settled is a `closed` record in the history
  of the artefact whose version settled it. Where no version settled
  it, the record stands in the intent's history.
- A finding or a challenge rejected, parked or made obsolete is the
  verdict line of the principal's decision, never a record of a
  history.
- A work product's state is a record in its specification's history.
- A source's date and form are fields of its entry in the index of the
  sources.
- A published file's provenance is in its companion file.

A history is the append-only companion `<file>.history.md` beside a
versioned document, one record per change. A record of state only
carries the current version of its document and does not raise it.
So a round that only closes findings after a check, and changes no
content, is not a new version. A state record does not move the date
of a document either: that date comes from the newest record of a
change to the content. A state record does mark a render stale, as
every raise of a version does.

### Waiting on principal is a rule

What waits on the principal is not a list anyone keeps. The script
fills it by a rule, one line per matter, citing and never copying:

- The open threads, those something waits on first, then by priority.
  A thread's line is its first sentence and its last dated paragraph.
- The open questions a document is not finished with. These are the
  questions whose answer is the principal's own, the ones without an
  owner and the ones the document marks as blocking, whoever owns
  them. A question that has an owner and blocks nothing stays in its
  document, which is complete with it. How such a question is written
  is on [Open questions](open-questions.md).
- The open findings of a critic and the open challenges, which wait
  for the principal's verdict.
- Under a heading of its own, Parked, the parked findings and
  challenges with their decision.

The open findings of a check are not on the list. Claude mends them in
a walkthrough (one item at a time, each closed by the principal's
verdict). Free text without an ID has no place on the list.

### Reports and unreadable files

The Reports section says what the merged files cannot say by
themselves. It stands only when there is something to report. The
template lists what it reports:

- An ID defined twice.
- A closed thread touched by a commit later than the one that closed
  it.
- A thread cited somewhere in the project with neither a thread file
  nor a `closed` record.

A file the script cannot read does not break the run. It is named in
the header as a line `unparsed: <file>:<line>`, and its row drops. The
script still ends with success, and a save still commits and pushes.

### The archive of a migrated project

A project that kept its ledger by hand before its migration keeps that
ledger as `ledger.archive.md`, an immutable archive. Its rows of
Briefs, Work, Findings and Challenges are read for every item that has
no record of the new shape. A newer record overrides the archive. The
reason the archive is kept immutable is not recorded. The migration
itself is on [Upgrades and migration](upgrades-and-migration.md).

### The state on the remote

Because the ledger is not in git, it is not on the remote. Where the
state is wanted there, a release on the main line writes
`renders/state.md` from the script's output. That file is a tracked
render like the README, made only on the main line. Committing the
ledger itself at a release is not done, because nothing is added to
git by force.

How the ledger is read, through the state map and `/ledger`, is on
[See where a project stands](../use/see-where-a-project-stands.md).

## Why

The ledger is made at read time because it was the one file present
at every collision of two people or two windows on one project. Every
operation wrote it. Made at read time, it stops being a thing to
merge, and merge requests on the server stop conflicting on it. The
price is that the ledger is not on the remote, which the state render
answers. More on this is on
[Working together on one project](working-together.md).

What waits on the principal is a rule because a hand-kept list of it
differed from any rule in both directions. The list says what a
document still lacks, never who owes it. The reason is that the one
who completes a document is the one who writes it.

The parked findings and challenges stand under a heading of their own
because no script can judge whether the event a parking waits for has
come.

An unreadable file is named rather than allowed to stop the run
because checks inform and do not block. The save is what keeps work
from being lost.

## A worked example

A finding of the critic is settled by version 0.3 of an artefact. In
the same step as the change, a `closed` record is appended to that
artefact's history:

```
- YYYY-MM-DD | 0.3 | <author> | FND.0010 | closed | <what fixed it>
```

The record carries the version 0.3 that the artefact already has, and
it does not raise it. The next time the ledger is made, the script
finds the record and the Findings table shows:

| ID | Severity | Category | State | Source review | Resolution |
|---|---|---|---|---|---|
| FND.0010 | <severity> | <category> | resolved | <the report that first named it> | <what fixed it> |

Severity and category come from the heading of the finding in its
report. The state `resolved` and the resolution come from the
`closed` record. The finding also leaves the list of what waits on the
principal, because it is no longer open. Had the principal rejected
it instead, the verdict line of his decision would give the state
`rejected`.

## See also

- [Ledger](../reference/ledger.md): the tables, their columns and the
  state words, exactly.
- [See where a project stands](../use/see-where-a-project-stands.md):
  the map and `/ledger`, which read it.
- [Open questions](open-questions.md): how an open question is
  written and which of them wait on the principal.
- [Documents and records](documents-and-records.md): the kinds of
  document the ledger is made from.
- [Upgrades and migration](upgrades-and-migration.md): the migration
  that turned a hand-kept ledger into an archive.
- [Working together on one project](working-together.md): why the
  ledger never conflicts when two people work on one project.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
