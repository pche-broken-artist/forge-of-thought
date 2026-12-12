---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: aada5508bfb21dd5
inputs:
  - .claude/skills/work/SKILL.md
  - templates/work.md
  - templates/ledger.md#Work
---

# Work a work product

This page shows how to use `/work` to make an output of a project that has work of its own, such as a model, an analysis or a worked task. It is for the principal (whoever's thinking is being forged) who wants such an output made and kept in step with the reasons behind it. What a work product is, and why it is neither an artefact nor a render, is explained in [The work product](../about/the-work-product.md).

A work product is two files in the project's `work/` folder. The specification `work/<name>.spec.md` holds the way and the why. The file `work/<name>.<ext>` holds the content.

## When to use it

- You want a file whose content is work in its own right and is not generated from the chain.
- You want to see which work products the project has and whether each is current.
- You have worked a file by hand and want it kept as it is.

## The command

```
/work [name] [slug]
```

Bare, `/work` lists the project's work products. With a name, it works that product's specification and makes its file. The slug names the project; where the context makes it plain, it can be left out, and where it is ambiguous Claude asks.

```
/work <name> <slug>
```

## What happens

### Bare `/work`: the roster

1. Claude remakes the ledger with its script and reads the Work table.
   You should now see one line per work product: its file, its specification with its version, its inputs, when it was made and its state.
2. The state is one of three words (see [Ledger](../reference/ledger.md)):
   - `current`: the file stands as the specification's last making recorded it.
   - `stale`: the specification has changed since the making, or no making is recorded yet.
   - `by hand`: you worked the file by hand and it is not to be remade.

   You should now see the state of every product, and a next step only where the conversation suggests one.

### `/work <name>`: the specification and the file

1. If `work/<name>.spec.md` does not exist, Claude asks first. Its birth is a step of its own that runs on your word.
   On your word it creates the specification from its template as version 0.1, with its history companion beside it.
   You should now see the two new files in `work/`.
2. Claude reads the inputs the specification names, as they stand. Where the intent is among them, it reads the project's threads too.
3. You work the specification with Claude. You choose the way: hand it over with a few sentences of what you want, or have it found together by interview.
   The specification names its sources and never copies them. It has these sections:
   - Task
   - Inputs
   - Method
   - Assumptions, kept as ASM items
   - Open, kept as TBC items, each with an owner
   - Making, which says how the file is made from the specification

   You should now see a specification that Claude has reflected back to you.
4. Claude writes once per round, on your word. It rewrites the specification for coherence, removes the template's unused placeholders and comments, and appends the records to the history companion.
   Where a making stood before, a record marks the product `stale`. Approval of the specification (version 1.0 and on) is your word alone.
   You should now see the specification written and the history extended.
5. On your word, in the same round or a later one, Claude makes the file as `## Making` says: `work/<name>.<ext>`. The file carries of the specification only what `## Making` says it carries. The making is then recorded in the specification's history.
   You should now see the file in `work/`, and the Work table reading `current` for it.
6. Claude remakes the ledger and ends by naming what it wrote, where, and what the product's row says.

### A file for the public folder of articles

Where `## Making` holds a line `output: docs/articles/<name>.<ext>`, the file is also meant to lie among the engine's articles (see [The public folders of the engine](../about/the-public-folders.md) for why a project's file is made public there). Then, after the making:

1. Claude copies the file as it lies into the engine's folder of articles.
2. It scans the copy for instance facts with `python scripts/docs-check.py --file <copy>`. A hit is said aloud for you to judge.
3. It renews the documentation's index so that it lists the article.
4. You read the file before the engine is saved.

You should now see the article in the index and the scan's result in the conversation.

### A file you have worked by hand

A file you have worked by hand and do not want remade is `by hand` on your word. Claude never remakes it on its own judgement: it names the file and offers.

The file carries its own states and wording. A change of the way or the why made in it is carried into the specification in the same round. That covers a change of its task, its inputs, its method or what it assumes. The record in the specification's history names the change of the file.

## What you have afterwards

- A specification `work/<name>.spec.md` with its history companion.
- A file `work/<name>.<ext>`, made from it or kept by hand.
- A Work row in the ledger that reads `current`, `stale` or `by hand`.
- Where `## Making` named an output, a copy among the engine's articles and an index that lists it.

A conclusion that is to hold does not stay in the specification or the file. It goes into the intent first: see [Forge the intent](forge-the-intent.md).

## If something goes wrong

- The Work row reads `stale`: the specification has changed since the file was made, or no making is recorded yet. Ask for the file to be made again.
- The scan of an article copy reports a hit: Claude says it aloud and you judge it. Nothing is published before you have read the file.
- A file you worked by hand is out of step with its specification: carry the change of the way or the why into the specification in the same round.

## A worked example

You ask for a new work product in the project `<slug>`:

```
/work <name> <slug>
```

1. No specification exists, so Claude proposes to create it and its history. You agree. You should now see `work/<name>.spec.md` at version 0.1.
2. You hand over a few sentences of what you want. Claude works the specification from them and returns a proposal with its assumptions listed. You answer, and Claude reflects the round back.
3. You say to write. You should now see the specification rewritten and its history extended.
4. You say to make the file. Claude makes `work/<name>.<ext>` as `## Making` says and records the making. You should now see the Work row for `<name>` reading `current`.
5. Later you change the specification. The row reads `stale` until the file is made again.

## See also

- [The work product](../about/the-work-product.md): what a work product is and why it is neither an artefact nor a render.
- [The public folders of the engine](../about/the-public-folders.md): the engine's folder of articles and why a project's file is made public there.
- [Forge the intent](forge-the-intent.md): where a conclusion that is to hold goes.
- [Ledger](../reference/ledger.md): the Work table and its state words.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
