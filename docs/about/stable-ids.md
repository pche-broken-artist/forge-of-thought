---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 2f239226a8c3c45f
inputs:
  - CLAUDE.md#ID scheme
  - CLAUDE.md#Versioning & status
  - projects/forge/10-intent.md#POS.0200
  - projects/forge/10-intent.md#POS.0220
  - projects/forge/10-intent.md#POS.0230
  - projects/forge/10-intent.md#POS.1790
  - projects/forge/10-intent.md#REJ.0020
  - projects/forge/10-intent.md#REJ.0100
---

# Stable IDs

A stable ID is the address every item of a document carries, such as
`REQ.0140`, which is given once and never changed. This page explains
why items carry such IDs, how they are numbered, and what happens in
the one case where an ID does change: two items that ended up with
the same number. It is written for anyone who uses the forge, extends
it or evaluates it.

## What it is

Every item carries an ID of the form `PREFIX.NNNN`.

- The prefix has two or three letters and says what kind of item it
  is.
- The number has four digits as long as it fits. A fifth digit is
  taken only beyond 9999, as in `POS.10000`.
- No zero is ever added to an existing ID.

IDs are global and stable. An item keeps its ID for its whole life,
and it is never renumbered. An item may move from one group to
another without its ID changing. Groups are plain headings with no
IDs, no metadata and no lifecycle, at most two levels deep.

The prefixes, each with what it means and where its items live, and
the numbering rules in full are listed in
[ID scheme](../reference/id-scheme.md). Every term used here has its
line in the [Glossary](../reference/glossary.md).

## How it works

### Numbering

Items are numbered in tens: `REQ.0010`, `REQ.0020`. Each new group
starts at the next hundred: `REQ.0100`, `REQ.0110`. When a group
overflows, the item takes the next free number anywhere. Every
sorting of IDs is numeric, first by prefix and then by number.

IDs form one sequence per project. A number is taken at the moment
the item is written. There are no blocks of numbers reserved per
author, and nothing reads the other branches to find a free number.

### When two items share one number

Two items can end up with the same number in one project. This can
happen in several ways:

- a merge of two branches, where each branch took the same next
  number;
- an edit by hand;
- documents that were born apart and later brought together.

However the clash came about, it is settled the same way.

1. The ledger script finds the clash and reports it. The ledger is
   the file that holds the state of a project, built from the
   documents each time it is read. The script writes nothing to fix
   the clash.
2. The older item keeps its number. The older one is the item whose
   `created` record is the earlier. At a merge, the item from the
   branch merged second takes the next free number of the merged
   state. Where the histories do not decide, the principal decides.
   The principal is the person whose thinking is being forged, and
   the final authority on all content.
3. The younger item takes a new number. A `changed` record is
   written into its history. The record's reason names the clash,
   and its `Was` holds the old number.
4. Every citation of the younger item is corrected to the new
   number. For a thread (an open line of thought in the intent), its
   file is renamed with it.

The renumbering is a write into the documents. Claude does it
together with the principal, in a walkthrough (a list of decisions
worked one item per message, each settled by the principal's
verdict). Claude never renumbers alone.

### When the clash is a finding or a challenge

A finding (the result of a reviewer) or a challenge lives in an
immutable report. Reports, records and decisions are otherwise never
edited. A finding or a challenge that clashes is the one exception.
It is renumbered everywhere the ledger reads its state:

- in the heading of every report that names it;
- in the subject of its `closed` record;
- in the ID of its Verdict line (the line that records the
  principal's decision on it). Where one Verdict line settles several
  items, only the clashing ID changes.

Nothing but the number changes. The same `changed` record says so,
with the old number as its `Was`.

## Why

### Why structure with stable IDs

An item with a stable ID can be cited, reviewed, traced into the
layer below and changed one at a time. Prose cannot be pointed at.
This is why the forge writes items, even at a very high level of
abstraction, and confines narrative to the purpose and context and
the objective of a document.

Workstreams with their own IDs and lifecycle were considered and
rejected as structure for its own sake. Plain heading groups together
with stable global IDs achieve the same at lower cost.

### Why the prefixes look as they do

Single-letter and hyphenated prefixes, such as `R-001` or `P-01`,
were rejected. They were replaced by the dotted form `PREFIX.NNNN`,
aligned with a company standard for requirements documents. No
universal standard for prefixes exists, so the prefixes are a house
convention.

Two letters are allowed beside three because some layers use
two-letter prefixes: `BR` and `UC` in the business requirements
document, and `US` in the user stories.

### Why a fact, a position and a thread have prefixes of their own

A fact is what is the case, stated by the principal or by a source
cited to its file. A position is what the principal holds or wants.
Without a prefix of its own, a fact would have passed for a position.

A thread carries where it came from: the principal's word, a
document, or Claude's own synthesis. Because of this, a hypothesis
of Claude's stays visibly Claude's until the principal takes it up.
What Claude has worked out is never a fact, because a fact is the
principal's word or a source's.

### Why a fifth digit

A prefix has 99 hundreds. With items in tens and a new group at each
hundred, a prefix can outgrow four digits through use alone. The
widening costs nothing of what is already kept.

### Why one exception to "never renumbered"

The ledger finds the state of an item by its number alone. If two
items share a number, a `closed` record or a Verdict left under that
number would settle the other item too, and that item may still be
open. A record that only restated the matter could not give the
other item its state back. This is why the clashing finding or
challenge is renumbered even inside an immutable report.

### Why detection rather than reserved numbers

A clash happens a few times a year on a project of one or two
people. Detecting it and settling it by the existing remedy costs
nothing. Reserving blocks of IDs, or allocating numbers by reading
over the local branches, is a rejected direction. It would have cost
the most code of the plan.

## A worked example

A project `example-project` has requirements up to `REQ.0130`. Two
contributors work on two branches, and each adds a new requirement
as `REQ.0140`.

1. The branches are merged. A number taken twice usually shows up
   here, after a merge (see
   [Settle a conflict](../use/settle-a-conflict.md)).
2. The ledger script reports that `REQ.0140` is taken twice, and
   writes nothing.
3. In a walkthrough, Claude proposes the settlement to the principal.
   The requirement from the branch merged first keeps `REQ.0140`.
   The one from the branch merged second takes the next free number
   of the merged state, say `REQ.0150`.
4. On the principal's word, Claude writes the change. The moved
   requirement's history gains a `changed` record whose reason names
   the clash, with `REQ.0140` as its `Was`. Every place that cited
   that requirement as `REQ.0140` now cites `REQ.0150`.

If the clashing items had been two findings, the same step would
also change the younger one's number in the heading of each report
naming it, in its `closed` record and in its Verdict line, and
nothing else in those files.

## See also

- [ID scheme](../reference/id-scheme.md): the prefix table and the
  numbering rules.
- [Settle a conflict](../use/settle-a-conflict.md): where a number
  taken twice usually shows up, after a merge.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
