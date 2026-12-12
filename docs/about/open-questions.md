---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: bd13380b51ddd786
inputs:
  - projects/forge/10-intent.md#POS.2040
  - projects/forge/10-intent.md#POS.1620
  - projects/forge/10-intent.md#REJ.0560
  - projects/forge/40-solution-design.md#SOL.0980
  - templates/ledger.md#Waiting on principal
  - templates/brd.md
  - templates/solution-design.md
  - templates/user-stories.md
  - templates/sad.md
  - .claude/skills/forge/states/sad.md#The shape of an element
  - templates/assignment.md
  - templates/work.md
---

# Open questions

An open question is a question a document still has to have answered,
written as one item with its owner, the same way in every document
that holds one. This page explains how such an item is written, what
its mark of blocking says and why the item has the shape it has. It is
for anyone who reads or writes the documents of a project, extends the
forge with a new layer, or weighs how the forge keeps track of what is
unfinished.

## What it is

Wherever a document of the chain or a work specification holds an open
question, the question is a TBC item with its owner. The chain is the
row of versioned documents an idea travels, from the intent down to the
layers a project takes. A work specification is the document that
specifies one work product. TBC is the prefix of an open question; where
such items live is set out in [ID scheme](../reference/id-scheme.md).

The questions of a user story are such items too. They stand inside
their story, under its label `**Questions:**`, as
[The user stories](the-user-stories.md) shows.

## How it works

### The item

An open question is one list item. It holds, in this order:

- its ID, `TBC.NNNN`, the number being the project's next free one;
- the owner in brackets, `(owner: <who>)`;
- the question itself.

### The mark of blocking

Some layers have a definition that says what an open question can keep
the document from. A definition is the file that says what an artefact
of the chain is and how it is found. In those layers, the brackets carry
one mark after the owner: `blocker: yes` or `blocker: no`. The mark is
worded the same in every such layer.

What the mark stands for differs by layer:

- [The BRD](the-brd.md): an open question can keep it from estimation.
- [The solution design](the-solution-design.md): from realisation.
- [The user stories](the-user-stories.md): from delivery.
- [The SAD](the-sad.md): from its approval.

What "done" means for each of these documents stays defined in that
layer's definition. The mark only says whether the question stands in
the way.

The assignment and the work specification carry the owner alone. The
assignment is the document that hands the substance of the intent to
its recipients. Their definitions name nothing an open question could
keep them from, so they have no mark.

### What would close a question

In most layers a question is closed by its owner's answer. Where more
than that is needed, the item says what would close it, after the
question, as `Closed by: <what>.`. This is so in the solution design,
the SAD and the work specification.

### Which questions wait on the principal

The principal is the person whose thinking is being forged, the final
authority on every document. The ledger is the one place that says the
state of a project; it is made from the documents whenever it is read,
and nobody writes it by hand. One of its lists is the list of what
waits on the principal, made by a rule rather than kept by hand
([The ledger, made from the records](the-ledger.md)).

The ledger reads the owner and the mark from the brackets of the item,
and nothing else of it. An open question stands in the list of what
waits on the principal when it is one of these:

- a question with no owner, written `owner: unassigned`;
- a question that blocks, written `blocker: yes`, whoever is named as
  its owner;
- a question whose answer is the principal's, written
  `owner: principal`.

The line of such a question in the list says why it stands there (no
owner, or that it blocks) and gives its first sentence.

A question that has an owner and blocks nothing has no line in that
list. It stays in its document, and the document is complete with it.

### Documents written before the mark

A document written before the mark existed may be brought to it by a
step of the migration ([Migrate a project](../use/migrate-a-project.md)).

## Why

The mark is one word in the brackets, the same in every layer, rather
than a wording per layer. A mark worded per layer would make the rule
of the list of what waits on the principal, the ledger's template and
the way the ledger is made each name every layer's wording. Each new
layer would add a wording of its own. The cost of the one mark is that
a question's line in the list says that it blocks, not what it blocks.

The mark stands in the brackets rather than in the text of the item.
The reason is that the ledger already reads the owner there.

A layer whose definition names nothing a question could keep it from
carries no mark. The reason is that a field nothing reads is filled
without meaning.

The list of what waits on the principal says what a document still
lacks, never who owes it. The reason is that the one who completes a
document is the one who writes it. That is why a question with an
owner that blocks nothing does not appear there.

One set of fields for an open question in every layer (the owner, what
would close it and the mark of blocking, whatever the layer) was
considered and rejected, for two reasons:

- In an assignment, a BRD and a story, a question is closed by its
  owner's answer, so a field saying what would close it would repeat
  the owner on every item.
- The definitions of the assignment and of the work specification name
  nothing an open question could keep them from, so the mark would be
  filled there without meaning.

Why exactly these four layers carry the mark is not recorded beyond
what their definitions say an open question can keep them from.

## A worked example

One generic open question, as each of three layers writes it.

In a BRD, the mark says whether the question keeps the BRD from
estimation:

```markdown
- **TBC.NNNN** (owner: <role>; blocker: yes) Which service hours does the <thing> have to meet?
```

In a solution design, the mark says whether it keeps the design from
realisation, and the item says what would close it:

```markdown
- **TBC.NNNN** (owner: <who>; blocker: no) Which interface carries the <data>? Closed by: <what>.
```

In an assignment, the item carries the owner alone:

```markdown
- **TBC.NNNN** (owner: recipients) Which <thing> comes first?
```

The BRD's question appears in the list of what waits on the principal
with `blocks`, whoever its owner is. The solution design's and the
assignment's questions each have an owner and block nothing, so they
stay in their documents.

## See also

- [The ledger, made from the records](the-ledger.md): the list of what
  waits on the principal, made by rule.
- [The SAD](the-sad.md): the SAD, whose open questions may block its
  approval.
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

Generated on 2026-12-12 for version 7.41 from the files the front-matter
names; never edited by hand.
