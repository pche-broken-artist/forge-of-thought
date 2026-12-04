---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 5ed433ceac409404
inputs:
  - CLAUDE.md#Versioning & status
  - templates/history.md
  - projects/forge/10-intent.md#POS.0300
  - projects/forge/10-intent.md#POS.0310
  - projects/forge/10-intent.md#POS.0710
  - projects/forge/10-intent.md#POS.1570
  - projects/forge/10-intent.md#POS.1630
  - projects/forge/10-intent.md#POS.0730
  - projects/forge/10-intent.md#POS.1510
  - projects/forge/10-intent.md#REJ.0110
---

# Versioning and history

A version number in the forge says whether a document has been signed
off, and a document's history is a log kept in a file beside it. This
page explains what the numbers mean, what a major is, why a header
holds so little, and where and how the history of a document is
written and read. It is for anyone who uses the forge, extends it or
weighs it. The exact fields and the shape of a record are on the
reference pages linked below.

## What it is

The principal is the person whose thinking is forged: he supplies the
ideas and the decisions and has the final word on all content. Every
versioned document carries a number in one house scheme. Integers
denote signed-off versions:

- `0.1`, `0.2`, ...: drafts before the first approval.
- `1.0`: approved.
- `1.1`, `1.2`, ...: changes made after approval, not yet approved
  themselves.
- `2.0`: the next approved version, which takes in all changes since
  `1.0`.

```
0.1 -> 0.2 -> 0.3 -> 1.0 -> 1.1 -> 1.2 -> 2.0 -> 2.1
draft  draft  draft  approved  changes   approved  changes
```

The status in the header must agree with the number. The status words
are `draft`, `approved` and `superseded`. An integer version is
`approved`, and anything else is not. The reason for this agreement
rule is not recorded beyond the scheme itself.

A recipe is the one exception. A recipe is the versioned file that
says how a render is made (see
[Renders and recipes](renders-and-recipes.md)). It carries a version
and no status. It stays at `0.x` unless the principal names an
integer. When he names `1.0` or `2.0`, the recipe takes it and the
count goes on from there: `2.1`, `2.2`. Claude never proposes such an
integer. On a recipe the number is the principal's own mark and not
an approval, and nothing guards or reads it.

Every versioned document keeps its history in an append-only companion
file, `<file>.history.md`, beside it. That holds without exception:
every artefact of the chain, every recipe and every work specification
alike. The body of the document is its current state. The companion is
the record of how it got there.

## How it works

### The header

A header carries nothing that changes with a round. A round is one
working conversation over a document, written once at its end. What
stays in a header is what does not change with the work:

- `project`: the project the document belongs to.
- `title` and `author`: on a brief.
- `directory`: on an index.
- `version` and `status`: these change with a version, never with an
  operation.

The date of a document and its last change are not in the header.
Whatever reads them computes them from the history. `/history` does
so, and so does the ledger (the state table of a project, built from
its documents whenever it is read).

### The history log

The history is a log. One record is one change and one line. Records
are appended at the end of the file and never rewritten, so the order
of the file is the order of the changes. A version may hold several
records, several for the same item too.

A record holds these fields, in this order:

- the date;
- the version;
- the author: the one who decided the change, by the handle the
  installation gives its principal, never the one who typed it;
- the subject: an ID, several IDs where the whole line holds for each,
  or a place without an ID such as a section or the file;
- the kind: `created`, `changed`, `closed`, `removed` or `approved`;
- the reason: left out on `created`, because the wording is in the
  document;
- `Action:`, only where the record has one: what the reader must do
  after the change;
- `Was:`, only where wording left an item or a place: word for word
  the part of the wording that ceased to hold, always last.

The kinds mean this:

- `created`: an item or a document is born.
- `changed`: its wording or its state changes.
- `closed`: a thread or an open question is settled.
- `removed`: an item leaves the document, and its ID is never used
  again.
- `approved`: the document as a whole is approved, such as a brief or
  a major.

At the birth of a document it gets one record of the file and one
record naming every item born with it. The full shape of a record is
on [History companion](../reference/history-companion.md).

### Records of state

Some records change no wording and only note a state. Such a record
of state carries the current version and does not raise it. The
records of state are these:

- the mining of a brief: how far it has been taken into the intent;
- a finding or a challenge closed: what settled it;
- a thread closed;
- the state of a work product: made from which inputs, stale after
  its specification was written, or kept by hand on the principal's
  word.

So a round that only closes findings after a check and changes no
content is not a version. A record of state still marks a render
stale, as every raise of a version does.

### Writing a record

