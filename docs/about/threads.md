---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 514de6b59bccb5f2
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
This page explains what a thread holds and what it does not, how its
file is read and kept, and why every thread is a file of its own. It
is written for the user who works with threads and for the evaluator
who wants to judge the design.

## What it is

A thread holds one matter of a project. The matter may be a task, a
question, a decision to make or an idea. The forge does not ask
which.

A thread says these things about its matter:

- what the matter is;
- where it came from;
- how much it matters;
- what waits on it, where something does;
- what will close it.

Until the matter is taken up, the thread carries what is known of it:

- the situation and its evidence;
- what was said and what was tried;
- the plan of a change under way;
- the proposals that await a decision;
- an unfinished conversation on the matter;
- Claude's view, marked as its own.

A thread does not hold:

- a second matter (that is a thread of its own);
- what has been decided (that goes into the document the thread
  concerns);
- the text of a source (a source is cited by its path);
- its origin a second time (the header says it);
- the thing being made, such as a brief, a specification or a
  document (that lives in its own file, and the thread points there).

A thread may concern an artefact (a document of the chain, such as
the intent), a recipe, a work product or any other document of the
project. The intent says what holds; the threads say what is being
worked. The page [The intent](the-intent.md) explains the intent.
Every term of the forge is given in one line in the
[Glossary](../reference/glossary.md).

## How it works

### The file and its header

Every thread is a file of its own in the project's `threads/`
directory. A thread has no title. Its header is its state, and it
has these fields:

- `id`: the thread's number, such as `THR.NNNN`.
- `concerns`: what of the project the thread concerns. This is an
  artefact by the name the command `/forge` gives it, or another
  document of the project by its path. Several may stand, separated
  by commas.
- `origin`: where the matter came from. This is the principal (the
  default), a document by its path, or Claude's synthesis.
- `owner`: whose the thread is.
- `priority`: `high`, `medium` or `low`.
- `blocks`: what waits on the thread. It stands only where something
  waits; without it, nothing waits.
- `status`: `open` or `closed`.

The principal is the person whose thinking is forged and who decides
everything the forge writes.

The owner is the handle the instance gives its principal. An instance
is one installation of the forge. The owner is the handle of whoever
opened the thread, and it changes when the thread is handed over. The
owner is never the git identity. Because a project outside git has no
git identity, it could not be read there. Because the git identity
would put a name and an address into a public file, it is kept out.

The priority says when the matter is taken up. It does not say how
much an item binds.

A thread without `priority` is read as medium. A thread without
`owner` is read as owner not said. Neither is a fault. So that no
project need be migrated, a missing field is read this way instead
of being filled into every older thread.

### The body

The body has three parts:

- An opening paragraph: the matter in one whole sentence, the
  situation and what is known of it, what is to be settled and what
  will close the thread, Claude's view where it has one, and the day
  the thread was opened.
- Continuations: one dated paragraph each time the thread is taken
  up. Every continuation says where the matter stands and what is
  open now.
- A closing paragraph, dated, once the thread is closed: how the
  matter ended and where what was decided now stands.

### Birth

A thread is born on the principal's command only. This holds
whatever the matter came from: the principal's own word, a document
he names, or Claude's synthesis when he asks for it. Claude may say
that a matter deserves a thread. It drafts one when the principal
says so. The command `/thread` lists the open threads, bears a new
one and takes one up; the page
[Set a matter aside as a thread](../use/set-a-matter-aside.md) shows
how to use it.

The birth is recorded in the history of the intent. The history is
the append-only record of what changed in a versioned document, and
why. While the project has no intent, the history of its brief
records the birth instead.

### Upkeep

A thread is rewritten freely while it is open, the header included.
It has no version and no history of its own.

Claude keeps the form of a thread by itself and asks nothing about
it. Where it sees that a thread is settled, that what waited on it is
done, or that its priority no longer fits, it says so once and
proposes the change. The header changes on the principal's word.
Claude does not close a thread or change its priority on its own
judgement.

### Closing

Before a thread is closed, what was decided is written where it
belongs. So that nothing decided stays in the closed thread alone,
this comes first. Closing then adds a last dated paragraph and sets
`status: closed`. A record in the intent's history, or in the
brief's while there is no intent, says when the thread was closed
and by what.

A closed thread is immutable and is the archive. What returns is a
new thread that cites the old one.

A thread is never moved, renamed or deleted. The one exception is a
number taken twice, which is settled as the page
[Stable IDs](stable-ids.md) explains.

### The list of open threads

Nobody keeps a list of threads by hand. The ledger (the state of a
project, made from its documents each time it is read) makes the list.
The open threads stand in its list "Waiting on principal", among the
other matters that wait on the principal. Each open thread stands
there with its priority and what waits on it, its first sentence and
its last dated paragraph. The page
[The ledger, made from the records](the-ledger.md) explains the
ledger.

## Why

Every thread is a file of its own, rather than a block in one shared
file, for three reasons:

- Two people working on different threads never conflict.
- Claude reads only the threads it needs.
- No merge need handle a block with an inner state.

The price is a directory of many small files. How files merge when
two people work on one project is explained on the page
[Working together on one project](working-together.md).

The rules of a thread stand in a skill of their own (the definition
behind the command `/thread`), not in the definition of the intent.
Because a thread is born outside the round of work on the intent
too, its rules cannot live in the intent's definition alone.

## A worked example

A generic thread, as its file might look after it was taken up once:

```markdown
---
id: THR.NNNN
concerns: intent
origin: the principal
owner: JDo
priority: high
blocks: the next approved version of the intent
status: open
---

Decide whether the review step needs a second reviewer before
approval. Today one reviewer reads each change, and two recent changes
reached approval with a gap nobody saw. The thread closes when the
intent says how many reviewers a change needs. Claude's view: a second
reviewer only for changes to the objective. Opened 2026-03-02.

2026-03-09: Two options were laid out, a second reviewer for every
change or only for the objective. The principal leans to the second;
open now is what counts as a change to the objective.
```

The header says what the thread concerns, that the principal raised
it, whose it is, that it is taken up early and that the next approved
version of the intent waits on it. The opening paragraph starts with
the matter in one sentence. The continuation says where the matter
stands and what is open now.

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

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
