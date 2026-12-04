---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 2bee9d405dd1e924
inputs:
  - projects/forge/10-intent.md#POS.1520
  - projects/forge/40-solution-design.md#SOL.0640
  - templates/work.md
  - CLAUDE.md#Document kinds
---

# The work product

A work product is an output of a project made with work of its own:
a model, an analysis, a worked task, in whatever form the work
needs. This page explains what a work product is, why it is two
files and why it is neither an artefact of the chain nor a render.
It is for anyone who uses the forge, extends it or evaluates it.

## What it is

A work product is any result of Claude's work that the principal
asked for. The principal is the person whose thinking is being
forged, with the final word on all content. A work product:

- takes its inputs from the chain (the versioned documents of the
  project, from the intent down) and from the project's resources;
- adds work of its own;
- is iterated;
- is handed over as a result of the project;
- feeds what it shows back into the intent.

It is a document kind of its own, **work**, in a group of its own.
The table of document kinds describes it in these terms:

| Group | Kind | Meaning | Written by | Versioned | Behaviour |
|---|---|---|---|---|---|
| work | work | an output of the project made with work of its own: the file holds the content, the specification beside it the way and the why | Claude, the principal judges | yes, the specification | the file remade from the specification; the principal works with it freely |

The other kinds a project holds are described in
[Documents and records](documents-and-records.md).

## How it works

### Two files in `work/`

A work product lives in the folder `work/` of the project as two
files side by side:

- `work/<name>.<ext>`: the file.
  It holds the content and is named by the work alone.
- `work/<name>.spec.md`: the specification.
  It holds the way and the why.

```
work/
  <name>.<ext>                 the file: the content
  <name>.spec.md               the specification: the way and the why
  <name>.spec.history.md       the specification's history companion
```

The file is made from the specification.
It is made again whenever the specification changes.
Nothing of the specification is copied into the file.

### What the specification holds

The specification is made from the template `templates/work.md`
(its skeleton is listed in [Templates](../reference/templates.md)).
Its sections are these:

- **Task**: what is asked, for whom, and what the file is to show.
- **Inputs**: the items it starts from by ID and the files by path,
  as they stand, never copied.
- **Method**: how the work is done, such as the model, the steps
  and the structure of the file.
- **Assumptions**: each one an item with an ID of the prefix `ASM`.
- **Open**: each open matter an item with an ID of the prefix
  `TBC`, with an owner and what would close it.
- **Making**: how the file is made from the specification, by what
  means, in what format and in what language.

Assumptions and Open are deleted where they are empty.
The specification has no ID prefix of its own.

The specification is written in the project's language, as the
artefacts of the chain are. The file is written in whatever language
the work needs, and the specification's Making section says which.

### Versioned and approvable

The specification is versioned by the house scheme: `0.1`, `0.2`
and so on for drafts, an integer for an approved version. It keeps
its history in a companion file beside it,
`work/<name>.spec.history.md`, an append-only record of what changed
and why. The specification can be approved. The file itself carries
no version.

### The principal works with the file freely

Working with the file is what the file is for. Three things follow
from that:

- A conclusion drawn from the file that is to hold goes first into
  the intent, as a position there.
- A change made in the file to the way or the why (its task, its
  inputs, its method or what it assumes) is carried into the
  specification in the same round and written with it.
- A file the principal has worked by hand and does not want remade
  is said so by a record in the specification's history.

The states of the work and its wording belong to the file alone.

### The Work table of the ledger

The ledger is the single source of truth for the state of a project,
made by a script from the project's documents whenever it is read.
Its Work table carries one row per work product, made from the
records of the specification's history. Each row shows:

- the file;
- the specification with its version;
- the inputs with their versions;
- when the file was made;
- the file's state.

The state is one of three words:

- `current`: the file was made after the last write of the
  specification.
- `stale`: the specification was written and the file was not made
  again after it.
- `by hand`: the principal has worked the file and does not want it
  remade, recorded on his word.

### Working one

A work product is composed as an artefact is: found together with the
principal by questions, or handed over to Claude with a few sentences
of what he wants. Claude proposes, with its assumptions and choices
listed, and the principal judges. The one command for it is
`/work <name> [slug]`, which works the specification and makes the
file from it in the same round; how to run it is in
[Work a work product](../use/work-a-work-product.md).

## Why

### Why the specification is versioned and approvable

A work product is handed over as a result of the project.
A sign-off means something there.

### Why it is two files

The file is for the principal to work with freely, in whatever form
the work needs. The way and the why stay in the specification, which
is versioned, approvable and cites its inputs instead of copying
them. Beyond this, the reason for keeping the way and the why in a
file of their own is not recorded.

### Why it is not a render

A render is a view of the chain for an audience. It carries no
content of its own and is never edited by hand (see
[Renders and recipes](renders-and-recipes.md)). A work product
carries content of its own, and the principal works with its file.

Stretching the render to cover the work product was weighed and
dropped. It would have cost the rule that a render is never edited
by hand.

### Why it is not a research note

A research note answers one question about the world outside the
project. It is immutable once written. A work product is iterated.

### Why it is not an artefact of the chain

An artefact of the chain is the principal's thinking in items with
IDs. A file of any form cannot carry that.

### Why one command for the specification and the file

The making of the file is a step of the round, and the specification
is iterated with the principal. A second command would only separate
what one conversation does. The price is a command that does two
things.

## A worked example

A generic specification of a cost model, in a project whose language
is English. The slug, the names and the IDs are placeholders.

```markdown
---
version: 0.2
status: draft
project: example-project
file: work/cost-model.xlsx
---

# Cost model — Work specification

<!-- Shape: templates/work.md -->

## Task
Estimate the yearly running cost of the two options the intent
weighs, for the steering group, and show which assumptions move the
result most.

## Inputs
- 10-intent.md: POS.0120, POS.0130
- sources/vendor-price-list.pdf

## Method
One sheet per option, one sheet of shared assumptions, one sheet
comparing the totals with a sensitivity table over the three largest
cost drivers.

## Assumptions
- **ASM.0010** Usage grows at the rate the intent states, evenly
  over the year.

## Open
- **TBC.0010** (owner: finance) The discount the vendor offers for
  a three-year term. Closed by: the vendor's written offer.

## Making
A spreadsheet, made by Claude from this specification, in English.
The file carries the sheets the Method names and none of this
specification's text.
```

Beside it lie `work/cost-model.xlsx`, the file, and
`work/cost-model.spec.history.md`, the history companion. Once the
file is made from version 0.2, the Work table of the ledger shows its
row as `current`.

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

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
