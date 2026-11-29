---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 018ad9d18edf4fca
inputs:
  - projects/forge/10-intent.md#POS.2040
  - projects/forge/10-intent.md#POS.1620
  - projects/forge/10-intent.md#REJ.0560
  - projects/forge/40-solution-design.md#SOL.0980
  - templates/ledger.md#Waiting on principal
  - templates/brd.md
  - templates/solution-design.md
  - templates/user-stories.md
  - templates/assignment.md
  - templates/work.md
---

# Open questions

An open question is an item with an ID and an owner that says what a
document does not yet know. This page is for whoever meets one in a
document, adds a layer (one kind of document of the chain) that will
hold some, or judges how the forge treats what is not yet decided. It
says how the item is written, what its mark of blocking is for and
which questions wait on the principal, the person whose thinking is
forged.

## What it is

Wherever a document of the chain or a work specification holds an open
question, it is written one way: as a TBC item with its owner. A work
specification is the file beside an output made with work of its own,
which holds the way and the why. The questions of a user story are such
items too. TBC is the prefix of the ID, as
[ID scheme](../reference/id-scheme.md) lists it. The other terms of the
forge are in the [Glossary](../reference/glossary.md).

## How it works

A question is one list item. It holds, in this order:

- the ID, its number the project's next free one
- the owner in brackets
- the question

### The mark of blocking

Some layers have a definition (the file that says what the layer is and
how it is found) that names what an open question can keep the document
from. In those layers the brackets carry one mark after the owner:
`blocker: yes` or `blocker: no`. The mark is the same in every such
layer. Only what it keeps from differs:

| Layer | A blocking question keeps it from |
|---|---|
| [The BRD](the-brd.md) | estimation |
| [The solution design](the-solution-design.md) | realisation |
| [The user stories](the-user-stories.md) | delivery |

What done means for a layer stays in its definition. The mark says only
whether this question stands in the way.

The assignment and the work specification carry the owner alone. Their
definitions name nothing an open question could keep them from.

### What would close it

What would close a question is said where that is more than its owner's
answer. This is so in the solution design and the work specification,
where the question ends with `Closed by: <what>.`.

### Which questions wait on the principal

The ledger is the overview of a project's state, made from its
documents when it is read. It holds a list of what waits on the
principal, which [The ledger, made from the records](the-ledger.md)
describes. The list is made by a rule. An open question stands in it
in one of three cases:

- It has no owner: it is written `owner: unassigned`.
- It blocks: it is written `blocker: yes`, whoever is named as owner.
- Its answer is the principal's own: it is written `owner: principal`.

The questions without an owner and the blocking ones come first. The
line of such a question gives its first sentence, and in brackets says
why it stands there: `no owner` or `blocks`.

A question that has another owner and blocks nothing stays in its
document. The document is complete with it.

A document written before the mark may be brought to it by a step of
the migration, described in
[Migrate a project](../use/migrate-a-project.md).

## Why

**One mark for every layer that has one.** A mark worded per layer made
the rule of the list, the ledger's template and the script that makes
the ledger name every layer's wording. Each new layer would have added
its own. The one mark has a cost: the line in the ledger says that a
question blocks, and no longer what it blocks.

**The mark stands in the brackets.** The owner is already read from
there when the ledger is made.

**Not the same fields everywhere.** One set of fields in every layer was
rejected: the owner, what would close the question and the mark of
blocking. A field nothing reads is filled without meaning. This shows
in two ways:

- In an assignment, a BRD and a story a question is closed by its
  owner's answer. A field for what would close it would repeat the owner
  on every item.
- In the assignment and the work specification nothing could be kept
  back by an open question. The mark would be filled there without
  meaning.

**A blocking question waits whoever owns it.** The list says what a
document still lacks, never who owes it. The one who completes a
document is the one who writes it.

## A worked example

Take one question about a retention period, as it would stand in three
layers. The question is made up, and `NNNN` stands for the number.

In a BRD, the question has an owner, and the thing cannot be estimated
until it is answered:

```
- **TBC.NNNN** (owner: records manager; blocker: yes) How long is a
  closed request kept?
```

It stands in the list of what waits on the principal, because it blocks.

In a solution design, the same question carries the same mark. It also
says what would close it, since an answer alone is not enough:

```
- **TBC.NNNN** (owner: records manager; blocker: no) How long is a
  closed request kept? Closed by: the retention schedule naming the
  period.
```

It has an owner and blocks nothing, so it stays in the design, which is
complete with it.

In an assignment, the item has the owner and the question, and no mark:

```
- **TBC.NNNN** (owner: recipients) How long is a closed request kept?
```

The recipients decide and report back. The question is part of what they
are assigned.

## See also

- [The ledger, made from the records](the-ledger.md): the list of what
  waits on the principal, made by rule.
- [The BRD](the-brd.md): the BRD, whose open questions may block
  estimation.
- [The user stories](the-user-stories.md): the stories, whose questions
  stand inside their story.
- [The solution design](the-solution-design.md): the design, whose open
  questions say what would close them.
- [Migrate a project](../use/migrate-a-project.md): the step that brings
  a document written before to the one mark.
- [ID scheme](../reference/id-scheme.md): the prefix TBC and where its
  items live.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