A record is written in the same step as the change it records. It is
appended at the end of its file through a script,
`scripts/forge-record.py`, and never by an edit (see
[Scripts](../reference/scripts.md)). Before a write, Claude reflects
back what is about to be written. That reflection shows both the new
wording of every item touched and the records the history will
receive, `Was` included.

### Reading a history

Before Claude proposes a change to an item, it reads the item's
history through `/history <ID>` (see
[Read the history of an item](../use/read-the-history-of-an-item.md)).
A script gathers what the project holds of that one item:

- its wording today;
- every record whose subject it is;
- the records of other items that mention it;
- the rows of the archive that mention it;
- every other place in the project that cites it.

Claude adds a few sentences of its own on top, marked as such. The
history is searched this way and never loaded whole.

A history written before the log took its present shape is kept as it
stands, immutable, as an archive beside the log. Nothing in it is
converted. The history of an item is a search of both.

### What a major is

A major is an integer version, the approval of a document as a whole.
A major of the forge's own intent closes a set of features the
principal names. Before its tag it passes more than a minor does:

- every check of conformance;
- both critic lenses;
- one challenge;
- the findings of these settled, or deferred by the principal's word;
- a walk through the parked items whose condition has come, so that a
  parking expires by a word and never by silence.

The principal's word closes the major. Where its tag is proposed is
described on [Release a version](../use/release-a-version.md).

The test of a major says what that word attests. It attests that the
documents conform to the conventions and to each other, and that the
thinking has been challenged. It attests nothing of how the model
behaves on them. Until the forge has a test of behaviour, behaviour
is verified by the author's own use.

A major approves the intent as the record of what the principal holds
at that date. The package it names is finished and goes out. What is
open stays open in its thread, and a position marked for a later pass
stays marked. The approval says what is done, not that nothing is
left.

### What the log feeds

The log is the single primary source of what changed. The commit
messages that `/save` and `/release` draft are derived from its
records by a mechanism. So are the release notes: one section per
release, derived from the records since the previous release. What
the reader must do is never derived. It is written with the change,
in the record's `Action` field, and the release notes carry it word
for word. At a major, the minors since the previous major are folded
into it, which is the scheme's own reading of a major: the next
approved version, taking in all changes since.

## Why

- **Integers mean approval, not scope.** A scheme where the first
  number meant a change of scope was rejected. A change of scope is a
  reason for re-approval anyway, so the number marks approval.
- **A recipe stays `0.x`.** Approval has a meaning only where someone
  receives the document, and a recipe is received by nobody. It is a
  tool, iterated continuously, not a record of thinking.
- **The header holds nothing that changes with a round.** A header
  field written at every operation would be the certain conflict of
  every pair of rounds in every artefact, whatever the rounds were
  about. Computing the date from the history means no field asks for a
  write at every round.
- **The way to an item lives in its record, not in the item.** Why an
  item changed, what was said, trials, measurements and the research
  that turned it go into its record. The item says what holds now.
- **The end of the file is found by a script.** A record placed by an
  editor that can put a line anywhere breaks the order the log is read
  by.
- **The author field is there from the first record.** A log is never
  rewritten, and a field it lacks cannot be added to what was already
  written.
- **One log feeds everything.** Because the log is the single primary,
  the commit messages and the release notes are derivations of it and
  never a second account. A reader of the release notes wants to see
  plainly what was added, changed and removed.
- **A history is searched by a command.** The history of an item is
  scattered over the log, the archive and the records of other items.
  Reading a whole log is not allowed, so the search was done by hand
  and differently every time. What is deterministic belongs to a
  script, and the judgement is what remains for the model.
- **A record of state does not raise the version.** The reason given
  is its effect: a round that only closes findings and changes no
  content is not a version. No further reason is recorded.

## A worked example

A generic history of a document `10-intent.md` in a project with the
placeholder slug `<slug>`, the principal's handle `JDo`:

```
- 2026-03-02 | 0.1 | JDo | 10-intent.md | created
- 2026-03-02 | 0.1 | JDo | REQ.0010, REQ.0020 | created
- 2026-03-09 | 0.2 | JDo | REQ.0020 | changed | narrowed to the first site after the pilot | Was: every site
- 2026-03-09 | 0.2 | JDo | FND.0030 | closed | resolved by the new wording of REQ.0020
- 2026-03-16 | 1.0 | JDo | 10-intent.md | approved
```

The first two lines are the birth of the document: one record of the
file, one naming every item born with it. The third is a change: the
reason, then `Was` with the wording that ceased to hold. The fourth is
a record of state: it closes a finding and carries the current
version, `0.2`, without raising it. The fifth approves the document as
a whole, and its version becomes the integer `1.0`. The header of
`10-intent.md` now says `version: 1.0` and `status: approved`. It
carries no date: the date of the last change is read from this log.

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

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
