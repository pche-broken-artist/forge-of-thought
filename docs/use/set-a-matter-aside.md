---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 79630eb94671580c
inputs:
  - .claude/skills/thread/SKILL.md
  - templates/thread.md
  - templates/ledger.md#Waiting on principal
---

# Set a matter aside as a thread

This page shows how you set a matter of a project aside with
`/thread`, see which matters are open and take one up again. It is
for the principal, the person whose thinking is forged, who has a
matter that cannot be settled now and must not be lost. A thread is
one such matter: a task, a question, a decision to make or an idea.
The forge does not ask which it is. To see what a thread is and why
it is a file of its own, read [Threads](../about/threads.md).

## When to use it

- A matter turns up in a conversation and is not for this round.
  You set it aside and take it up later.
- You want to see what is still open in a project.
- You return to a matter you set aside and want to work on it.
- A matter you set aside is settled and you want it closed.

## The command

```
/thread [text | THR.NNNN] [slug]
```

The slug names the project and stands last. Without it the project
in context is used, and where that is ambiguous Claude asks.

The three forms:

- Bare, `/thread`: lists the open threads.
- With a text, `/thread <the matter in your words>`: the birth of a
  thread.
- With an ID, `/thread THR.NNNN`: that thread taken up.

A line that can be typed as it stands:

```
/thread decide how the weekly report is shared <slug>
```

## What happens

### Bare: see what is open

1. Claude remakes the ledger, the file that holds the state of the
   project and is made fresh at every reading, and prints the open
   threads from it.

   You should now see the open threads in the ledger's order:
   those something waits on first, then by priority, each with its
   first sentence and its last dated paragraph. Nothing is
   written. The list is the Waiting list described in
   [Ledger](../reference/ledger.md).

### With a text: the birth

1. Claude looks whether the project already has an open thread on
   the matter.

   You should now see either a proposal to continue that thread,
   decided on the same verdict line as below, or the next step.
   A closed thread on the matter is cited by the new thread.

2. Claude drafts the thread whole from what you said and shows it
   once. The draft holds:

   - the matter
   - what is known of it
   - what will close it
   - what it concerns
   - where it came from
   - its priority
   - what waits on it

   What you said is taken as said. What you did not say Claude
   proposes, the priority and what waits on it among it, and marks
   as its proposal. It asks a question only where the matter itself
   is unclear, never about the form.

   You should now see the draft, closed with the verdict line
   `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`, the line
   described in [Walk through a list](walk-through-a-list.md).

3. You answer. With `accept` Claude writes the thread as shown, a
   file of its own in `threads/` under the next free number.

   You should now see the new file in `threads/`. The birth is
   recorded in the history of the intent, or in that of the brief
   while the project has no intent.

An input that holds several matters is shown as several threads in
the one draft.

A thread is born on your command only. It can come from your own
word, from a document you name, or from Claude's synthesis when you
ask for it. Claude may say that a matter deserves a thread. It
drafts one when you say so.

A thread from an issue or a discussion of the project's GitHub
repository is opened after that issue is registered as a source, as
[Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)
describes. The thread's origin is then the path of that file.

### With an ID: take a thread up

1. Claude reads the thread and says where the matter stands and
   what is open now.

   You should now see a short account of the state of the matter.

2. The work runs as the matter needs, often as a round of the
   intent ([Forge the intent](forge-the-intent.md)). Where the work
   changes an artefact, a recipe or a work product, it goes through
   that document's own command.

3. At the end, on your word, one of two things happens:

   - What was reached is saved into the thread as one dated
     paragraph, and the thread stays open.
   - The thread is closed. What was decided is written first where
     it belongs, so that nothing decided stays in the closed thread
     alone. Then the thread gets a last dated paragraph saying how
     the matter ended and where what was decided now stands, and
     its status becomes `closed`.

   You should now see the new paragraph in the thread, and for a
   closing, the status `closed`. The closing is recorded in the
   history of the intent, or in that of the brief while the project
   has no intent.

## What you have afterwards

Each thread is one file in `threads/`. Its header says what it
concerns, where it came from, whose it is, its priority, what waits
on it where something does, and whether it is open. Its text holds
the matter in a first whole sentence, what is known of it, and one
dated paragraph for each time it was taken up.

An open thread may be rewritten freely, its header too. A closed
thread is never changed again. What returns is a new thread that
cites the old one.

The `/forge` map names the threads something waits on and the high
ones, and counts the rest. See
[See where a project stands](see-where-a-project-stands.md).

## How Claude keeps the threads

Claude keeps the form of a thread by itself and asks nothing about
it. When it sees that a thread is settled, that what waited on it is
done, or that its priority no longer fits what you say, it says so
once and proposes the change. It never closes a thread and never
changes its priority on its own judgement. It never sorts the
threads either. The header changes on your word.

A thread without a priority is read as medium. A thread without an
owner is read as owner not said. Neither is a defect.

## If something goes wrong

- The project is ambiguous: Claude asks which one you mean. Give
  the slug last.
- The matter is unclear: Claude asks about the matter. It does not
  ask about the form.
- Two threads got the same number: one is renumbered with a record.
  That is the one case where a thread's number changes; it is not
  done by hand.
- A thread you want to change is closed: it cannot be. Open a new
  thread that cites the closed one.

## A worked example

A birth from one sentence, with a placeholder project:

```
/thread we should decide whether the onboarding notes become a
guide or stay a checklist <slug>
```

Claude finds no open thread on the matter and shows one draft:

```
Thread (new)
  matter:     Decide whether the onboarding notes become a guide
              or stay a checklist.
  known:      The notes exist as a list of steps; whether they
              need explanation is not said.
  closes when: the form is chosen and the choice is written into
              the intent.
  concerns:   intent
  origin:     the principal
  priority:   medium (my proposal)
  blocks:     nothing (my proposal)

(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
```

You answer `a`. Claude writes the thread to `threads/` under the
next free number and records the birth.

Later you take it up:

```
/thread <ID> <slug>
```

Claude reads the thread and says where the matter stands: the notes
are a checklist, and what is open is whether a reader needs the
reasons beside each step. You work the question through. At the end
you say the form is chosen. Claude first writes the decision into
the intent, then adds the last dated paragraph to the thread, which
says the matter ended with a guide and where that now stands, and
sets the status to `closed`.

## See also

- [Threads](../about/threads.md): what a thread is, what it holds and
  does not, and why threads are files of their own.
- [See where a project stands](see-where-a-project-stands.md): the
  `/forge` map, which names the threads something waits on and the
  high ones and counts the rest.
- [Forge the intent](forge-the-intent.md): the round of the intent a
  thread is often taken up in.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md):
  how an issue or a discussion is registered before a thread is
  opened from it.
- [Walk through a list](walk-through-a-list.md): the verdict line the
  draft of a thread closes with.
- [Ledger](../reference/ledger.md): the Waiting list the open threads
  are printed from, and its order.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
