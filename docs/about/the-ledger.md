---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: ab15079e50df7a6a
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

The ledger is the one file that shows where a project stands, and
nobody keeps it: a script makes it from the project's other documents
whenever it is read. This page explains what the ledger is, where the
state it shows really lives and why it is made this way. It is for
anyone who uses the forge, extends it or weighs it. The tables, their
columns and the state words, exactly, are on the page
[Ledger](../reference/ledger.md).

## What it is

The ledger (`ledger.md` in the project's folder) is the single source
of truth for the state of a project. The state is everything below,
each in a table or a section of its own:

- Briefs: each brief, its version and how far the intent has taken it
  in.
- Documents: each layer of the chain, its version, status and date.
- Renders: each render and what it was generated from.
- Published: each designed file and whether it is still current.
- Work: each work product and whether it is current, stale or made by
  hand.
- Sources: each registered source, its date and its form.
- Dependencies: the documents of another project the project cites.
- Research: each research note and what it was derived from.
- Findings: the findings of the critic and of the checks, and their
  state.
- Challenges: the challenges and their state.
- Waiting on principal: what waits on the principal (the person
  whose thinking is being forged; see the
  [Glossary](../reference/glossary.md)).
- Reports: what the merged files cannot say by themselves.

A project of the kind `library` keeps only Renders, Sources,
Dependencies, Research and Waiting on principal.

The ledger is made at read time and is never kept in git. The command
`python scripts/forge-ledger.py <slug>` builds it from the documents
and writes it as a file git ignores. Nobody writes a row of it. Every
command that changes the state of a project makes the ledger afresh
by the same script. The kinds of document it is made from are
described on the page
[Documents and records](documents-and-records.md). The forge's map
and the command `/ledger` read it, as the page
[See where a project stands](../use/see-where-a-project-stands.md)
shows.

## How it works

### Where the state really lives

What only a hand-kept ledger once knew now lives in a record or a
field, in the document the state belongs to. A record is one line
appended to the history of a versioned document (its companion file
`<file>.history.md`). The script reads these places:

- The mining of a brief (how far the intent has absorbed it) is a
  record in the intent's history, with the brief's file as its
  subject.
- A finding or a challenge that is settled is a `closed` record in
  the history of the artefact whose version settled it. Where no
  version settled it, the record stands in the intent's history.
- A finding or a challenge that is rejected, parked or obsolete is the
  Verdict line of the principal's decision, never a record of a
  history.
- The state of a work product is a record in the history of its
  specification: current when it was made, stale when the
  specification was written after the making, by hand on the
  principal's word.
- The date and the form of a source are fields of its entry in the
  index of the sources.
- The provenance of a published file is its companion in
  `published/`.
- The version, status and date of a document come from its own header
  and the newest record of its history.

A record of state only carries the current version and does not raise
it. A mining, a work product's state, a finding closed and a thread
closed are such records. So a round that only closes findings and
changes no content is not a new version. A record of state still
marks a render stale, as every raise of a version does. The date of a
document in the ledger moves only with a record of content, never
with a record of state.

```mermaid
flowchart LR
  H["histories<br>(records)"] --> S["forge-ledger.py"]
  D["decisions<br>(Verdict lines)"] --> S
  I["index of the sources"] --> S
  P["published companions"] --> S
  R["reviews and challenges"] --> S
  A["headers of the documents"] --> S
  S --> L["ledger.md<br>(made at read time,<br>never in git)"]
```

### What waits on the principal

Waiting on principal is a rule the script applies, not a list anyone
keeps. These matters stand in it, one line each, cited and never
copied:

- The open threads (a thread is one matter of a project set aside to
  be taken up later). Those that something waits on come first, then
  the rest by priority. Each line gives the thread's first sentence
  and its last dated paragraph.
- The open questions a document is not finished with, where the
  answer is the principal's own, where the question has no owner, or
  where its document marks it as blocking, whoever owns it. How such a
  question is written is on the page
  [Open questions](open-questions.md).
- The open findings of a critic and the open challenges, which wait
  for his verdict.
- Under a heading of their own, the parked findings and challenges,
  each with its decision.

A question that has an owner and blocks nothing has no line. It stays
in its document, which is complete with it. The open findings of a
check have no line either. Claude mends them in a walkthrough (a
conversation that takes one item per message to the principal's
verdict). Free text without an ID has no place in this section.

### The Reports section

The Reports section says what the merged files cannot say by
themselves. It stands only when the script has found one of these:

- an ID defined twice;
- a closed thread touched by a commit later than the one that closed
  it;
- a thread cited somewhere in the project that has neither a file nor
  a `closed` record.

A file the script cannot parse does not break the run. It is named in
a line `unparsed: <file>:<line>` in the ledger's header, and its row
drops. The script ends without an error.

### The archive of a migrated project

A project that kept its ledger by hand before it was migrated keeps
that ledger as `ledger.archive.md`: the hand-kept ledger as it stood
at the migration, immutable. The script reads it for every item that
has no record of the new shape, and a newer record overrides it. A
project not yet migrated is read whole from its hand-kept ledger, and
the script writes nothing into it. The migration itself is on the
page [Upgrades and migration](upgrades-and-migration.md).

### The state on the remote

The ledger is not in git, so it is not on the remote. Where the state
is wanted there, a release writes `renders/state.md` from the
script's output. It is a tracked render, like the README.

## Why

The ledger is made at read time because it was the one file present
at every collision of two people, or of two windows, on one project.
Every operation wrote it, so every collision met it. Made at read
time, it stops being a thing to merge, and merge requests stop
conflicting on it. The page
[Working together on one project](working-together.md) says what this
means for two people on one project.

The price is that the ledger is not on the remote. A release pays it
by writing the state as a render. Committing the ledger only at a
release was rejected. The reason is that nothing is added to git by
force.

Waiting on principal is a rule because the hand-kept list differed
from any rule in both directions. The rule says what a document still
lacks, never who owes it. The reason is that the one who completes a
document is the one who writes it.

A file the script cannot parse is reported rather than stopping the
work. The reason is that checks inform, and a save is what must not
lose work.

Why the archive of a migrated project is kept immutable: the reason
is not recorded.

## A worked example

A finding of the critic, `FND.NNNN`, is born open by its report in
`reviews/`. The principal fixes the document, and the new version
settles the finding. In the same step, a record of state is appended
to the history of that document:

```
- YYYY-MM-DD | 0.3 | <author> | FND.NNNN | closed | the scope now names who decides
```

The record carries the current version, 0.3, and does not raise it.
The next time the ledger is made, the finding's row in the table
Findings reads:

| ID | Severity | Category | State | Source review | Resolution |
|---|---|---|---|---|---|
| FND.NNNN | `<severity>` | `<category>` | resolved | `<the first report that names it>` | the scope now names who decides |

Nobody wrote the row. Had the principal rejected the finding instead,
the row would read `rejected`, taken from the Verdict line of his
decision.

## See also

- [Ledger](../reference/ledger.md): the tables, their columns and the
  state words, exactly.
- [See where a project stands](../use/see-where-a-project-stands.md):
  the map and `/ledger`, which read it.
- [Open questions](open-questions.md): how an open question is written
  and which of them wait on the principal.
- [Documents and records](documents-and-records.md): the kinds of
  document the ledger is made from.
- [Upgrades and migration](upgrades-and-migration.md): the migration
  that turned a hand-kept ledger into an archive.
- [Working together on one project](working-together.md): why the
  ledger never conflicts when two people work on one project.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
