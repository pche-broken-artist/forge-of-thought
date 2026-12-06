---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 1ddc23b30cc77a63
inputs:
  - CLAUDE.md#Versioning & status
  - templates/history.md
  - projects/forge/10-intent.md#POS.0300
  - projects/forge/10-intent.md#POS.0310
  - projects/forge/10-intent.md#POS.1100
  - projects/forge/10-intent.md#POS.0710
  - projects/forge/10-intent.md#POS.1570
  - projects/forge/10-intent.md#POS.1630
  - projects/forge/10-intent.md#POS.0730
  - projects/forge/10-intent.md#POS.1510
  - projects/forge/10-intent.md#REJ.0110
---

# Versioning and history

A version number in the forge says whether a document has been signed
off, and its history says how it came to be what it is. This page
explains what the numbers mean, what a major is, why a release is
tagged, and where the history of a document lives and why it lives
there. It is for anyone who uses the forge, extends it or weighs it.
The exact fields and the scheme are listed in
[Versioning and front-matter](../reference/versioning-and-front-matter.md).

## What it is

Every versioned document carries a version number and, beside it, a
history. The number says where the document stands. The history says
every change that brought it there.

The scheme follows one rule: integers denote signed-off versions.

- `0.1, 0.2, …`: drafts before the first approval.
- `1.0`: approved.
- `1.1, 1.2, …`: changes made after approval, not yet approved
  themselves.
- `2.0`: the next approved version, which takes in every change since
  `1.0`.

The approval is the principal's. The principal is the person whose
thinking is being forged and who has the final word on its content.

The history is a companion file beside the document,
`<file>.history.md`. It holds one record per change, and every
versioned document has one: every document of the chain, every recipe
and every work specification alike.

## How it works

### The number and the status

A document's header carries `version` and `status`. The status is one
of `draft`, `approved` and `superseded`. The status must agree with
the number: an integer version is `approved`, and any other version is
not. The reason for this agreement is not recorded beyond the rule
that an integer means a signed-off version.

The header carries nothing that changes with an operation. Beside
`version` and `status` it holds only what does not change with the
work, such as the project, a brief's title and author, or an index's
directory. The date of a document and its last change are not in the
header. Whatever reads them computes them from the history: the
`/history` command, or the ledger (the overview of every project's
state, built from the documents whenever it is read).

### The recipe: a version without approval

A recipe is the versioned file from which a render is generated; see
[Renders and recipes](renders-and-recipes.md). A recipe carries a
version and no status. It stays at `0.x` while it is iterated. When
the principal names an integer, such as `1.0` or `2.0`, the recipe
takes it and the count goes on from there (`2.1`, `2.2`). Claude never
proposes such an integer. On a recipe the number is the principal's
own mark and not an approval: nothing guards it and nothing reads it.

### The tag of a release

Every release is tagged `v<intent version>`, a major as much as any
other. The intent is the trunk document of a project's chain, and the
release number is its version. The name of the tag is fixed, and it
tells what the release was:

- A version with a zero after the dot, such as `v2.0`, is a released
  major.
- Any other version, such as `v2.3`, is a release between majors.
- A tag of any other name is a snapshot.

Where the release proposes its tag is shown in
[Release a version](../use/release-a-version.md).

### A major of the forge's own intent

The forge develops itself in a project of its own, and the intent of
that project has majors like any other document. Such a major closes a
set of features the principal names. Before its tag it passes more
than a release between majors does:

- every check;
- both critic lenses;
- one challenge;
- the findings of all of them settled or deferred by the principal's
  word;
- a walk through the parked items whose condition has come.

The principal's word closes the major. The major approves the intent
as the record of what the principal holds at that date. The package
it names is finished and goes out. What is open stays open, and the
approval says what is done, not that nothing is left.

The test of a major attests two things. The documents conform to the
conventions and to each other. The thinking has been challenged. It
attests nothing of how the model behaves on the documents.

### The history companion

The history is a log. One record is one change and one line. Records
are appended at the end of the file and never rewritten, so the order
of the file is the order of the changes. A version may hold several
records, several for the same item too.

A record carries, in this order:

- the date;
- the version;
- the author (the one who decided the change, by the handle the
  instance gives its principal, never the one who typed it);
- the subject (an item's ID, several IDs, or a place without an ID
  such as a section or the file);
- the kind: `created`, `changed`, `closed`, `removed` or `approved`;
- the reason, left out on `created`;
- `Action:`, where the record has one (what the reader of the release
  notes must do after the change);
