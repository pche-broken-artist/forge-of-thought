---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: ad6c72ff96a4eb32
inputs:
  - .claude/skills/history/SKILL.md
  - scripts/forge-history.py
---

# Read the history of an item

This page shows how to see the whole history of one item of a project, such as a position, a requirement or a part, with the command `/history`. It is for the principal (whoever's thinking is being forged), who wants to know what an item says today and how it came to say it.

## When to use it

Use it before you change an item, so that you know what was decided about it and why. Use it also when you want to know where an item is cited: in a thread (a matter set aside for later), a finding or a challenge. The command only reads. It writes nothing.

## The command

```
/history <ID> [slug]
```

A real example, for an item in the engine's own project:

```
/history req120 forge
```

- `<ID>` is the item's identifier. A short form such as `req120` is accepted and is read as `REQ.0120`.
- `[slug]` is the project. When you leave it out, Claude takes the project in context, and asks you if that is ambiguous. `forge` is the engine's own project.
- Add `--full` to have every Was printed whole. Without it, each Was (the wording before a change) is shortened to its first sentences.

## What happens

1. Claude settles the project: the slug you gave, else the project in context.

   You should now see no question, unless the project was ambiguous.

2. Claude runs the history script, which uses no model, and prints what it printed, unshortened. The output has three parts:

   - Today: the file that holds the item and its wording as it stands now.
   - Timeline: one line per event, oldest first, each with its version and, where the log has one, its date. The events are `born`, `changed`, `closed`, `removed` and `approved`, taken from the history logs of the project. A record of another item that names this one in its reason, Action or Was shows as `mentioned by` that item. A row of a history archive that mentions the item shows as `archive`. The reason of a record follows its line, and its Action and its Was follow as marked lines.
   - Cited today: every other place in the project that names the item, as file and line number with the line shortened. These are decisions, threads, the ledger, reviews, challenges and the other artefacts.

   You should now see the item's wording, its timeline and its citations, one block after another.

3. Claude adds at most three sentences of its own, marked as its own. They say what the item says today, how it moved (born when, changed how many times, last at which version) and what hangs on it, such as a thread, a finding or a challenge among the citations.

   You should now see a short note marked as Claude's, after the script's output.

## What you have afterwards

You have the output on screen and nothing else. No file is written and no record is made. If the reading suggests a change, Claude proposes it in the round that owns the item. It does not make the change here.

## If something goes wrong

- An ID that nothing in the project knows is said so, as the script says it. Claude never guesses a near ID. Check the ID and the slug, then run the command again.
- The script searches the history logs, their archives and the project's documents. It never searches the pages of the documentation, the documentation map, the renders, the resources or the working folder `tmp/`, because those are outputs or inputs, not the project's record. An item cited only there does not show.

## A worked example

You want to know the history of a requirement in a project with the placeholder slug `my-project`.

```
/history req120 my-project
```

The script reads `req120` as `REQ.0120` and prints a block of this shape. The words in angle brackets stand for what the project holds.

```
Today
  <file that holds the item>
  <the item's wording>

Timeline
  <version>  <date>  born      <reason>
  <version>  <date>  changed   <reason>
                     Action: <what was done>
                     Was: <the old wording, shortened>
  <version>  <date>  mentioned by <another ID>

Cited today
  <file>:<line>  <the line, shortened>
```

Claude then adds a note marked as its own, for example that the item was born in an early draft, changed twice, and is cited by one open thread. To see each Was whole, run the command again with `--full`.

## See also

- [Versioning and history](../about/versioning-and-history.md): why the history is a log beside the document and is searched, never loaded whole.
- [History companion](../reference/history-companion.md): the shape of a record the script reads.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
