---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: c98c2e0e72532b02
inputs:
  - .claude/skills/end/SKILL.md
  - scripts/forge-status.py
---

# End a session

`/end` is the command that tells you, before you close the command
line, what a shutdown would lose. This page is for you as the
principal (the person whose thinking is being forged) when you are
about to stop working and want to know that nothing is left only in
the conversation.

## When to use it

Use it at the end of a working session, before you close the command
line. A conversation is not stored by the forge: what matters lives in
files (see [Documents and records](../about/documents-and-records.md)),
so a round that was agreed but never written is gone when the session
ends. For any term of the forge you meet here, the
[Glossary](../reference/glossary.md) has one line.

## The command

```
/end
```

The command writes nothing. It runs nothing but its own scripts, and
every remedy it finds is an offer that waits for your word.

## What happens

1. Claude says what lives only in this conversation. That covers a
   round of work that is not yet written, verdicts that are carried
   and not yet written, and anything Claude promised and has not done.
   If there is such a round, it offers the write.

   You should now see a list of what is only in the conversation, or a
   statement that there is nothing.

2. Claude runs the status script without the remote, so no network is
   touched. It names every repository with unsaved changes and offers
   `/save` for them (see [Save your work](save-your-work.md)).

   You should now see, for each repository, either the changed files
   or the line "clean - nothing to save".

3. Claude remakes the project's ledger (the file that holds the state
   of the project, made from its documents each time it is read). From
   its table of renders it names every render that is stale, as a fact.
   It makes no offer here, because renders belong to the release.

   You should now see the stale renders named, or none.

4. Claude closes with one sentence. Either nothing lives only in this
   conversation and shutting the command line loses nothing, or the
   list of what it would lose.

   You should now see that one closing sentence.

## What you have afterwards

You have a clear answer to one question: is it safe to close the
command line. Nothing has been changed by the command. If the answer is
a list, the offers of the first two steps are what you decide on: the
write of an open round and `/save` of unsaved changes.

## If something goes wrong

- A repository may show a change in progress, with files in conflict.
  The status script then says so and points to the step of a conflict
  before a save. Settle that step first.
- A repository may show "not under git". Nothing is reported as
  unsaved for it, and `/end` can say nothing of it.
- If the status script says the registration is missing, it names what
  is missing and tells you to run `/setup`.

## A worked example

The closing when everything is safe:

> Nothing lives only in this conversation; shutting the command line
> loses nothing.

The closing when something would be lost:

> Shutting the command line now would lose: the round on
> `<slug>` that is agreed but not written, and the unsaved changes in
> the project `<slug>`.

## See also

- [Save your work](save-your-work.md): the save it offers.
- [Documents and records](../about/documents-and-records.md): why state lives in files and never in the conversation.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
