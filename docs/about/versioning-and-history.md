---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: e5cf6791496d2ab8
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

A version number in the forge says whether a document is signed off,
and a document's history is a log kept in a file beside it. This page
explains what the numbers mean, what a major is, why a header carries
no date, and how the history is written and read. It is for anyone
who uses the forge, extends it or weighs it: the principal (the
person whose thinking is forged and who has the final word on every
document), a developer of the engine and an evaluator alike. The
fields and the scheme stated exactly are on
[Versioning and front-matter](../reference/versioning-and-front-matter.md),
and every term of the forge has one line in the
[Glossary](../reference/glossary.md).

## What it is

The forge numbers its versioned documents by one house scheme, in
which integers denote signed-off versions:

- `0.1, 0.2, …`: drafts before the first approval
- `1.0`: approved
- `1.1, 1.2, …`: changes made after approval, not yet approved
  themselves
- `2.0`: the next approved version, incorporating all changes since
  1.0

The status in the header (`draft | approved | superseded`) must agree
with the number. An integer version is `approved`, and anything else
is not.

One versioned kind stands apart: the recipe. A recipe is the file
that says how a render (an output generated for one audience) is made;
it is described on [Renders and recipes](renders-and-recipes.md). A
recipe carries a version and no status. It stays 0.x unless the
principal names an integer, 1.0 or 2.0. From that integer the count
goes on, 2.1, 2.2. Claude never proposes one. On a recipe the integer
means nothing beyond the principal's own mark: it is not an approval,
and nothing guards or reads it.

Every versioned document keeps its history in an append-only
companion file `<file>.history.md` beside it, never in its body. The
body is the current state; the companion is the record. The rule has
no exception: a brief, the intent, an assignment, every later
artefact, a recipe and a work specification each have one. The shape
of a record and of the archive are listed on
[History companion](../reference/history-companion.md).

## How it works

### The header

A header carries nothing that changes with an operation. What stays
in it does not change with the work:

- `project`
- a brief's `title` and `author`
- an index's `directory`
- `version` and `status`, which change with a version and never with
  an operation

The date and the last change of a document are not in the header.
Whatever reads them computes them from the history: the `/history`
command, or the ledger (the overview of a project's state, which a
script builds from the documents whenever it is read). A recipe's date
is computed the same way.

### A major of the forge's own intent

The forge develops itself through its own process, and its own intent
is versioned by the same scheme. A major of that intent closes a set
of features the principal names. Before its tag it passes more than a
minor does:

