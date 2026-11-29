---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 753580ae2f7c1cd3
inputs:
  - .claude/skills/work/SKILL.md
  - templates/work.md
  - templates/ledger.md#Work
---

# Work a work product

This page shows how you make an output of a project that takes work of
its own, such as a model, an analysis or a worked task, with `/work`.
It is for the principal, the person whose thinking is being forged. A
work product is two files in the project's `work/` folder: a
specification that holds the way and the why, and the file that holds
the content. What a work product is, and why it is neither an artefact
nor a render, is told in [The work product](../about/the-work-product.md).

## When to use it

- You want to see which work products a project has and in what state.
- You want to start a new work product or iterate the specification of
  one.
- You want the file made, or remade, from its specification.
- You have worked a file by hand and want it left alone.

## The command

```
/work [name] [slug]
```

Both arguments are optional. Without a slug Claude infers the project
from the conversation and asks when that is ambiguous. A typed example
with a placeholder:

```
/work market-model my-project
```

Bare `/work` lists the work products of the project. With a name it
works the specification of that work product and makes its file.

## What happens

Bare `/work`:

1. Claude remakes the ledger with its script and reads the Work table
   (see [Ledger](../reference/ledger.md)). It lists each work product
   with its file, its specification and the specification's version,
   its inputs, when it was made and its state: `current`, `stale` or
   `by hand`. You should now see one row per work product, and only a
   next step if the conversation suggests one.

`/work <name>`:

1. Claude looks for `work/<name>.spec.md`. If it does not exist, its
   birth is a step of its own and runs on your word. The specification
   is made from its template as version 0.1, and its history companion
   `work/<name>.spec.history.md` beside it. You should now see both
   files, and a Work row with Made `—` and the state `stale` until a
   record in the history says otherwise.
2. Claude reads the inputs the specification names, by ID and by path,
   as they stand. Where the intent is among them it reads the project's
   threads too. You should now see Claude name what it has read.
3. You work the specification with Claude in the way you choose: you
   hand the work over with a few sentences of what you want, or you find
   it together by interview. The specification cites its inputs and
   never copies them. Assumptions are kept as ASM items and open matters
   as TBC items, each open matter with an owner. The section `## Making`
   says how the file is made. You should now see a proposal, or the
   questions of the interview, one at a time.
4. Claude reflects the round back and writes once, on your word. The
   specification is rewritten for coherence, unused placeholders and the
   template's comments are removed, and records are appended to its
   history. Where a making stood before, one of them is the state
   record `stale`. Approval of the specification (version 1.0 and on)
   is your word. You should now see Claude name what was written and
   where.
5. On your word, in the same round or a later one, Claude makes the
   file `work/<name>.<ext>` as `## Making` says. The file carries of
   the specification only what `## Making` says it carries. The making
   is then recorded in the specification's history. You should now see
   the file, and its Work row reading `current`.
6. Claude remakes the ledger and ends by naming what was written, where,
   and what the Work row says.

### A file you have worked by hand

You may work the file by hand and not want it remade. Say so, and its
state is `by hand`, recorded in the specification's history. Claude
never remakes such a file on its own judgement: it names the file and
offers, and you decide.

A file by hand carries the states of the work and its wording. When you
change in it the way or the why, that is its task, its inputs, its
method or what it assumes, the change is carried into the
specification in the same round and written with it. The record in the
history names the change of the file.

### A file that is also a public article

Where `## Making` has a line `output: docs/articles/<name>.<ext>`, the
file is also meant to lie among the engine's articles. After the making:

1. Claude copies the file as it lies into the engine's public folder
   of articles.
2. It scans the copy for instance facts with
   `python scripts/docs-check.py --file <copy>`. A hit is said aloud
   and you judge it.
3. It renews the documentation's index so that it lists the article.
4. You read the file before the engine is saved.

You read the file first because the copy is public. Why a project's
file is made public there is told in
[The public folders of the engine](../about/the-public-folders.md).

## What you have afterwards

- `work/<name>.spec.md` and its history companion, the way, the why and
  the record of every making.
- `work/<name>.<ext>`, the content, named by the work alone.
- A Work row in the ledger that reads `current`, `stale` or `by hand`.
- For an article, the copy in the engine's folder of articles and the
  renewed index.

A conclusion of the work that is to hold goes into the intent first,
never only into the specification or the file. How that is done is told
in [Forge the intent](forge-the-intent.md).

## If something goes wrong

- The Work row reads `stale`: no record says the file is made from the
  current specification, or the specification has changed since. Work
  the specification, then have the file made.
- The row shows Made `—`: the file has not been made yet.
- The scan of an article copy reports a hit: Claude says it aloud and
  you judge it before anything is saved.
- A file you changed by hand differs from what the specification says:
  carry the change of the way or the why into the specification in the
  same round.

## A worked example

You want an analysis kept as a work product in a project `my-project`.

1. You type `/work market-model my-project`. No specification exists, so
   Claude proposes to create `work/market-model.spec.md` and its history
   companion, and you give your word. You should now see both files,
   and a Work row with Made `—` and the state `stale`.
2. You hand the work over with a few sentences. Claude reads the inputs,
   returns a proposal with what it assumed and what it chose, and you
   judge it. You should now see ASM items for the assumptions and a TBC
   item for what is open.
3. Claude reflects the round back. You say `write`, and the specification
   and its records are written.
4. You tell Claude to make the file. `## Making` names a spreadsheet, and
   Claude makes `work/market-model.xlsx` and records the making in the
   history. You should now see the Work row read `current`.
5. Later you change the file by hand and want it kept. You say so, and
   the row reads `by hand`.

## See also

- [The work product](../about/the-work-product.md): what a work product is and why it is neither an artefact nor a render.
- [The public folders of the engine](../about/the-public-folders.md): the engine's folder of articles and why a project's file is made public there.
- [Forge the intent](forge-the-intent.md): where a conclusion that is to hold goes.
- [Ledger](../reference/ledger.md): the Work table and its state words.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