- `Was:`, where the record has one, always last (word for word the
  wording that ceased to hold).

The record's shape in full, and the archive of a history written
before the log, are in [History companion](../reference/history-companion.md).

A record of state only carries the current version and does not raise
it. Such a record says that something happened to the state of a
document and not to its content:

- the mining of a brief;
- a finding or a challenge closed;
- a thread closed;
- the state of a work product.

### How a record is written

A record is written in the same step as the change it records. It is
appended at the end of its file through a script,
`scripts/forge-record.py`, and never by an edit; the script is listed
in [Scripts](../reference/scripts.md). Before a write, Claude restates
what is to be written so that the principal can confirm it. This
reflection shows the new wording of every item touched together with
the records the history will receive, `Was` included.

### How a history is read

The history of one item is read through one command, `/history <ID>`;
see [Read the history of an item](../use/read-the-history-of-an-item.md).
A script gathers the item's wording today and every record, row of the
archive and place in the project that names it. Claude reads an item's
history this way before it proposes a change to that item. A history
is searched, never loaded whole.

## Why

**Integers for approval.** A scheme in which the first number meant a
change of scope was rejected. A change of scope is a reason for
approval again anyway, so the integer marks the approval.

**A recipe stays without approval.** Approval has a meaning only where
someone receives the document. A recipe is received by nobody.

**Nothing in the header changes with an operation.** A header field
written at every operation would be the certain conflict of every pair
of rounds in every document, whatever the rounds were about. Computed
from the history, the date and the last change ask for no write at
every round.

**Every release has a tag.** Every release can then be found by its
tag. The comparison with the release before and the release on GitHub
hang on it. The tag has a fixed name so that the checks and the
release notes can rely on it.

**A parked item is walked before a major.** A parking then expires by
the principal's word and never by silence.

**A record of state raises no version.** A round that only closes
findings after a check and changes no content is then not a version.

**The history lives beside the item, not in it.** The way to an item
(why it changed, what was said, trials, measurements, which research
turned it) goes into its record. The body is the current state; the
companion is the record.

**One log is the source.** The log is the single primary. The commit
messages that `/save` and `/release` draft and the release notes are
derived from its records by a mechanism. One thing is never derived:
what the reader must do. It is written with the change in the
`Action` field, and the release notes carry it word for word.

**A record is appended by a script.** The end of an append-only file
is found by a mechanism and never by hand. A record placed by an
editor that can put a line anywhere breaks the order the file is read
by.

**The author field is there from the first record.** A log is never
rewritten. A field it lacks cannot be added to what was written.

**A history is searched by a command.** The history of an item is
scattered over the log, the archive and the records of other items.
Reading a whole log is forbidden. Without the command the search was
done by hand and differently every time. What is deterministic belongs
to a script, and the judgement is what remains for the model.

## A worked example

A generic history, made from the template, after a few rounds on an
intent with a requirement `REQ.0040`:

```
- YYYY-MM-DD | 0.1 | <author> | 10-intent.md | created
- YYYY-MM-DD | 0.1 | <author> | REQ.0010, REQ.0020, REQ.0040 | created
- YYYY-MM-DD | 0.2 | <author> | REQ.0040 | changed | the recipients asked for a target they can measure | Action: update the measure in your plan | Was: Response times should improve.
- YYYY-MM-DD | 0.2 | <author> | FND.0030 | closed | resolved by the new wording of REQ.0040
- YYYY-MM-DD | 1.0 | <author> | 10-intent.md | approved
```

The first two records are the birth of the document: one of the file
and one naming every item born with it. The third is a change. It
gives the reason, what the reader must do, and the wording that ceased
to hold. The fourth is a record of state only. It closes a finding
and keeps the current version `0.2`. The last approves the document
as a whole, and the number becomes the integer `1.0`.

## See also

- [Versioning and front-matter](../reference/versioning-and-front-matter.md):
  the fields and the scheme, exactly.
- [History companion](../reference/history-companion.md): the record's
  shape, and the archive of a history written before the log.
- [Read the history of an item](../use/read-the-history-of-an-item.md):
  reading one item's history by command.
- [Release a version](../use/release-a-version.md): where the tag of a
  major is proposed.
- [Renders and recipes](renders-and-recipes.md): the recipe, the one
  versioned kind that is never approved.
- [Scripts](../reference/scripts.md): the script that appends a record
  or a decision at the end of its file.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
