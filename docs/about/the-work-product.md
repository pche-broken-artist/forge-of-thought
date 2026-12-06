---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 2ae7250fd98d62e5
inputs:
  - projects/forge/10-intent.md#POS.1520
  - projects/forge/40-solution-design.md#SOL.0640
  - templates/work.md
  - .claude/reference/document-kinds.md
---

# The work product

A work product is an output of a project made with work of its own:
a model, an analysis, a worked task, in whatever form the work needs.
This page explains what a work product is, why it is two files, and
why it is neither an artefact of the chain nor a render. It is for
anyone who uses the forge, extends it or weighs whether to adopt it.

## What it is

A work product is any result of Claude's work that the principal
asked for. The principal is the person whose thinking is being forged
and who decides on all content. Such an output does four things:

- it takes its inputs from the chain and from the resources of the
  project;
- it adds work of its own;
- it is iterated and handed over as a result of the project;
- what it shows flows back into the intent.

It is a document kind of its own, called **work**, and it lives in
a folder of its own, `work/`. The table of document kinds describes
it in one row:

| Group | Kind | Meaning | Written by | Versioned | Behaviour |
|---|---|---|---|---|---|
| work | work | an output of the project made with work of its own: the file holds the content, the specification beside it the way and the why | Claude, the principal judges | yes, the specification | the file remade from the specification; the principal works with it freely |

The other kinds a project holds are explained in
[Documents and records](documents-and-records.md). Every term of the
forge has one line in the [Glossary](../reference/glossary.md).

## How it works

### Two files

A work product is two files side by side in `work/`:

- `work/<name>.<ext>` (the file): holds the content and is named by
  the work alone;
- `work/<name>.spec.md` (the specification): holds the way and the
  why.

The specification says:

- the task: what is asked, for whom, and what the file is to show;
- the inputs: items cited by ID and files cited by path, as they
  stand, never copied;
- the method: how the work is done, the steps and the structure of
  the file;
- the assumptions, as ASM items;
- what is open, as TBC items, each with an owner and what would
  close it;
- the making: how the file is made from the specification, by what
  means, in what format and in what language.

Nothing of the making is copied into the file. The work product has
no ID prefix of its own. The specification's skeleton is
`templates/work.md`, listed in [Templates](../reference/templates.md).

### Languages

The specification is written in the project's language, as the
artefacts are. The file is written in whatever language the work
needs. The specification's making says which.

### Versions and approval

The specification is versioned by the house scheme of versions.
Its history lies beside it in `work/<name>.spec.history.md`. The
specification can be approved. The reason is that a work product is
handed over, and a sign-off means something there. The file is made
again from the specification whenever the specification changes.

### Working with the file

The principal works with the file freely: that is what the file is
for. Three rules keep the file and the specification in step:

- A conclusion that is to hold goes first into the intent, as a
  position, and flows down from there.
- A change of the way or the why made in the file (its task, its
  inputs, its method or what it assumes) is carried into the
  specification in the same round and written with it.
- A file touched by hand and not made again is said so by a record
  in the specification's history.

The states of the work and its wording belong to the file alone.

### The Work table

The ledger is the project's one source of truth for state, built by
a script from the documents whenever it is read. Its Work table is
made from the records of each specification's history and carries
one row per work product:

- the file;
- the specification with its version;
- the inputs with their versions;
- when the file was made;
- its state.

The state is one of three:

- `current`: the last record is a making of the file;
- `stale`: the specification was written and the file was not made
  again;
- `by hand`: the principal has worked the file and does not want it
  made again, recorded on his word.

### Composing it

A work product is composed as any artefact is. It is found together
with the principal by questions, or handed over to Claude with a few
sentences of what he wants. Claude proposes, listing what it assumed
and what it chose, and the principal judges. One command, `/work`,
lists the work products or works one specification and makes its
file in the same round; how to run it is on
[Work a work product](../use/work-a-work-product.md).

## Why

### Why it is not a render

A render is a view of the chain for an audience. It carries no
content of its own and is never edited by hand. A work product adds
work of its own and is meant to be worked by hand, so it cannot be
a render. Renders are explained in
[Renders and recipes](renders-and-recipes.md).

### Why the render was not stretched to cover it

Stretching the render to cover work products was weighed and
dropped. It would have cost the rule that a render is never edited
by hand.

### Why it is not a research note

A research note answers one question about the world outside the
project and is immutable. A work product is iterated and answers a
task of the project.

### Why it is not an artefact

An artefact of the chain is the principal's thinking in items with
IDs. A file of any form, such as a model or a spreadsheet, cannot
carry that.

### Why it is two files

The file holds the content in the form the work needs; the
specification holds the way and the why, in items, versioned and
approvable. Why this is split into two files rather than kept in one
is not stated beyond that: the reason is not recorded.

### Why one command for both

The specification and the file are worked by one command, not two.
The reason is that making the file is a step of the same round in
which the specification is iterated with the principal. A second
command would only separate what one conversation does. The price is
a command that does two things.

## A worked example

A generic specification, `work/cost-model.spec.md`, for a file
`work/cost-model.xlsx`, in a project with the placeholder slug
`<slug>`:

```markdown
---
version: 0.1
status: draft
project: <slug>
file: work/cost-model.xlsx
---

# Cost model — Work specification

## Task
A cost model of the proposed change for the steering group: what it
costs to run per year and where the cost lies.

## Inputs
- 10-intent.md: <the items the model starts from, by ID>
- sources/<offer-file>

## Method
One sheet per cost area, a summary sheet that adds them up, every
figure traced to its input.

## Assumptions
- **ASM.0010** Prices of the offer hold for the first year.

## Open
- **TBC.0010** (owner: <who>) The number of users in the second
  year. Closed by: the figure from the team that runs the service.

## Making
A spreadsheet in English, made from the method above; nothing of this
specification is copied into it.
```

When the principal changes a formula in the spreadsheet and wants to
keep it, a record in `work/cost-model.spec.history.md` says the file
was worked by hand, and the Work table shows `by hand`.

## See also

- [Work a work product](../use/work-a-work-product.md): working one
  with `/work`.
- [Renders and recipes](renders-and-recipes.md): the render, which a
  work product is not.
- [Documents and records](documents-and-records.md): the kinds of
  document a project holds.
- [Templates](../reference/templates.md): the specification's
  skeleton.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
