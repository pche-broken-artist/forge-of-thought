---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 8a79b1fa6bfc1773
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

A document is any file of a project, and every document has exactly
one kind that says how it behaves. This page explains the kinds of
document a project holds, grouped as the forge groups them, and why
the state of a project lives in files rather than in the
conversation. It is for anyone who uses the forge, extends it or
weighs it.

## What it is

Two words carry the distinction:

- "Document": every file of a project, whatever it is.
- "Artefact": reserved for the documents of the chain. These are
  the ones the principal (the person whose thinking is being forged)
  composes, the reviewers read and the renders are generated from.

Every document has one kind. The kind says four things about it:

- what it is;
- who writes it;
- whether it is versioned;
- how it behaves (rewritten freely, appended to, never touched
  again, or remade).

The kinds fall into six groups. The full table, with each kind's
meaning, writer and behaviour, is on
[Document kinds](../reference/document-kinds.md); this page walks
the groups and gives the reasons.

## How it works

### The six groups

**Artefacts.** The documents of the chain, such as the intent. The
principal writes them with Claude, they are versioned, and they are
rewritten freely between versions. What each artefact is, its
definition says.

**Records.** What happened, kept so that it can be looked up later:

- history: what changed in a versioned document, and why;
  append-only;
- decisions: the principal's decisions with their reasons;
  append-only;
- review and challenge: one dated run of a reviewer agent each;
  immutable.

Every versioned kind keeps its history in an append-only companion
file `<file>.history.md` beside it. How that works is on
[Versioning and history](versioning-and-history.md).

**State.** What the project's situation is now:

- ledger: the single source of truth for state, made at read time
  by a script and never kept in git;
- project: the project file with its slug, kind and language,
  written once;
- thread: one matter of a project set aside to be taken up later,
  freely rewritten while open and immutable once closed;
- index: the catalogue of a resource directory, freely rewritten;
- map: the documentation map, one entry per page with everything a
  page is made from, rewritten by each documentation run and never
  shown to the documentation's reader.

The ledger (the file that shows where a project stands) is made from
the other files and never written by hand; what it is made from and
why nobody writes it is on
[The ledger, made from the records](the-ledger.md). The
documentation map and the pages are explained on
[The documentation](the-documentation.md).

**Rendering.** How outputs for an audience are made:

- recipe: how a render is made; versioned and iterated, and it
  takes an integer version only on the principal's word, as his own
  mark and not as an approval;
- render: an output for one audience, overwritten each time it is
  rendered and never a source of truth;
- page: a page of the documentation or its index, overwritten by
  the documentation run and never a source of truth.

**Work.** An output of the project made with work of its own. The
file holds the content and a specification beside it holds the way
and the why. The specification is versioned; the file is remade from
it, and the principal works with the file freely. See
[The work product](the-work-product.md).

**Resources.** What came from outside or was found out:

- source: external input as it arrived; immutable;
- research: a durable answer to one question; immutable. A research
  of several questions is a bundle, with the plan and the synthesis
  at its head and one note per question per engine.

A functional binary, such as a presentation template or a graphic,
is a source and has no kind of its own.

### Files that have no kind

Four kinds of file have no kind at all. The forge reads none of
them as a document:

- a file of the engine's working folder `tmp/`;
- the player page of the videos in `docs/videos/`;
- an article in `docs/articles/`;
- the principal's own file beside the forge's in `renders/` or
  `published/`.

The last of these is explained on
[Renders and recipes](renders-and-recipes.md).

### State lives in files

State lives in files, never only in the conversation. What is in a
file survives the session (one working conversation with Claude);
what lives only in the conversation does not. The command that says
what lives only in the conversation, before you close, is on
[End a session](../use/end-a-session.md). An unfinished conversation
is saved into its thread of the intent, never into the ledger. One
project per session is the default.

### Immutable and append-only

An immutable document (a review, a challenge, a source, a research)
is never edited. A source is immutable from its registration, the
others from their creation. A correction happens downstream, in a
document made later.

An append-only record grows at its end. A decision record is never
edited: a later decision supersedes it by a new record that names
it.

### Wrapping

Prose in every document is hard-wrapped at about 72 columns. Tables,
code blocks and front-matter are never wrapped.

## Why

- **One kind per document.** The kind determines what a document
  is, who writes it, whether it is versioned and how it behaves, so
  the behaviour of any file can be read from its kind. The table of
  kinds is the one place all of this is read from.
- **"Artefact" kept narrow.** The artefacts are the principal's
  composed thinking: the documents the reviewers read and the
  renders are made from. Keeping the word for them alone separates
  them from what is generated or recorded around them.
- **State in files.** A file survives the end of a session and the
  conversation does not. Claude can re-orient from the ledger in a
  new session only because the state was in files.
- **Immutability as a process rule.** Immutability is enforced by
  convention, not by git. Git protects nothing from a commit that
  rewrites a file. The rule costs nothing. A mechanism would be one
  more layer to maintain, and it still would not stop an edit by
  hand.
- **Corrections downstream.** Why an immutable document is
  corrected by a later one rather than by an edit: the reason is not
  recorded.
- **Six groups.** Why the kinds fall into exactly these six groups:
  the reason is not recorded.
- **Wrapping at 72 columns.** So that git diffs stay legible.

## A worked example

A project with the placeholder slug `example-project` has reached
its first decision. Its principal decides one question and Claude
records it in the project's `decisions.md`, appended at the end in
the shape the decisions template gives:

```
## DEC.0010 — Keep the scope to one department
- **Decision:** the intent covers one department only
- **Reason:** a wider scope was weighed and set aside for now
- **Date:** YYYY-MM-DD
```

The kinds around it behave as follows:

- The intent the decision touches is an artefact. It is rewritten,
  and its change goes into its history companion
  `10-intent.md.history.md`, appended.
- The decision record itself is never edited. If the principal
  later widens the scope, a new record `DEC.0020` is appended that
  names `DEC.0010` as superseded.
- A review run against the intent afterwards is a new, dated,
  immutable file. If it is wrong, the correction comes in a later
  document.
- The ledger is not touched by anyone. It is made again from these
  files the next time it is read, and it shows the new decision.
- A note Claude drafted in `tmp/` along the way has no kind; the
  forge does not read it as a document.

## See also

- [Document kinds](../reference/document-kinds.md): the table of
  kinds, verbatim.
- [The ledger, made from the records](the-ledger.md): what the
  ledger is made from and why nobody writes it.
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

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
