---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: c84b43d75c846092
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
This page is for whoever works with threads or weighs how the forge
keeps open matters: it says what a thread holds and does not hold, how
it lives, and why every thread is a file of its own. The terms of the
forge are in the [Glossary](../reference/glossary.md).

## What it is

A thread may be a task, a question, a decision to make or an idea. The
forge does not ask which.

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
- an unfinished conversation;
- Claude's view, marked as its own.

A thread does not hold:

- a second matter: it is a thread of its own;
- what has been decided: it goes into the document the thread
  concerns;
- the text of a source (an external document the project keeps): it
  is cited by path;
- its origin a second time: the header says it;
- the thing being made, such as a brief, a specification or a
  document: it lives in its own file, and the thread points there.

A thread may concern an artefact (a document of the project's chain,
such as [The intent](the-intent.md)). It may as well concern a recipe
(how an output is made), a work product or any other document of the
project.

The intent and the threads divide the work between them. The intent
says what holds. The threads say what is being worked.

## How it works

### The file and its header

Every thread is a file of its own in the project's directory
`threads/`, named by its number. It has no title. The header of the
file is the state of the thread:

| Field | What it says |
|---|---|
| `id` | the number of the thread |
| `concerns` | what the thread concerns: an artefact by its name or another document of the project by its path, several where several |
| `origin` | where it came from: the principal (the person whose thinking is forged), which is the default, a document by its path, or Claude's synthesis |
| `owner` | whose it is: the handle of whoever opened it, changed when the thread is handed over |
| `priority` | `high`, `medium` or `low` |
| `blocks` | what waits on the thread, in free words; present only where something does |
| `status` | `open` or `closed` |

The priority says when the matter is taken up. It does not say how
much an item binds.

A thread without a priority is read as medium. A thread without an
owner is read as owner not said. Neither is a finding (a reviewer's
result).

The owner is the handle the instance (one installation of the forge)
gives its principal. It is never the git identity.

### The body

The body of a thread has three parts:

- the opening: the matter in one whole sentence, what is known of it,
  what is to be settled and what will close the thread, with Claude's
  view where it has one and the date of opening;
- the continuations: one dated paragraph each time the thread is taken
  up, saying where the matter stands and what is open now;
- the closing: a last dated paragraph, saying how the matter ended and
  where what was decided now stands.

### The life of a thread

A thread is born on the principal's command only, whatever the matter
came from: the principal's own word, a document or Claude's synthesis.
Claude may say that a matter deserves a thread. It never opens one on
its own judgement. The command is `/thread`, described in
[Set a matter aside as a thread](../use/set-a-matter-aside.md).

While it is open, a thread is rewritten freely, its header too. The
header changes on the principal's word. Claude may propose a change of
priority or a closing, but it does neither on its own judgement.

A thread has no version and no history of its own. Its birth and its
closing are records in the history of the intent (the append-only file
of what changed in it and why). While the project has no intent, they
are records in the history of its brief. Not every saving of the
thread's debate is recorded.

When a matter is settled, what was decided is first written where it
belongs, so that nothing decided stays in the closed thread alone. Then
the thread is closed. A closed thread is immutable and is the archive.
A matter that returns is a new thread citing the old one.

A thread is never moved, renamed or deleted. The one exception is a
number taken twice at a merge, settled as
[Stable IDs](stable-ids.md) says.

### The list

Nobody keeps a list of the open threads. The ledger (the record of a
project's state, made at the moment it is read) makes it from the
files: [The ledger, made from the records](the-ledger.md).

## Why

**A file for each thread.** The alternative was one file with a block
for each thread. Separate files were chosen for three reasons:

- two people on different threads never conflict;
- Claude reads only the threads it needs;
- no merge need handle a block with an inner state.

The price is a directory of many small files. How files merge when two
people work is on
[Working together on one project](working-together.md).

**The handle as the owner.** A project outside git has no git
identity. A git identity would also put a name and an address into a
public file.

**A missing field is read, not reported.** In this way no project need
be migrated, and nobody's work stops. The price is a ledger that shows
medium on threads nobody has sorted.

**A skill of its own for the rules.** The alternative was to keep the
rules of a thread in the definition of the intent (the file that says
what the intent is and how it is found). They stand in a skill of their
own (a file that tells Claude how a command runs). The reason is that a
thread is also born outside the round in which the intent is worked.

## A worked example

A project prepares a move to a new booking tool. A question comes up
that cannot be settled yet, and the principal has it set aside. The
thread, once it has been taken up again for the first time:

```
---
id: THR.0010
concerns: intent
origin: the principal
owner: JDo
priority: high
blocks: the assignment
status: open
---

Who may cancel a booking made by somebody else is not settled. Today
the front desk cancels on a telephone call, and nothing is written
down. To be settled: whether the team lead may cancel too. The thread
closes when the intent says who may. Claude's view: the right to
cancel should go with the right to book for others. Opened
2030-03-04.

2030-03-11: The front desk was asked and wants to keep the right. Two
proposals await a decision: the front desk alone, or the front desk and
the team lead. Open now: the principal's choice between them.
```

The header says that the matter concerns the intent, that the
assignment waits on it and that it is to be taken up early. The opening
sentence stands alone, since the ledger prints it. The ledger also
prints the last continuation. The choice itself will not be kept here.
It goes into the intent, and the thread then closes with a last
paragraph that points there.

## See also

- [Set a matter aside as a thread](../use/set-a-matter-aside.md): the
  command `/thread`, which lists, bears and takes up threads.
- [The intent](the-intent.md): the intent, which says what holds while
  the threads say what is being worked.
- [The ledger, made from the records](the-ledger.md): the ledger, whose
  Waiting list is made from the open threads.
- [Working together on one project](working-together.md): how files
  merge when two people work on one project.
- [Stable IDs](stable-ids.md): how a number taken twice is settled.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
