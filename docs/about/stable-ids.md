---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: b21e6e1c985a94e9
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

A stable ID is the address every item of a forge document carries: a
prefix and a number that the item keeps for good. This page explains
why the numbers are never changed and what happens in the one case
where they are: two items that ended up with the same number. It is
for anyone who uses the forge, extends it or weighs it. The prefixes
themselves and the numbering rules in short stand on the
[ID scheme](../reference/id-scheme.md) page.

## What it is

Every item has an ID of the form `PREFIX.NNNN`.

- The prefix has two or three letters, such as `REQ` or `US`.
- The number has four digits as long as it fits, such as `REQ.0010`.
- A fifth digit is added only beyond 9999, such as `REQ.10000`.
- No zero is ever added to an ID that already exists.

Items are numbered in tens (`REQ.0010`, `REQ.0020`). Each new group of
items starts at the next hundred (`REQ.0100`, `REQ.0110`). Where a
group runs out of room, the next free number anywhere is taken. A
group is a plain heading: it has no ID, no metadata and no lifecycle,
and the depth is at most two levels. An item may move from one group
to another without changing its ID.

IDs are global and stable. Once given, an ID is never renumbered, with
the one exception described below. Every sorting of IDs is numeric,
by prefix and then by number, so that `REQ.10000` sorts after
`REQ.9990` and not before it.

Within one project the IDs form one sequence. A number is taken at
the moment the item is written. There are no blocks of numbers set
aside for an author or a branch.

## How it works

### The one exception: a number taken twice

Two items of one project can end up with the same number. It does not
matter how they came to it: a merge of two branches, an edit by hand,
or documents that were made apart from each other. After a merge is
where it usually shows up; the
[Settle a conflict](../use/settle-a-conflict.md) page covers that
moment. Every such clash is settled the same way.

1. The ledger script reports the clash. The ledger is the file that
   holds the state of a project, rebuilt from the documents each time
   it is read. The script writes nothing.
2. The older item keeps its number. The older is the one whose
   `created` record is the earlier. At a merge, the item of the branch
   merged second is the younger. Where the histories do not decide,
   the principal (the person whose thinking is being forged) says
   which is which.
3. The younger item takes a new number. At a merge, that is the next
   free number of the merged state.
4. A `changed` record is written for it. Its reason names the clash,
   and its `Was` gives the old number.
5. Every citation of the younger item is corrected to the new number.
   A thread (a matter set aside to be taken up later) has its file
   renamed with it.

The renumbering is a write into the documents. Claude does it with
the principal, in a walkthrough (a list of items worked one per
message, each settled by the principal's verdict). Claude never does
it alone.

### A clashing finding or challenge

A finding (the result of a reviewer) or a challenge also carries an
ID, and two of them can clash too. Reports, records and decisions are
otherwise never edited once made. Here alone they are, and only in
the places where the ledger reads the state of the item:

- the heading of every report that names it;
- the subject of its `closed` record;
- the ID of its Verdict line, and of a line that settles several
  items, only its ID.

Nothing but the number changes. The same `changed` record, with `Was`,
says that it did.

## Why

**Why items with IDs at all.** An item with a stable ID can be cited,
reviewed, traced into the layer below and changed one at a time.
Prose cannot be pointed at.

**Why never renumbered.** Every citation, record and report points at
an item by its ID. Because of that, a number that moved would leave
them pointing at the wrong item or at none.

**Why a clashing finding is renumbered inside its reports.** The
ledger finds the state of a finding or a challenge by its number
alone. A `closed` record or a Verdict left under the old number would
therefore settle the other item, which may still be open. A record
that only restated the matter could not give that other item its
state back.

**Why detection and not blocks of numbers.** A clash happens a few
times a year on a project of one or two people. Detecting it and
settling it with the remedy that already exists costs nothing.
Blocks of IDs per author and an allocation of numbers across the
local branches were considered and rejected: they would have cost
the most code of the whole plan.

**Why a fifth digit.** A prefix has 99 hundreds. Because items are
numbered in tens and every new group takes a new hundred, a prefix
can outgrow four digits through use alone. Widening only the numbers
that need it costs nothing for the IDs already given.

**Why two letters beside three.** Some prefixes of an existing
requirements standard have two letters (`BR`, `UC`), and `US` for the
user stories joined them.

**Why a fact, a position and a thread have prefixes of their own.**

- A fact is what is the case, stated by the principal on his word or
  by a source cited to its file. A position is what the principal
  holds or wants. Without a prefix of its own, a fact would have
  passed for a position.
- A thread carries its origin: the principal's word, a document, or
  Claude's own synthesis. That way a hypothesis of Claude's stays
  visibly Claude's until the principal takes it up. Why the thread
  needs a prefix of its own for this, beyond carrying its origin, is
  not recorded.

**Directions that were rejected.**

- Single-letter and hyphenated IDs such as `R-001` or `P-01` were
  replaced by the dotted `PREFIX.NNNN`. The reason recorded is
  alignment with an existing requirements standard.
- Workstreams as entities of their own, with their own IDs and
  lifecycle, were rejected as structure for its own sake. Plain
  heading groups with stable global IDs achieve the same at lower
  cost.
- Blocks of IDs and an allocation of numbers over branches were
  rejected in favour of detection, for the reason given above.

## A worked example

A project `example-project` has requirements up to `REQ.0040`. Two
people work on two branches. Each adds one requirement, and each
takes the next number, `REQ.0050`. Branch `a` is merged first, branch
`b` second.

```
branch a:  REQ.0050  Export the report as a file.
branch b:  REQ.0050  Notify the owner on change.
```

After the merge, the ledger script reports that `REQ.0050` is taken
twice and writes nothing. In a walkthrough with the principal, Claude
proposes the settlement:

- The item of branch `a` was merged first, so it keeps `REQ.0050`.
- The item of branch `b` takes the next free number of the merged
  state, `REQ.0060`.
- A `changed` record for `REQ.0060` names the clash, with `Was`
  `REQ.0050`.
- Every place that cited the second item as `REQ.0050` now cites
  `REQ.0060`.

```
REQ.0050  Export the report as a file.
REQ.0060  Notify the owner on change.
```

The principal accepts, and the change is written. Had the clash been
between two findings, the same number would also have been corrected
in the heading of each report that names the younger one, in the
subject of its `closed` record and in its Verdict line.

## See also

- [ID scheme](../reference/id-scheme.md): the prefix table and the
  numbering rules.
- [Settle a conflict](../use/settle-a-conflict.md): where a number
  taken twice usually shows up, after a merge.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
