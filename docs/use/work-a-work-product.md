---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 1bcdc1a37f3c3062
inputs:
  - .claude/skills/work/SKILL.md
  - templates/work.md
  - templates/ledger.md#Work
---

# Work a work product

This page shows how you make an output of a project that needs work
of its own, such as a model, an analysis or a worked task, with
`/work`. It is for the principal (whoever's thinking is being
forged), who works the output together with Claude. A work product is
two files in the project's `work/` folder: a specification that holds
the way and the why, and the file that holds the content. What a work
product is, and why it is neither an artefact nor a render, is
explained in [The work product](../about/the-work-product.md).

## When to use it

- You want an output that is neither a document of the chain nor a
  render, and that takes work of its own to make.
- You want to see which work products a project has and whether each
  file still matches its specification.
- You have worked a file by hand and want the forge to leave it alone.

## The command

```
/work [name] [slug]
```

Both arguments are optional. Without `name` the command lists the
work products. With `name` it works that product. The slug names the
project; where the conversation does not make it clear, Claude asks.

## What happens

### Bare: the roster

1. Claude remakes the project's ledger (the single record of state,
   built from the documents) with `python scripts/forge-ledger.py
   <slug>`.
2. It reads the ledger's Work table and lists each work product.

You should now see, for each work product, its file, its
specification with the version, its inputs, when it was made and its
state. The state is one of three words:

- `current`: the file was made from the specification as it stands.
- `stale`: the file has not been made yet, or the specification has
  changed since.
- `by hand`: you have worked the file by hand and it is not to be
  remade.

The table and its words are described in
[Ledger](../reference/ledger.md). Claude recommends a next step only
where the conversation suggests one.

### With a name: the specification

1. If `work/<name>.spec.md` does not exist, Claude asks first. On your
   word it creates the specification from its template as version
   0.1, together with its history companion
   `work/<name>.spec.history.md`.

   You should now see the new specification in the Work table, with
   Made `—` and the state `stale`.

2. Claude reads the inputs the specification names, as they stand. The
   intent and the project's threads are among them where the
   specification names them.

3. You work the specification with Claude, in the way you choose:
   handed over with a few sentences of what you want, or found
   together by an interview. The specification cites its inputs and
   never copies them. Its sections are:

   - Task: what is asked, for whom, and what the file is to show.
   - Inputs: items by ID and files by path.
   - Method: how the work is done.
   - Assumptions: items numbered ASM.
   - Open: matters numbered TBC, each with an owner and what would
     close it.
   - Making: how the file is made from the specification.

4. Claude reflects the round back. On your word it writes once for the
   round: the specification is rewritten for coherence and the records
   are appended to the history companion.

   You should now see the specification at its new version, with its
   record in the companion. Approval of the specification (1.0 and
   on) is your word alone.

### With a name: the file

1. On your word, in the same round or a later one, Claude makes
   `work/<name>.<ext>` as the `## Making` section says. The file
   carries of the specification only what `## Making` says it
   carries.
2. Claude records the making in the specification's history.

   You should now see the Work row read `current`, with the time of
   the making.

3. Claude remakes the ledger and names what was written and where.

### A file you worked by hand

You can tell Claude that a file is `by hand`, and it is recorded so.
Claude never remakes such a file on its own. It names the file and
offers. If you change the way or the why in the file, such as its
task, its inputs, its method or what it assumes, the change is carried
into the specification in the same round, and the record in the
specification's history names the change of the file.

### A file that is also an article

Where `## Making` names a line `output: docs/articles/<name>.<ext>`,
the file is also published in the engine's public folder of articles:

1. Claude copies the file there as it lies.
2. It scans the copy for instance facts (facts of one installation
   that must not become public) with
   `python scripts/docs-check.py --file <copy>`. A hit is said aloud
   and you judge it.
3. It renews the documentation's index so that it lists the article.
4. You read the file before the engine is saved.

The reason is that the folder is public, so the file becomes public
with the save. See [The public folders of the
engine](../about/the-public-folders.md) for the folder and why a
project's file is made public there.

## What you have afterwards

- `work/<name>.spec.md`, the way and the why, with its history
  companion.
- `work/<name>.<ext>`, the content.
- A Work row of the ledger that says `current` when the file was made
  from the specification, or `by hand` when you said so.
- Where `## Making` has an `output:` line, a copy in the engine's
  folder of articles.

A conclusion that is to hold does not stay in a work product. It goes
into the intent first, as described in [Forge the
intent](forge-the-intent.md).

## If something goes wrong

- The slug is ambiguous: Claude asks which project you mean.
- No record of a making exists: the row reads `stale` and Made `—`
  until the making is recorded.
- The scan of an article copy reports a hit: Claude says it aloud and
  you decide what to do with it.

## A worked example

You run, in a project with the placeholder slug `my-project`:

```
/work cost-model my-project
```

1. There is no `work/cost-model.spec.md`, so Claude asks whether to
   create it. You agree, and it appears as version 0.1 with its
   history companion.
2. You hand over three sentences about the model you want. Claude
   reads the inputs, drafts the specification and returns it with its
   assumptions as ASM items and its open matters as TBC items.
3. You answer in one round. Claude reflects back what it understood
   and, on your word, writes the specification once.
4. You say to make the file. Claude makes `work/cost-model.xlsx` as
   `## Making` says and records the making.
5. Claude remakes the ledger. The Work row for `cost-model` reads
   `current`.

A bare `/work my-project` now lists `cost-model` with its file, its
specification version, its inputs, the time it was made and the state
`current`.

## See also

- [The work product](../about/the-work-product.md): what a work product is and why it is neither an artefact nor a render.
- [The public folders of the engine](../about/the-public-folders.md): the engine's folder of articles and why a project's file is made public there.
- [Forge the intent](forge-the-intent.md): where a conclusion that is to hold goes.
- [Ledger](../reference/ledger.md): the Work table and its state words.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
