---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: f1a08ef6d8bf8479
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

A version number in the forge says whether a document has been
signed off, and a document's history is a log kept in a file beside
it. This page explains what the numbers mean, what a major is, where
the history lives and why it is kept that way. It is for anyone who
uses the forge, extends it or evaluates it. The exact fields and the
scheme are listed in
[Versioning and front-matter](../reference/versioning-and-front-matter.md).

## What it is

Every versioned document carries a version number in its header.
An integer means a signed-off version.
The person who signs off is the principal (the person whose
thinking is being forged, and the final authority on its content).

The numbers run in this order:

- `0.1, 0.2, …`: drafts before the first approval.
- `1.0`: approved.
- `1.1, 1.2, …`: changes made after the approval, not yet approved
  themselves.
- `2.0`: the next approved version, which takes in all changes
  since `1.0`.

```
0.1 -> 0.2 -> 0.3 -> 1.0 -> 1.1 -> 1.2 -> 2.0 -> 2.1 ...
                     approved             approved
```

Beside the version, a header carries a `status`: `draft`,
`approved` or `superseded`.
The status must agree with the number.
An integer version is `approved`, and any other version is not.

Every versioned document also has a history.
The history is a companion file, `<file>.history.md`, beside the
document.
The body of the document is its current state.
The companion is the record of how it got there.
This holds for every versioned document without exception: every
artefact of the chain, every recipe and every work specification.
The shape of one record, and the archive of a history written
before the log, are listed in
[History companion](../reference/history-companion.md).

## How it works

### What a header carries

A header carries nothing that changes with an operation.
It carries what does not change with the work:

- `project`
- `title` and `author` (on a brief)
- `directory` (on an index)
- `version` and `status`, which change with a version but never
  with an operation.

The date of a document and its last change are not in the header.
Whatever reads them computes them from the history: the `/history`
command and the ledger (the file that holds the state of a project,
built from the documents whenever it is read).

### The recipe: versioned, never approved

A recipe (the versioned file from which a render is generated, see
[Renders and recipes](renders-and-recipes.md)) carries a version
and no status.
It stays at `0.x`.
The principal may name an integer, such as `1.0` or `2.0`.
The recipe then takes that number, and the count goes on from it:
`2.1`, `2.2`.
Claude never proposes such a number.
The number is the principal's own mark and nothing more.
It is not an approval, and nothing guards or reads it.

### Releases and their tags

Every release is tagged `v<intent version>`.
A major is tagged the same way as any other release.
The tag tells what kind of release it is:

- A version with a zero after the dot is a released major, such as
  `v2.0`.
- Any other version is a release between majors, such as `v2.3`.
- A tag of another name is a snapshot.

Where the tag of a release is proposed is described in
[Release a version](../use/release-a-version.md).

### A major of the forge's own intent

The forge develops itself as a project of its own, and the intent
of that project has majors like any other document.
Such a major closes a set of features the principal names.
Before its tag it passes more than a release between majors does:

- every check;
- both critic lenses;
- one challenge;
- the findings of all of them settled, or deferred by the
  principal's word;
- a walk through the parked items whose condition has come.

The principal's word closes the major.
The major approves the intent as the record of what the principal
holds at that date.
The package it names is finished and goes out.
What is open stays open in its thread.
The approval says what is done, not that nothing is left.

The test of a major attests two things:

- the documents conform to the conventions and to each other;
- the thinking has been challenged.

It attests nothing of how the model behaves on those documents.

### The history as a log

The history is a log.
One record is one change and one line.
Records are appended at the end of the file and are never
rewritten.
So the order of the file is the order of the changes.
A version may hold several records, even of the same item.

A record names:

- the date;
- the version;
- the author, that is the one who decided the change, by the handle
  the instance gives its principal, never the one who typed it;
- the subject, that is an item's ID or, where the change touches
  something without an ID, a section heading or the file name;
- the kind: `created`, `changed`, `closed`, `removed` or `approved`;
- the reason (left out on `created`, because the wording is in the
  document);
- `Action`, where the record has one: what a user must do after the
  change;
