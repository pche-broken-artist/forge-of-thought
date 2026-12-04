---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 0fa9a728c4335287
inputs:
  - .claude/skills/thread/SKILL.md
  - templates/thread.md
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.1680
  - projects/forge/40-solution-design.md#SOL.0720
  - projects/forge/40-solution-design.md#SOL.0960
---

# Threads

A thread is one matter of a project set aside to be taken up later.
This page explains what a thread holds and what it leaves to other
documents, how a thread lives from its birth to its closing, and why
every thread is a file of its own. It is written for the person who
works with the forge and for the one who evaluates it. Every term of
the forge is also given in one line in the
[Glossary](../reference/glossary.md).

## What it is

A thread holds one matter of a project. The matter may be a task, a
question, a decision to make or an idea. The forge does not ask which
of these it is.

A thread may concern an artefact (a document of the chain, such as
[the intent](the-intent.md)), a recipe, a work product or any other
document of the project. The intent says what holds. The threads say
what is being worked.

A thread says:

- what the matter is;
- where it came from;
- how much it matters;
- what waits on it, where something does;
- what will close it.

Until the matter is taken up, the thread carries what is known of it:

- the situation and its evidence;
- what was said and tried;
- the plan of a change under way;
- the proposals that await a decision;
- an unfinished conversation on the matter;
- Claude's view, marked as its own.

Every continuation says where the matter stands and what is open now.

A thread does not hold:

- a second matter: that is a thread of its own;
- what has been decided: that goes into the document the thread
  concerns;
- the text of a source: the source is cited by its path;
- its origin a second time: the header says it;
- the thing being made, such as a brief, a specification or a
  document: it lives in its own file, and the thread points there.

## How it works

### The file and its header

Every thread is a file of its own in the project's `threads/`
directory, named by its number, `threads/THR.NNNN.md`. A thread has no
title. Its header is its state:

- `id`: the thread's number;
- `concerns`: what of the project the thread concerns, either an
  artefact as `/forge` names it or another document of the project by
  its path; several, comma-separated, where several;
- `origin`: where the matter came from, either the principal, a
  document by its path, or Claude's synthesis;
- `owner`: whose the thread is;
- `priority`: `high`, `medium` or `low`;
- `blocks`: what waits on the thread, a short free text, written only
  where something waits;
- `status`: `open` or `closed`.

The principal is the person whose thinking is forged: he supplies the
ideas and the decisions and has the final word on all content.

The priority says when the matter is taken up. It does not say how
much an item of a document binds.

Without `blocks`, nothing waits on the thread.

A thread without a priority is read as medium. A thread without an
owner is read as owner not said. Neither is a fault. The reason is
that no project need be migrated when these fields are missing from
its older threads.

The owner is the handle of whoever opened the thread. The handle is
the one the instance (one installation of the forge) gives its
principal. It changes when the thread is handed over. The owner is
never the git identity. The reason is twofold: a project outside git
has no git identity, and the git identity would put a name and an
address into a public file.

The body has three parts. The first paragraph states the matter in
one whole sentence, then the situation, what will close the thread,
Claude's view where it has one, and the date of opening. Each time the
thread is taken up, one dated paragraph is added. A closed thread ends
with a last dated paragraph saying how the matter ended.

### Birth

A thread is born on the principal's command only. This holds whatever
the matter came from: his own word, a document he names, or Claude's
synthesis when he asks for it. Claude may say that a matter deserves a
thread. It never opens one on its own judgement.

The command `/thread` drafts the thread, and the principal accepts it
before it is written. How the command is used is the subject of
[Set a matter aside as a thread](../use/set-a-matter-aside.md).

The birth is recorded in the history of the intent. While the project
has no intent yet, it is recorded in the history of its brief.

### While it is open

An open thread is rewritten freely, its header too. It has no version
and no history of its own. The history of the intent records the
birth and the closing of a thread, not every saving of its debate.

Claude keeps the form of a thread by itself. It does not close a
thread, change its priority or sort the threads on its own judgement:
the header changes on the principal's word.

The list of the open threads is made by the ledger, never kept by
hand. The ledger is the one source of the project's state, made from
the documents each time it is read; see
[The ledger, made from the records](the-ledger.md).

### Closing

Before a thread is closed, what was decided is written where it
belongs. Nothing decided stays in the closed thread alone. Closing is
then a last dated paragraph, `status: closed`, and a record of the
closing in the history of the intent, or of the brief while there is
no intent. That record says when and by what.

A closed thread is immutable and is the archive. When the matter
returns, a new thread is born that cites the old one.

A thread is never moved, renamed or deleted. The one exception is a
number taken twice when two lines of work are merged; how that is
settled is the subject of [Stable IDs](stable-ids.md).

## Why

Every thread is a file of its own for three reasons:

- two people working on different threads never conflict;
- Claude reads only the threads it needs;
- no merge has to handle a block of text that carries a state inside
  it.

The other choice was one file holding all threads as blocks. The
price of a file per thread is a directory of many small files. How
files merge when two people work on one project is the subject of
[Working together on one project](working-together.md).

The rules of a thread stand in a skill of their own, the one behind
`/thread`, and not in the definition of the intent. The reason is that
a thread is born outside the round of work on the intent too.

## A worked example

A generic thread, as it might stand after one continuation:

```
---
id: THR.NNNN
concerns: intent
origin: the principal
owner: <handle>
priority: high
blocks: the next layer
status: open
---

Decide whether the review of a draft runs before or after the
summary is written. Both orders have been used and they give
different drafts. The thread closes when the order is decided and
written into the intent. Claude's view: before, so that the summary
reflects what the review found. Opened 2026-03-02.

2026-03-09: The principal tried both orders on one draft. The order
before the summary read more clearly; open now is whether the rule
holds for short drafts too.
```

## See also

- [Set a matter aside as a thread](../use/set-a-matter-aside.md): the
  command `/thread`, which lists, bears and takes up threads.
- [The intent](the-intent.md): the intent, which says what holds
  while the threads say what is being worked.
- [The ledger, made from the records](the-ledger.md): the ledger,
  whose Waiting list is made from the open threads.
- [Working together on one project](working-together.md): how files
  merge when two people work on one project.
- [Stable IDs](stable-ids.md): how a number taken twice is settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
