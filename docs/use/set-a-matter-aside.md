---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: d5a7096af2b72de0
inputs:
  - .claude/skills/thread/SKILL.md
  - templates/thread.md
  - templates/ledger.md#Waiting on principal
---

# Set a matter aside as a thread

`/thread` sets one matter of a project aside to be taken up later, lists
what is open and takes a set-aside matter up again. This page is for
you as the principal, the person whose thinking is being forged. A
[thread](../about/threads.md) is one matter: a task, a question, a
decision to make or an idea. The forge does not ask which. Terms of the
forge are explained in the [glossary](../reference/glossary.md).

## When to use it

- You want to keep a matter without working it now.
- You want to see what is open in a project.
- You want to continue a matter you set aside earlier.

## The command

```
/thread [text | <ID>] [slug]
```

The slug is the project, given last. Without it, Claude uses the
project in context and asks only if that is ambiguous. `<ID>` stands
for the number of a thread.

One line that can be typed as it stands, to see the open threads:

```
/thread my-project
```

## What happens

### Bare: the open threads

1. Claude remakes the ledger. The ledger is the state of the project,
   made from its documents at the moment it is read.
2. Claude prints the open threads from it, in the ledger's order, which
   is the order of its list "Waiting on principal"
   (see the [Ledger](../reference/ledger.md)).

You should now see the open threads, one line each. Nothing is written.

### With a text: the birth

1. Claude looks whether the project already has an open thread on the
   matter. Where it has, Claude says so and proposes a continuation of
   that thread instead. A closed thread on the matter is cited by the
   new one.
2. Otherwise Claude drafts the thread whole from what you said and
   shows it once. The draft holds:
   - the matter
   - what is known of it
   - what will close it
   - what it concerns
   - where it came from
   - its priority
   - what waits on it
3. What you said is taken as said. What you did not say, Claude
   proposes and marks as its proposal. The priority and what waits on
   the thread are among these.
4. Claude asks a question only where the matter itself is unclear, never
   on the form.
5. The draft closes with the verdict line, the one-letter choice of a
   [walkthrough](walk-through-a-list.md):
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`.
6. On `accept`, Claude writes the thread as shown: a file of its own in
   `threads/`, under the next free number. The birth is recorded in the
   history of the intent, or of the brief while the project has no
   intent.

You should now see the name of the new thread file.

An input that holds several matters is shown as several threads in the
one draft.

A thread is born on your command only. Its source can be:

- your own word
- a document you name
- Claude's synthesis, when you ask for it

A thread from an issue or a discussion of the project's GitHub
repository is opened after that issue is registered as a source, as
[Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)
describes. Its origin is then the path of that file.

Claude may say that a matter deserves a thread. It drafts one when you
say so.

### With an ID: the thread taken up

1. Claude reads the thread and says where the matter stands and what is
   open now.

   You should now see that statement.

2. The work runs as the matter needs. Where it changes an artefact, a
   recipe or a work product, the change goes through that document's own
   command. A common case is a round of
   [the intent](forge-the-intent.md).
3. At the end, on your word, one of two things happens:
   - What was reached is saved into the thread as one dated paragraph.
   - The thread is closed. What was decided is written first where it
     belongs, so that nothing decided stays in the closed thread alone.

You should now see the dated paragraph in the thread file, or the thread
marked closed.

## What you have afterwards

- A thread file in `threads/`, with a header (what it concerns, where it
  came from, whose it is, its priority, what waits on it, whether it is
  open) and a body that starts with the matter in one whole sentence.
- Each continuation is one dated paragraph.
- A closed thread ends with a last dated paragraph that says how the
  matter ended and where what was decided now stands. The closed file is
  never changed again. A matter that returns is a new thread citing the
  old one. The closing is recorded in the history like the birth.
- The open threads are what [the map of a project](see-where-a-project-stands.md)
  shows: those something waits on, and the high ones; the rest are
  counted.

## What Claude keeps and what it leaves to you

Claude keeps the form of a thread by itself and asks nothing about it.
When it sees that a thread is settled, that what waited on it is done,
or that its priority no longer fits what you say, it says so once and
proposes the change. It never closes a thread, changes its priority or
sorts the threads on its own judgement. The header changes on your word.

A thread without a priority is read as medium. A thread without an owner
is read as owner not said. Neither is a defect.

## If something goes wrong

- If the project is ambiguous, Claude asks which one you mean. Give the
  slug last in the command.
- If two threads carry one number, the younger is renumbered by the
  forge. The details belong to the forge's conventions.
- The skill states no other stop condition and prints no error messages
  of its own for this command.

## A worked example

Birth from one sentence, in the project `my-project`:

```
/thread Decide whether the pilot runs in one region or two
```

Claude finds no open thread on the matter and shows one draft:

```
Concerns: intent
Origin: the principal
Priority: medium (my proposal)
Waits on it: nothing (my proposal)

Decide whether the pilot runs in one region or two. The pilot is
planned but its scope is not fixed. The thread closes when the scope
is decided and written into the intent. Opened <date>.

(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

You answer `a`. Claude writes the thread into `threads/` under the next
free number and records the birth.

Later, the thread taken up:

```
/thread <ID> my-project
```

Claude reads the thread and says that the scope question is open and
that nothing has been decided yet. You work it, perhaps in a round of
the intent. At the end you say to save: Claude adds one dated paragraph
to the thread. Or you say to close: the decision is written into the
intent first, then the thread gets its last dated paragraph and is
marked closed.

## See also

- [Threads](../about/threads.md): what a thread is, what it holds and does not, and why threads are files of their own.
- [See where a project stands](see-where-a-project-stands.md): the `/forge` map, which names the threads something waits on and the high ones and counts the rest.
- [Forge the intent](forge-the-intent.md): the round of the intent a thread is often taken up in.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): how an issue or a discussion is registered before a thread is opened from it.
- [Walk through a list](walk-through-a-list.md): the verdict line the draft of a thread closes with.
- [Ledger](../reference/ledger.md): the list "Waiting on principal" the open threads are printed from, and its order.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
