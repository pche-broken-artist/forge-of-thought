---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: b47fc9730be149bc
inputs:
  - .claude/skills/thread/SKILL.md
  - templates/thread.md
  - templates/ledger.md#Waiting on principal
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.1680
  - projects/forge/40-solution-design.md#SOL.0720
  - projects/forge/40-solution-design.md#SOL.0960
---

# Threads

A thread is one matter of a project set aside to be taken up later.
This page explains what a thread says, what it holds and what it
does not, how it lives from its birth to its closing, and why every
thread is a file of its own. It is for anyone who works a project
in the forge and for anyone who weighs how the forge keeps the work
that is not finished yet. Every term of the forge used here is also
given in one line in the [Glossary](../reference/glossary.md).

## What it is

A thread holds one matter of a project. The matter may be a task, a
question, a decision to make or an idea. The forge does not ask
which.

The thread sits beside [the intent](the-intent.md) (the document
that says what the principal holds). The intent says what holds.
The threads say what is being worked. The principal is the person
whose thinking is being forged, and the final authority on its
content.

A thread says these things about its matter:

- what the matter is;
- where it came from;
- how much it matters;
- what waits on it, where something does;
- what will close it.

Until the matter is taken up, the thread carries what is known of
it:

- the situation and its evidence;
- what was said and what was tried;
- the plan of a change under way;
- the proposals that await a decision;
- an unfinished conversation on the matter;
- Claude's view, marked as its own.

Every continuation says where the matter stands and what is open
now.

A thread does not hold these things:

- a second matter: that is a thread of its own;
- what has been decided: that goes into the document the thread
  concerns;
- the text of a source: that is cited by its path;
- its origin a second time: the header says it;
- the thing being made (a brief, a specification, a document): that
  lives in its own file, and the thread points there.

A thread may concern an artefact of the chain (such as the intent),
a recipe, a work product or any other document of the project.

## How it works

### The file and its header

Every thread is a file of its own in the project's `threads/`
directory, named by its number. The file has a header and a body.
The thread has no title.

The header is the thread's state. Its fields are these:

- `id`: the thread's number;
- `concerns`: what of the project the thread concerns, an artefact
  by its name or another document by its path, several where
  several;
- `origin`: where the matter came from, which is the principal, a
  document by its path or Claude's synthesis;
- `owner`: whose the thread is;
- `priority`: `high`, `medium` or `low`;
- `blocks`: what waits on the thread, written only where something
  does;
- `status`: `open` or `closed`.

The priority says when the matter is taken up. It does not say how
much an item binds.

A thread without a priority is read as medium. A thread without an
owner is read as owner not said. Neither is a fault. Because a
missing field is read this way, no project need be migrated.

The owner is the handle the instance gives its principal (an
instance is one installation of the forge). It is the handle of
whoever opened the thread, and it changes when the thread is handed
over. It is never the git identity. Because a project outside git
has no git identity, that identity cannot always be given. Because
it would also put a name and an address into a public file, it is
not used.

The body has three parts:

- the opening paragraph: the matter in one whole sentence, the
  situation and what is known of it, what is to be settled and what
  will close the thread, Claude's view where it has one, and the
  date of opening;
- the continuations: one dated paragraph each time the thread is
  taken up;
- the closing: a last dated paragraph saying how the matter ended
  and where what was decided now stands.

### Birth

A thread is born on the principal's command only, whatever the
matter came from. The matter may come from the principal's own
word, from a document the principal names, or from Claude's
synthesis when the principal asks for it. Claude may say that a
matter deserves a thread. It does not open one on its own
judgement.

The command `/thread` lists, bears and takes up threads. Its page is
[Set a matter aside as a thread](../use/set-a-matter-aside.md).

The birth is a record in the history of the intent. While the
project has no intent, the record goes into the history of its
brief. A history is the append-only companion file in which the
changes of a versioned document are recorded.

### Life

While a thread is open it is rewritten freely, the header too. It
has no version and no history of its own. The history of the intent
records its birth and its closing, not every saving of its debate.

A thread is never moved, renamed or deleted. The one exception is a
number taken twice, which is settled as [Stable IDs](stable-ids.md)
describes.

### Closing

Before a thread is closed, what was decided is written where it
belongs. This comes first so that nothing decided stays in the
closed thread alone.

A thread is then closed by three things together:

- a last dated paragraph saying how the matter ended and where what
  was decided now stands;
- `status: closed` in its header;
- a record in the history of the intent, or of the brief while
  there is no intent, saying when and by what.

A closed thread is immutable and is the archive. Where the matter
returns, a new thread is opened that cites the old one.

### The list of open threads

Nobody keeps a list of the threads by hand. The open threads stand
in the list "Waiting on principal" of [the ledger](the-ledger.md)
(the file that gives the state of a project, made from its
documents each time it is read). Each open thread appears there
with its priority, what waits on it, its first sentence and its
last dated paragraph.

## Why

Every thread is a file of its own, for three reasons:

- two people working on different threads never conflict;
- Claude reads only the threads it needs;
- no merge needs to handle a block of a shared file that carries a
  state inside it.

How files merge when two people work on one project is explained in
[Working together on one project](working-together.md). The price of
a file per thread is a directory of many small files.

The rules of a thread stand in a skill of their own, the one behind
`/thread`, rather than in the definition of the intent. The reason
is that a thread is born outside the round of work on the intent
too.

## A worked example

A generic thread, its file `threads/THR.NNNN.md` (the number is the
next free one in the project), after it has been taken up once:

```markdown
---
id: THR.NNNN
concerns: recipes/board-summary.md
origin: the principal
owner: <handle>
priority: high
blocks: the next render of the board summary
status: open
---

Decide whether the board summary leads with the cost or with the
risk. The present recipe puts the cost first, and the principal
doubts that the board reads past it. The thread closes when the
order is decided and written into the recipe. Claude's view: lead
with the risk, since the cost only makes sense against it. Opened
2026-03-02.

2026-03-09: Two orders were drafted side by side. The principal
leans to the risk first; still open is whether the cost keeps a
section of its own or moves into the risk section.
```

When the order is decided, it is written into the recipe first.
Then a closing paragraph is added, the status becomes `closed` and
the closing is recorded in the history of the intent.

## See also

- [Set a matter aside as a thread](../use/set-a-matter-aside.md): the
  command `/thread`, which lists, bears and takes up threads.
- [The intent](the-intent.md): the intent, which says what holds
  while the threads say what is being worked.
- [The ledger, made from the records](the-ledger.md): the ledger,
  whose list "Waiting on principal" is made from the open threads
  among other items.
- [Working together on one project](working-together.md): how files
  merge when two people work on one project.
- [Stable IDs](stable-ids.md): how a number taken twice is settled.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
