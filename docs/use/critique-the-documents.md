---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 716fb08d877e6266
inputs:
  - .claude/skills/critique/SKILL.md
  - .claude/skills/critic-contract/SKILL.md#Output
---

# Critique the documents

`/critique` runs a critic lens, an isolated reviewer that judges the
quality of a project's documents. This page is for the principal (the
person whose thinking is being forged) who wants such a review of a
project, of one artefact or of one file.

A lens judges how well a document is made, never what it says. The
substance of the thinking is not its business. What the critic is and
why it is blind to substance is explained on
[The critic](../about/the-critic.md).

## When to use it

- You want to know how a project's documents stand as documents.
- You have changed an artefact and want it read again by a lens.
- You do not know which lens fits and want the roster with a
  recommendation.

## The command

```
/critique essence my-project
```

The general form is `/critique [lens] [artefact|path] [slug]`. Every
part is optional.

- Bare `/critique` lists the lenses and recommends the one that fits
  the project's state. The recommendation is never a gate. The lenses
  of today are on [Critic lenses](../reference/critic-lenses.md).
- With a lens, the review runs.
- The target narrows the run. It is either an artefact, named as
  `/forge` names it, or any file of the project by its path. A file
  is read with the chain around it. Without a target the whole chain
  is read.
- The slug names the project. Where it can be inferred from the
  conversation, Claude infers it, and where it is ambiguous Claude
  asks.

Every run is your word. No lens runs at a save, and a release offers
a lens only as its own page says, on
[Release a version](release-a-version.md).

## What happens

1. Claude makes the project's ledger first. The ledger is the file
   that holds the state of the project, made from its documents at
   the moment it is read.

   You should now see the ledger remade, so that the reviewer reads a
   current file.

2. Claude starts one subagent (an isolated reviewer that sees nothing
   of your conversation) for the lens. It is given only the project
   and the target. The subagent reads the documents and judges their
   quality through its lens.

   You should now see the review running; the subagent writes no
   file.

3. The report comes back with its findings unnumbered. Claude gives
   each new finding its identifier and files the report in
   `reviews/` under a dated name that a script completes. A finding
   that has become obsolete is settled at the walkthrough.

   You should now see a new report in the project's `reviews/`
   folder.

4. Claude shows you the delta summary in the conversation language:
   the new findings with their severity, those verified resolved,
   those still open, those newly obsolete, and what awaits your
   verdict. For the lens `essence`, the distillations come first,
   because the findings rest on them.

   You should now see the summary and the offer of a walkthrough.

5. Claude offers a walkthrough of the open findings. A walkthrough is
   a list worked one item per message, each closed by a verdict line;
   how it runs is on [Walk through a list](walk-through-a-list.md).
   The verdict `accept` means an iteration of the artefact concerned,
   through `/forge`. The other verdicts are the walkthrough's. If you
   decline the walkthrough, the findings wait.

   You should now see the first finding, or the findings left
   waiting.

## What you have afterwards

- A filed, dated report in the project's `reviews/` folder. It is
  never edited afterwards.
- Each new finding carries an identifier of its own.
- Findings that await your verdict, or the verdicts you gave.

## If something goes wrong

The inputs record no stop condition and no message of the command
beyond the two cases above: an ambiguous project, which Claude asks
you about, and a declined walkthrough, after which the findings wait.

## A worked example

You have changed the intent of a project called `my-project` and want
to know how it reads.

1. You type `/critique` and read the roster. Claude recommends a lens
   by the state of the project.
2. You type `/critique essence intent my-project`.
3. Claude remakes the ledger and starts the reviewer on the intent.
4. The report is filed in `reviews/` and Claude shows the delta
   summary, the distillations first.
5. You accept the offer of a walkthrough, answer `accept` on the
   first finding, and Claude iterates the intent through `/forge`.

## See also

- [Critic lenses](../reference/critic-lenses.md): the lenses of today.
- [Walk through a list](walk-through-a-list.md): settling the
  findings one by one.
- [Release a version](release-a-version.md): the release, which
  offers the lens `essence` once.
- [The critic](../about/the-critic.md): what the critic judges and
  why it is blind.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
