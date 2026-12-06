---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 022663c8b8420c62
inputs:
  - CLAUDE.md#ID scheme
  - projects/forge/10-intent.md#POS.0200
  - projects/forge/10-intent.md#POS.0220
  - projects/forge/10-intent.md#POS.0230
  - projects/forge/10-intent.md#POS.1790
  - projects/forge/10-intent.md#REJ.0020
  - projects/forge/10-intent.md#REJ.0100
---

# Stable IDs

A stable ID is the address every item of a document carries, in the
form `PREFIX.NNNN`, given once and never renumbered. This page
explains why the forge numbers items this way and what happens in the
one case where a number changes: two items in one project that ended
up with the same number. It is written for the person who uses the
forge, for the one who extends it and for the one who evaluates it.
The rules themselves, with the table of prefixes, stand on the
[ID scheme](../reference/id-scheme.md) page.

## What it is

An item is one numbered statement of a document, such as a
requirement, a position, a fact, a thread or a finding. Each carries
an ID of the form `PREFIX.NNNN`.

- The prefix has two or three letters and says what kind of item it
  is.
- The number has four digits as long as the number fits. A fifth
  digit is taken only beyond 9999, as in `REQ.10000`.
- No zero is added to an existing ID when the fifth digit arrives.
- Every sorting of IDs is numeric, by prefix and then by number.

Items are numbered in tens (`REQ.0010`, `REQ.0020`). Each new group
starts at the next hundred (`REQ.0100`, `REQ.0110`). When a group
overflows, the item takes the next free number anywhere.

A group is a plain heading. It has no ID, no metadata and no
lifecycle, and the depth is at most two levels. An item may move from
one group to another without its ID changing.

IDs are global and stable: once given, a number is never changed.
There is one exception, described below.

## How it works

### One sequence per project

IDs stay one sequence per project. A number is taken at the moment
the item is written. Nobody reserves a block of numbers in advance,
and nothing reads across branches to find which numbers another
branch has taken.

### When two items share a number

Two items in one project can end up with the same number. This
happens after a merge of two branches, after an edit by hand, or when
documents were made apart from each other. However it came about, the
clash is settled the same way.

1. The ledger script finds the clash and reports it. The ledger is
   the file that holds the state of a project, made from its
   documents each time it is read. The script writes nothing to
   repair the clash.
2. The older item keeps its number. The older is the one whose
   `created` record is the earlier. After a merge, the item of the
   branch merged second is the younger. Where the histories do not
   decide, the principal (the person whose thinking is being forged)
   decides.
3. The younger item takes a new number. After a merge, that is the
   next free number of the merged state.
4. A `changed` record is written in the item's history. Its reason
   names the clash and its `Was` field gives the old number.
5. Every citation of the younger item is corrected to the new number.
   A thread lives in a file of its own, so its file is renamed with
   it.

The renumbering is a write into the documents. Claude does it with
the principal, in a walkthrough (a list of items worked one item per
message, each closed by the principal's verdict). Claude never does it
alone.

### When the clash is a finding or a challenge

A finding (the result of a reviewer's run) or a challenge sits in a
report. Reports, records and decisions are otherwise never edited.
When a finding or a challenge clashes, it is renumbered wherever the
ledger reads its state:

- the heading of every report that names it;
- the subject of its `closed` record;
- the ID on the Verdict line of the decision that settled it;
- on a Verdict line that settles several items, its own ID alone.

Nothing but the number changes. The same `changed` record says so,
with the old number in `Was`. This is the one exception to the rule
that a report, a record and a decision are never edited.

## Why

### Why items with IDs instead of prose

An item with a stable ID can be cited, reviewed, traced into the
layer below and changed one at a time. Prose cannot be pointed at.
This holds even at a very high level of abstraction. Narrative is
kept to the sections of a document that tell its purpose and its
objective.

### Why groups are only headings

Workstreams as entities of their own, with their own IDs and a
lifecycle, were rejected as structure for its own sake. Plain heading
groups together with stable global IDs achieve the same at lower
cost.

### Why the fifth digit

A prefix has 99 hundreds. Because items go in tens and each new
group opens a new hundred, a prefix may outgrow four digits through
ordinary use alone. Widening to a fifth digit only when needed costs
nothing that is already written: no existing ID changes.

### Why two letters beside three

The prefixes of the BRD layer (business requirements) already had two
letters, `BR` and `UC`. The prefix `US` of the user stories joined
them.

### Why the dotted form

Prefixes of a single letter and prefixes joined by a hyphen, such as
`R-001` or `P-01`, were rejected. They were replaced by the dotted
`PREFIX.NNNN`, aligned with the convention the BRD layer follows.

### Why a fact, a position and a thread have prefixes of their own

A fact (prefix `FCT`) is what is the case, stated by the principal on
his word or by a source cited to its file. A position (prefix `POS`)
is what the principal holds or wants. Without a prefix of its own, a
fact would pass for a position. When the principal makes a fact from
a source his own stance, that is a new position.

A thread (prefix `THR`) is a matter set aside to be taken up later,
and it carries its origin: the principal's word, a document by path,
or Claude's own synthesis. This is so that a hypothesis of Claude's
stays visibly Claude's until the principal takes it up. What Claude
has worked out is never a fact, because a fact is the principal's
word or a source's.

### Why a finding is renumbered inside an immutable report

The ledger finds the state of a finding or a challenge by its number
alone. A `closed` record or a Verdict line left under the old number
would therefore settle the other item, which may still be open. A
later record restating the matter could not give that other item its
state back.

### Why detection instead of reserved numbers

On a project of one or two people a clash happens a few times a year.
Detecting it and settling it with the remedy above costs nothing new.
Blocks of IDs and the allocation of numbers over the local branches
were rejected as directions. They would have cost the most code of
the plan they were part of.

## A worked example

A project has a group of requirements numbered `REQ.0100` to
`REQ.0140`. Two people work on branches of their own.

- On the first branch, one adds a requirement as `REQ.0150`.
- On the second branch, the other also adds a requirement as
  `REQ.0150`, with different content.

The first branch is merged, then the second. A number taken twice
usually shows up after such a merge, as described on
[Settle a conflict](../use/settle-a-conflict.md). After the merge the
ledger script reports that `REQ.0150` is taken twice, and changes
nothing.

Claude lays the clash out to the principal in a walkthrough. The item
of the branch merged second is the younger, so it takes the next free
number of the merged state, `REQ.0160`. A `changed` record is written
for it. Its reason names the clash with the other `REQ.0150`, and its
`Was` field gives `REQ.0150`. Every document that cited the second
requirement now cites `REQ.0160`. The first requirement keeps
`REQ.0150` and nothing about it changes.

## See also

- [ID scheme](../reference/id-scheme.md): the prefix table and the
  numbering rules.
- [Settle a conflict](../use/settle-a-conflict.md): where a number
  taken twice usually shows up, after a merge.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
