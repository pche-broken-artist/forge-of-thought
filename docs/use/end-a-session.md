---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 359552dfd7df6bf0
inputs:
  - .claude/skills/end/SKILL.md
  - scripts/forge-status.py
  - templates/ledger.md#Renders
  - .claude/skills/render/SKILL.md
---

# End a session

`/end` is the command that tells you, before you close the command line, what a shutdown would lose. It is for the principal (the person whose thinking is being forged) at the end of a working session (one run of Claude in the command line).

## When to use it

Use it when you are about to stop work and want to know that nothing is lost. It checks three places: the conversation, the repositories and the renders. Terms of the forge are explained in the [Glossary](../reference/glossary.md).

## The command

```
/end
```

## What happens

1. Claude says what lives only in this conversation. That is a round of work not yet written to a file, verdicts carried but not written, and anything it promised and has not done. It offers the write. You should now see a list of those things, or a statement that there are none, and the offer to write.
2. Claude runs the status script without the remote, so no network is touched. It names every repository with unsaved changes and offers `/save`, which is described in [Save your work](save-your-work.md). You should now see each repository named with its unsaved files, or the word "clean" where there are none.
3. Claude remakes the project's ledger (the table of the project's state, made from its documents and never edited by hand). It names the stale renders from the ledger's Renders table, as a fact and with no offer, because regenerating renders belongs to the release. A render is stale when a version cited in its provenance front-matter differs from the current version of that file, or when a cited file no longer exists. The definition is explained on [Render provenance](../reference/render-provenance.md). You should now see the stale renders named, or no render named.
4. Claude closes with one sentence. Either nothing lives only in this conversation and shutting the command line loses nothing, or the list of what it would lose. You should now see that sentence.

The command writes nothing itself. It runs nothing but its scripts, and every remedy is an offer that waits for your word.

## What you have afterwards

You know what a shutdown would lose, and you have the offers to write and to save in front of you. Why state lives in files and never in the conversation is explained in [Documents and records](../about/documents-and-records.md).

## A worked example

The closing in a case where one round is unwritten and one repository holds unsaved changes:

```
/end
```

- Claude says that one round of the intent is carried in the conversation only, with two verdicts, and offers the write.
- The status script names the repository `<slug>` with two changed files, and Claude offers `/save`.
- The ledger shows one stale render, `renders/<recipe>.md`, named as a fact.
- Claude closes: shutting the command line now would lose the unwritten round and the two unsaved files of `<slug>`.

After you confirm the write and run `/save`, a second `/end` closes with: nothing lives only in this conversation and shutting the command line loses nothing.

## See also

- [Save your work](save-your-work.md): the save it offers.
- [Render provenance](../reference/render-provenance.md): the provenance of a render and the one definition of stale.
- [Documents and records](../about/documents-and-records.md): why state lives in files and never in the conversation.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