- `Was`, where wording leaves an item or a place: word for word the
  wording that ceased to hold.

Some records record state only.
Examples are the mining of a brief, a finding or a challenge
closed, a thread closed, and the state of a work product.
A record of state only carries the current version and does not
raise it.

### How a record is written

A record is written in the same step as the change it records.
It is appended at the end of its file through a script,
`scripts/forge-record.py`, and never by an edit.
That script is listed in [Scripts](../reference/scripts.md).
Before a write, the reflection (Claude's restatement of what is
about to be written) shows the new wording of every item touched
together with the records the history will receive, `Was`
included.

### How a history is read

The history of one item is read through the `/history` command,
described in
[Read the history of an item](../use/read-the-history-of-an-item.md).
A script gathers everything the project holds of that item and
prints it for that one item.
A history is searched this way and never loaded whole.
Claude reads an item's history this way before it proposes a change
to the item.

## Why

- **Integers mean approval.** The forge follows the group BRD
  convention, in which integers denote signed-off versions. An
  earlier scheme, in which the first number meant a change of
  scope, was rejected. A change of scope is a reason for
  re-approval anyway.
- **Status agrees with the number.** The reason is not recorded.
- **A recipe stays 0.x.** Approval has a meaning only where someone
  receives the document. A recipe is received by nobody, and it is
  iterated continuously.
- **Nothing in the header changes with an operation.** A header
  field written at every operation would be the certain conflict of
  every pair of rounds in every artefact, whatever the rounds were
  about. So no field asks for a write at every round.
- **Every release is tagged.** Every release can then be found by
  its tag. The comparison with the release before and the release
  on GitHub hang on it. Because the tag has a fixed name, the checks
  and the release notes can rely on it.
- **A record of state raises no version.** A round that only closes
  findings after a check and changes no content is then not a
  version.
- **The way to an item lives in its record, not in the item.** Why
  an item changed, what was said, trials, measurements and the
  research that turned it go into the record. The item says what
  holds.
- **The log is the single primary.** The commit messages drafted at
  a save and a release, and the release notes, are derived from the
  records. What a reader must do is never derived: it is written
  with the change, in the record's `Action`, and the release notes
  carry it word for word.
- **A record is appended by a script, never by an edit.** An editor
  can place a line anywhere. A line placed out of order breaks the
  order the log is read by.
- **A history is searched, never loaded whole.** The history of an
  item is scattered over the log, the archive and the records of
  other items. A search by hand was done differently every time.
  What is deterministic belongs to a script, and the judgement is
  what remains for the model.

## A worked example

A generic history companion of an intent, after a few rounds:

```
- 2026-03-02 | 0.1 | JDo | 10-intent.md | created
- 2026-03-02 | 0.1 | JDo | REQ.0010, REQ.0020 | created
- 2026-03-09 | 0.2 | JDo | REQ.0020 | changed | the pilot now covers two sites, not one | Was: The pilot runs at one site.
- 2026-03-09 | 0.2 | JDo | FND.0030 | closed | resolved: REQ.0020 names the sites
- 2026-03-16 | 1.0 | JDo | 10-intent.md | approved
```

Read from the top:

- The first two lines record the birth of the document: one record
  of the file and one naming every item born with it.
- The third line raises the version to `0.2`. It gives the reason
  and, under `Was`, the wording that ceased to hold.
- The fourth line closes a finding. It is a record of state only,
  so it carries the current version, `0.2`, and does not raise it.
- The last line approves the document as a whole. Its version is an
  integer, so its status is `approved`.

## See also

- [Versioning and front-matter](../reference/versioning-and-front-matter.md):
  the fields and the scheme, exactly.
- [History companion](../reference/history-companion.md): the
  record's shape, and the archive of a history written before the
  log.
- [Read the history of an item](../use/read-the-history-of-an-item.md):
  reading one item's history by command.
- [Release a version](../use/release-a-version.md): where the tag of
  a major is proposed.
- [Renders and recipes](renders-and-recipes.md): the recipe, the one
  versioned kind that is never approved.
- [Scripts](../reference/scripts.md): the script that appends a
  record or a decision at the end of its file.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