- every check (the mechanical conformance tests of the conventions)
- both critic lenses (the reviews of a document's quality)
- one challenge (a review of the substance of the thinking)

Their findings are settled or deferred by the principal's word.
Before the tag, the items parked earlier whose condition has come are
walked through one by one. A parking therefore expires by a word and
never by silence. The tag of a major is proposed at a release, as
[Release a version](../use/release-a-version.md) describes.

The principal's word closes the major, and the test says what the
word attests. A major approves the intent as the record of what the
principal holds at that date. The package it names is finished and
goes out. What is open stays open, and a position marked for a later
pass stays marked. The approval says what is done, not that nothing
is left.

The test of a major attests two things:

- the documents conform to the conventions and to each other
- the thinking has been challenged

It attests nothing of how the model behaves on the documents. That
is verified by the author's own use until the forge has a test of it.

### The history log

The history is a log. One record is one change and one line. Records
are appended at the end of the file and never rewritten, so the order
of the file is the order of the changes. A version may hold several
records, of the same item too.

A record carries, in this order:

- the date
- the version
- the author: the one who decided the change, by the handle the
  instance file gives the principal, never the one who typed it
- the subject: an item's ID, several IDs where the line holds for
  each, or a place without an ID (a section heading, or the file
  where the change is of the document as a whole)
- the kind: `created`, `changed`, `closed`, `removed` or `approved`
- the reason, left out on `created` because the wording is in the
  document
- `Action:`, where the record has one: what the reader of the
  document must do after the change
- `Was:`, last: word for word the wording that ceased to hold

Where the instance names no handle for the principal, a write that
would append a record stops before it writes and offers `/setup`. The
handle is never guessed.

A record of state only carries the current version and does not raise
it. Such records are:

- the mining of a brief (how far its content has entered the intent)
- a finding or a challenge closed
- a thread (a matter set aside to be taken up later) closed
- the state of a work product: current, stale, or by hand

The way to an item goes into its record, never into the item. That
way is why it changed, what was said, trials, measurements, and which
research turned it.

A record is written in the same step as the change it records. It is
appended through a script, `scripts/forge-record.py`, never by an
edit; the script is listed on [Scripts](../reference/scripts.md).
Before a write, Claude reflects back what it is about to write. The
reflection shows both the new wording of every item touched and the
records the history will receive, `Was` included.

The log feeds what is derived from it. The commit messages that
`/save` and `/release` draft come from it. The release notes are made
from the records since the previous release. What the reader must do
is never derived: it is written with the change in the `Action` field
and carried into the release notes word for word.

A history written before the log is kept as it stands, immutable, as
an archive beside the log. Nothing in it is converted.

### Reading a history

The history of one item is read through one command, `/history <ID>`.
A script gathers what the project holds of the item:

- its wording today
- every record whose subject it is
- the records of other items that mention it
- the rows of the archive that mention it
- every other place in the project that cites it

Claude adds a few sentences of its own on top, marked as its own.
Before it proposes a change to an item, Claude reads the item's
history this way. How you run it is on
[Read the history of an item](../use/read-the-history-of-an-item.md).

## Why

Integers mean approval because the forge follows the group convention
where integers denote signed-off versions. An earlier scheme, in which
the first number meant a change of scope, was rejected. A change of
scope is a reason for re-approval anyway.

Why the status must agree with the number is not stated beyond the
rule itself: the reason is not recorded.

A recipe is never approved. Approval has a meaning only where someone
receives the document, and a recipe is received by nobody. It is a
tool, iterated continuously, not a record of thinking.

A header carries no date or last change because a field written at
every operation would be the certain conflict of every pair of rounds
in every document, whatever the rounds were about. Computed from the
history, the date asks for no write.

A record of state raises no version. As a result, a round that only
closes findings after a check and changes no content is not a version.

The history lives beside the document and not in it because the way
to an item does not belong in the item. The body stays the current
state.

The end of the log is found by a script and never by hand. An editor
can put a line anywhere, and a record placed in the wrong spot breaks
the order the file is read by.

The author field is there from the first record. A log is never
rewritten, so a field it lacks cannot be added to what was written.

The log is the single primary source. Commit messages and release
notes are derivations from it by mechanism.

A history is searched by `/history`, never loaded whole. The history
of one item is scattered over the log, the archive and the records of
other items. Reading a whole log is not allowed, so the search was
once done by hand and differently every time. What is deterministic
is given to a script, and the judgement is what remains for Claude.

## A worked example

A generic history, with placeholder IDs and a placeholder author. The
document is born at 0.1, a requirement changes at 0.2, and a finding
is closed in the same version without raising it:

```
- 2026-03-02 | 0.1 | <author> | 20-assignment.md | created
- 2026-03-02 | 0.1 | <author> | REQ.0010, REQ.0020 | created
- 2026-03-09 | 0.2 | <author> | REQ.0020 | changed | narrowed to the two pilot sites after the cost estimate | Action: plan the pilot for two sites only | Was: Every site takes part in the pilot.
- 2026-03-09 | 0.2 | <author> | FND.0030 | closed | resolved: REQ.0020 narrowed
```

The first two lines are the records of a birth: one of the file and
one naming every item born with it. The third changes an item and
keeps its old wording in `Was`. The fourth is a record of state: it
carries the current version, 0.2, and raises nothing.

## See also

- [Versioning and front-matter](../reference/versioning-and-front-matter.md): the fields and the scheme, exactly.
- [History companion](../reference/history-companion.md): the record's shape, and the archive of a history written before the log.
- [Read the history of an item](../use/read-the-history-of-an-item.md): reading one item's history by command.
- [Release a version](../use/release-a-version.md): where the tag of a major is proposed.
- [Renders and recipes](renders-and-recipes.md): the recipe, the one versioned kind that is never approved.
- [Scripts](../reference/scripts.md): the script that appends a record or a decision at the end of its file.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
