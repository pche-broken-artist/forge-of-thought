---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: dc58a7c83f89b3e3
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

The ledger is the one file that shows where a project stands: its
briefs, its documents, its outputs and everything that waits on the
principal (the person whose thinking is being forged). This page
explains what the ledger is, where the state it shows really lives
and why it is made fresh each time it is read. It is written for
anyone who uses the forge, extends it or evaluates it.

## What it is

The ledger is `ledger.md` in a project's folder. It is the single
source of truth for the project's state. It shows, in tables of its
own:

- the briefs and how far the intent has absorbed each;
- the documents of the chain, with version, status and date;
- the renders (outputs generated from the chain) and the designed
  files published from them;
- the work products and whether each is current;
- the sources, the research notes and the dependencies on other
  projects' documents;
- the findings of the critic and of the checks, and the challenges;
- what waits on the principal.

The ledger is made at read time. The script
`scripts/forge-ledger.py` builds it from the project's documents
whenever it is wanted. It is never kept in git: the file it writes
is ignored by git.

Nobody writes a row of the ledger. Every command that changes state
makes the ledger afresh by the script. The tables, their columns and
the state words are listed exactly on
[Ledger](../reference/ledger.md). The map and `/ledger`, which read
the ledger, are described on
[See where a project stands](../use/see-where-a-project-stands.md).

## How it works

### Where the state lives

Much of the state is said by the documents themselves. A document's
version and status stand in its header, and the script reads them
from there. The kinds of document it reads are described on
[Documents and records](documents-and-records.md).

The state that a document's body does not say lives in records and
fields, each where it belongs:

- **The mining of a brief:** a record in the intent's history, with
  the brief's file as its subject, saying `pending`, `partial`,
  `mined` or `dropped` and a note.
- **A settled finding or challenge:** a `closed` record in the
  history of the artefact whose version settled it, or of the intent
  where no version did.
- **A finding or challenge rejected, parked or obsolete:** the
  Verdict line of a decision, never a record in a history.
- **A work product's state:** a record in its specification's
  history, saying `current`, `stale` or `by hand`.
- **A source's date and form:** the fields of its entry in the
  sources' index.
- **A published file's provenance:** its companion file, which names
  the render it was made from.

A history is the append-only companion `<file>.history.md` beside a
versioned document: one line per change, never rewritten.

A record of state only carries the current version of its document
and does not raise it. A round that only closes findings and changes
no content is therefore not a new version. A record of state does not
move the date the ledger shows for a document either: that date
comes from the newest record of a change to the content. A record of
state does mark a render made from the document as stale, as every
raise of a version does.

### What waits on the principal

The section "Waiting on principal" is made by a rule, not kept as a
list. It holds:

- the open threads (unfinished conversations of the intent), each by
  its first sentence and its last dated paragraph;
- the open questions a document is not finished with: the one whose
  answer is the principal's own, the one with no owner and the one
  its document marks as blocking, whoever owns it;
- the open findings of a critic and the open challenges, which wait
  for the principal's verdict;
- under a heading of its own, Parked, the parked findings and
  challenges with their decision.

How an open question is written, and which of them wait on the
principal, is described on [Open questions](open-questions.md).

An open question that has an owner and blocks nothing stays in its
document and has no line. The open findings of a check have no line
either. The reason is that Claude mends them in a walkthrough (a
list of items worked through with the principal one at a time).
Parked items stand under their own heading. The reason is that no
script can judge whether the event a parking waits for has come.
Free text without an ID has no place in the section.

### What the script reports

The section "Reports" says what the merged files cannot say by
themselves. It stands only when there is something to report:

- an ID defined twice;
- a closed thread touched by a later commit;
- a thread cited with neither a thread file nor a `closed` record.

A file the script cannot read does not break the run. It is named in
the ledger's header, as a line `unparsed: <file>:<line>`, and its row
drops. `/save` commits and pushes on regardless, since a check
informs and the save is what keeps work from being lost.

### The archive of a migrated project

A project that kept its ledger by hand before it was migrated keeps
that ledger as `ledger.archive.md`. It is immutable: it stands as it
was at the migration. Its rows of briefs, work, findings and
challenges are read for every item that has no record of the new
shape, and a newer record overrides them. The reason the archive is
kept immutable is not recorded. The migration itself is described on
[Upgrades and migration](upgrades-and-migration.md).

### The state on the remote

The ledger is not on the remote, because it is not in git. Where the
state is wanted on the remote, a release on `main` writes
`renders/state.md` from the script's output. That file is a tracked
render, like the README, made only on `main`. Nothing is added to git
by force, so committing the ledger itself at a release is ruled out.

## Why

The ledger used to be written by every operation. It was therefore
the one file present at every collision of two people, or two
windows, working on one project. Made at read time, it stops existing
as a thing to merge, and merge requests on the server stop
conflicting on it. Why this keeps two people's work apart is
described on [Working together on one project](working-together.md).

The price is that the ledger is not on the remote. The state render
written at a release answers that where it is wanted.

"Waiting on principal" is a rule because the hand-kept list differed
from any rule in both directions. The list says what a document still
lacks, never who owes it. The reason is that the one who completes a
document is the one who writes it.

A file that cannot be read is named rather than stopping the run.
The reason is that a check informs and does not block, and the save
must not lose work.

## A worked example

A critic's report has raised a finding, `FND.0010`, against the
intent of a project `<slug>`. The principal settles it in a round
that fixes the intent's wording at version 0.3. That round appends
one record to `10-intent.md.history.md`:

```
- YYYY-MM-DD | 0.3 | <author> | FND.0010 | closed | <what fixed it>
```

The record carries the intent's current version, 0.3, and does not
raise it. The next time the ledger is made, the script finds the
finding in its report, then the `closed` record as the newest word
on it. The Findings table shows:

```
| ID | Severity | Category | State | Source review | Resolution |
|---|---|---|---|---|---|
| FND.0010 | <severity> | <category> | resolved | <the report> | <what fixed it> |
```

Nobody wrote that row. Had the principal parked the finding instead,
the state would come from a decision's Verdict line, and the finding
would stand under Parked in "Waiting on principal".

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
