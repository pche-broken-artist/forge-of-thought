---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 188137cd028558d7
inputs:
  - .claude/skills/end/SKILL.md
  - scripts/forge-status.py
---

# End a session

`/end` is the command that tells you, before you close the command
line, whether anything would be lost. It is for the principal (the
person whose thinking is being forged) at the end of a working
conversation with Claude. It writes nothing and runs nothing but the
forge's own scripts. Every remedy it finds is an offer, never an
action.

## When to use it

Use it when you are about to stop working and want to be sure that
closing the command line loses nothing. State of the forge lives in
files, not in the conversation (see
[Documents and records](../about/documents-and-records.md)), so what
exists only in the conversation is exactly what a shutdown would
lose.

## The command

```
/end
```

## What happens

1. Claude says what lives only in this conversation: a round of work
   not yet written, verdicts of a walkthrough that are carried but not
   written, and anything it promised and has not done. It offers the
   write.

   You should now see a plain statement of what is held only in the
   conversation, or a statement that there is nothing, and the offer
   to write where there is something.

2. Claude runs the status script without the remote, so it touches no
   network. The script reports each repository of the forge (the
   engine and every project) as clean or with its unsaved changes.
   Claude names every repository that has unsaved changes and offers
   `/save`, which is described in [Save your work](save-your-work.md).

   You should now see each repository with unsaved changes named, and
   the offer of `/save` for them, or the word that all are clean.

3. Claude makes the project's ledger (the file that holds the state of
   the project, made fresh whenever it is read) and names the stale
   renders from its table of renders. It states them as a fact and
   makes no offer, because the renders belong to the release.

   You should now see the stale renders listed as they stand, or none.

4. Claude closes with one sentence. Either nothing lives only in this
   conversation and shutting the command line loses nothing, or the
   sentence is the list of what it would lose.

   You should now see that one closing sentence as the last line.

## What you have afterwards

You know whether the command line can be closed. Nothing has changed
on disk: the command only reports and offers. If you accept an offer,
the write or the save runs as its own command, on your word.

## A worked example

A conversation in which everything was written and saved ends like
this.

```
/end
```

Claude reports that no round is open and nothing is promised. The
status script shows the engine and the project `example-project` as
clean. The ledger names no stale render. Claude closes:

> Nothing lives only in this conversation; shutting the command line
> loses nothing.

In a conversation where a round was agreed but not written, the
closing sentence is instead the list, for example the round of
`example-project` not yet written and the unsaved changes of that
repository, each with its offer.

## See also

- [Save your work](save-your-work.md): the save it offers.
- [Documents and records](../about/documents-and-records.md): why state lives in files and never in the conversation.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
