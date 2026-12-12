---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: cab6dae9d77aa4a5
inputs:
  - CLAUDE.md#Document kinds
  - .claude/reference/document-kinds.md
  - templates/decisions.md
  - projects/forge/10-intent.md#POS.1080
  - projects/forge/10-intent.md#POS.0160
  - projects/forge/10-intent.md#POS.0320
  - projects/forge/10-intent.md#POS.0330
  - projects/forge/10-intent.md#POS.0550
---

# Documents and records

A project of the forge is a set of files, and each file has one kind
that says how it behaves. This page explains the kinds of document a
project holds, the files that have no kind, and why the state of a
project lives in files. It is written for anyone who uses the forge,
extends it or weighs it.

## What it is

"Document" is the word for every file of a project. "Artefact" is
reserved for the documents of the chain. The chain is the line of
versioned documents a thought travels, from the brief through the
intent onward. The artefacts are the ones the principal composes, the
reviewers read and the renders are generated from. The principal is
the person whose thinking is forged.

Every document has one kind. The kind says four things:

- what the document is;
- who writes it;
- whether it is versioned;
- how it behaves once written.

The kinds fall into six groups:

- **artefacts:** the documents of the chain, versioned and rewritten
  freely by the principal with Claude.
- **records:** the history of a versioned document and the decisions
  of the principal, both append-only; the reviews and the
  challenges, each one dated run of a reviewer, immutable.
- **state:** the ledger (made at read time, never in git), the
  project file (written once), the threads (one matter set aside to
  be taken up later), the indexes of the resource directories, and
  the documentation map.
- **rendering:** the recipes (how a render is made), the renders
  (audience-specific outputs) and the pages of the documentation.
- **work:** the work product, an output made with work of its own,
  whose specification beside it is versioned.
- **resources:** the sources (external input as it arrived) and the
  research (a durable answer to one question). A research of several
  questions is a bundle, with the plan and the synthesis at its head
  and one note per question per engine.

The full table of kinds, with who writes each and how it behaves, is
[Document kinds](../reference/document-kinds.md). Every term of the
forge has one line in the [Glossary](../reference/glossary.md).

Four files have no kind, and the forge reads none of them as a
document:

- a file of the engine's working folder `tmp/`;
- the player page of the videos;
- an article in the engine's folder of articles;
- the principal's own file beside the forge's in `renders/` or
  `published/`.

What the principal's own files beside the forge's are is told in
[Renders and recipes](renders-and-recipes.md).

## How it works

The kind decides how a document may change.

- An **artefact** is rewritten freely. Every versioned kind keeps its
  history in an append-only companion `<file>.history.md` beside it.
  How that companion works is told in
  [Versioning and history](versioning-and-history.md).
- A **record** of the append-only kinds only grows. A decision is
  never edited. A later decision supersedes it by a new record that
  names it.
- An **immutable** document (a review, a challenge, a source, a
  piece of research) is never edited. A source is fixed from its
  registration, the others from their creation. A correction happens
  downstream, in a later document.
- A document of **state** is rewritten as the work moves, each in its
  own way. A thread is rewritten freely while open and is immutable
  once closed.
- A **render** and a **page** are overwritten whenever they are made
  again. Neither is ever a source of truth. The map the pages are
  made from is described in [The documentation](the-documentation.md).
- A **work product** is remade from its specification, and the
  principal works with the file freely. It is described in
  [The work product](the-work-product.md).

A record of a decision has one shape. Each record is numbered
`DEC.NNNN` in the global sequence of IDs, newest last, and carries:

- **Decision:** what was decided.
- **Reason:** why, including what was weighed against it.
- **Verdict:** one line per finding or challenge the decision rules
  on, only where it rules on one.
- **Date:** the day of the decision.

The ledger (the one file that tells where a project stands) is the
single source of truth for state: a script makes it from the other
files, and nobody writes it by hand, as
[The ledger, made from the records](the-ledger.md) explains.

Prose in every document is hard-wrapped at about 72 columns. Tables,
code blocks and front-matter are never wrapped.

## Why

State lives in files and never only in the conversation. What is in
a file survives the session (one run of Claude, from its start to its
end). What lives only in the conversation does not. The command that
closes a session says what that is, as
[End a session](../use/end-a-session.md) shows.

The kinds are read from one table, in the forge's own thinking, in
the engine and in the README alike. Because there is one table, a
kind is described in one place only.

Immutability is a process rule, kept by convention and not by git.
Git protects nothing from a commit that rewrites a file. The rule
costs nothing. A mechanism to enforce it would be one more layer to
maintain, and it still would not stop an edit by hand.

Prose is hard-wrapped so that the differences git shows between two
versions stay legible.

Why the history and the decisions are append-only, and why the four
files above have no kind, the reason is not recorded.

## A worked example

A project `<slug>` has an intent at version 0.3. Claude and the
principal work it through one round, and on his word the intent
becomes 0.4. The intent is an artefact, so its body is rewritten
freely. What changed and why is appended to its companion
`<file>.history.md`, never written into the body.

During the round the principal rejects a finding of a review. The
review stays as it was filed, because it is immutable. His ruling
goes into the decisions file as a new record:

```
## DEC.NNNN — <the decision in one line>
- **Decision:** <what was decided>
- **Reason:** <why, including what was weighed against it>
- **Verdict:** <ID> rejected
- **Date:** YYYY-MM-DD
```

Nobody edits the ledger. When the principal next asks where the
project stands, the ledger is made again from these files, and it
shows the new version of the intent and the finding settled.

## See also

- [Document kinds](../reference/document-kinds.md): the table of
  kinds, verbatim.
- [The ledger, made from the records](the-ledger.md): what the ledger
  is made from and why nobody writes it.
- [End a session](../use/end-a-session.md): the command that says
  what lives only in the conversation.
- [Versioning and history](versioning-and-history.md): the history
  companion of every versioned kind.
- [The documentation](the-documentation.md): the map and the pages.
- [The work product](the-work-product.md): the work kind.
- [Renders and recipes](renders-and-recipes.md): the principal's own
  files beside the forge's, which have no kind.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
