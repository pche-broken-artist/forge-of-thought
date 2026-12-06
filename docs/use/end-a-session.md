---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 84fcd76e4d69fdac
inputs:
  - .claude/skills/end/SKILL.md
  - scripts/forge-status.py
  - templates/ledger.md#Renders
  - .claude/skills/render/SKILL.md
---

# End a session

`/end` is the command that tells you what shutting the command line
would lose. It is for the principal (the person whose thinking is
forged) at the end of a working session, before closing the window.
A session is one run of Claude in the command line, and Claude is the
assistant that works with you there.

## When to use it

Use it when you are about to stop working. It writes nothing and runs
nothing but its own scripts, so it is safe to run at any moment. Every
remedy it finds is an offer, never an action.

## The command

```
/end
```

## What happens

1. Claude says what lives only in this conversation: a round of work
   not yet written to a file, verdicts carried but not written, and
   anything it promised and has not done. It offers the write.

   You should now see a list of what exists only in the conversation,
   with the offer to write it, or a statement that there is nothing.

2. Claude runs the status script without the remote, so no network is
   touched. It names every repository with unsaved changes and offers
   [`/save`](save-your-work.md).

   You should now see each repository with its unsaved files, or the
   word "clean" for those with nothing to save.

3. Claude remakes the project's ledger (the file that holds the state
   of a project, made at read time from its documents). From the
   ledger's Renders table it names the renders that are stale. It
   states this as a fact and makes no offer, because the renders are
   made by the release.

   A render is stale when any version cited in its own provenance
   front-matter differs from the current version of that file, or a
   cited file no longer exists. The definition is on
   [Render provenance](../reference/render-provenance.md).

   You should now see the names of the stale renders, or none.

4. Claude closes with one sentence. Either nothing lives only in this
   conversation and shutting the command line loses nothing, or the
   list of what it would lose.

   You should now see that one closing sentence.

## What you have afterwards

You know whether you can close the command line. If the closing
sentence says nothing is lost, you can. If it lists something, the
list says what to write or save first. `/end` has changed no file
itself, but for the remade ledger, which is never kept in git.

## A worked example

A round on a project called `my-project` has been discussed and
agreed, but not written.

```
/end
```

Claude answers along these lines:

- In the conversation only: the round on the intent, with two
  verdicts carried. Shall I write it?
- Unsaved changes: `my-project` has two changed files. Shall I run
  `/save`?
- Stale render: `renders/summary.md`. Nothing is offered for it.
- Closing: shutting the command line would lose the round on the
  intent and the two changed files.

After you write the round and save, running `/end` again closes with:
nothing lives only in this conversation and shutting the command line
loses nothing.

## See also

- [Save your work](save-your-work.md): the save it offers.
- [Render provenance](../reference/render-provenance.md): the
  provenance of a render and the one definition of stale.
- [Documents and records](../about/documents-and-records.md): why
  state lives in files and never in the conversation.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
