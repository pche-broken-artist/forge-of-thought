---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 7b99e22253073859
inputs:
  - .claude/skills/new-reviewer/SKILL.md
  - projects/forge/10-intent.md#POS.1980
---

# Add a reviewer

This page is for the extender who adds a critic lens, a challenger
persona or a check to the forge with `/new-reviewer`. The command
leads Claude through everything a reviewer needs and decides nothing:
the principal (the person whose thinking is forged) decides.

The three kinds of reviewer and what they share are described in
[The isolated reviewers](../about/isolated-reviewers.md). What each
kind's file holds is on [Add a critic lens](add-a-critic-lens.md),
[Add a challenger persona](add-a-challenger-persona.md) and
[Add a check](add-a-check.md).

## Before you start

- Read [Make a change to the forge](how-a-change-is-made.md). It
  describes how a change is proved, recorded and released. The new
  reviewer is recorded and released as any change of the forge.
- The decision for a new reviewer is written into the forge intent,
  which lives in the forge's own project. Whoever develops the engine
  clones that project beside the engine. Without it the decision has
  no place to be written.
- Choose the kind (`critic`, `challenger` or `check`) and a name.
  No file `.claude/agents/<kind>-<name>.md` may exist yet.

## The files

The reviewer itself is one agent file:

- `.claude/agents/<kind>-<name>.md`, made from the template
  `templates/<kind>-definition.md` (see
  [Templates](../reference/templates.md)).
- Only its front-matter and its Lens section are yours. The rest of
  the file is the shared behaviour of the kind and is not repeated.
- No Lens is copied from another reviewer. The files on disk show
  the shape, never the content.

Beside it, each on the principal's word, the command may touch what
it found around the new reviewer:

- the Lens of a neighbouring reviewer that names another's concern
  and must now name this one;
- what a save or a release runs;
- the Instruments of the definition of the artefact the reviewer
  serves;
- the solution design, where it names the reviewer.

The rosters of reviewers need no edit. `/critique`, `/challenge`,
`/check`, `/man` and the README read the agent files from disk.

## Steps

The command is typed as it stands, with the kind and a name of your
choice:

```
/new-reviewer <critic | challenger | check> <name>
```

1. Claude reads every reviewer on disk, of all three kinds. It raises
   any overlap with one of them as a question. A reviewer is born
   only where what it finds genuinely differs from what the others
   find.
   You should now see a question naming the overlap, or none if the
   reviewer is clearly distinct.
2. You choose how the reviewer is composed. With a few sentences of
   what you want, Claude hands the reviewer over: it works from
   them and returns a proposal. Without them, the reviewer is found
   by interview, one question at a time. Claude covers these areas,
   and any may stay empty when it does not apply:
   - why the reviewer is wanted and what went unseen without it;
   - what it reads and what it takes as given;
   - what it finds that no other reviewer finds;
   - what it leaves alone;
   - the rules it rests on, cited where they are owned;
   - its neighbours across the three kinds;
   - its Lens, part by part;
   - its name, description and tools;
   - where it is offered;
   - where its decision stands.
   You should now see the findings reflected back to you before
   anything is written.
3. The decision is written into the forge intent first, before the
   file is born.
   You should now see the decision in the intent.
4. The agent file is written from the template, with the template's
   comments deleted.
   You should now see `.claude/agents/<kind>-<name>.md` on disk.
5. On your word, one by one, Claude updates what it found around the
   reviewer (the files named under "The files").
   You should now see each neighbour changed only where you agreed.
6. Claude ends by naming what was born and what stays open, offers
   `/check engine` and proposes a first run through the command of
   the kind.

The command stops in two cases:

- The kind is not `critic`, `challenger` or `check`. It names the
  three. A new kind of reviewer is not this command's work.
- `.claude/agents/<kind>-<name>.md` already exists. A reviewer that
  exists is changed in its own file, not added.

## Prove it

```
/check engine
```

Claude offers this check once the file stands and runs it only on
your word.

```
/check single-source-of-truth
```

This check reads a reviewer's file for what its contract already
owns. It is long, and it runs only on your word.

Whether the Lens holds is shown by the first run on real work,
through the command of the kind: `/critique` for a lens,
`/challenge` for a persona, `/check` for a check.

## Record and release

Record and release the reviewer as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

You want a new check called `<name>`.

1. Type `/new-reviewer check <name>`.
2. Claude reads the checks, lenses and personas on disk and tells
   you which, if any, comes near what you describe.
3. You give a few sentences of what the check should find. Claude
   returns a proposal, with what it assumed and what it chose.
4. You judge the proposal. The decision is written into the intent,
   then `.claude/agents/check-<name>.md` is written from
   `templates/check-definition.md`.
5. Claude names what was born and offers `/check engine`. You accept
   it, then run `/check <name>` on real work.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Add a critic lens](add-a-critic-lens.md): what a lens file holds.
- [Add a challenger persona](add-a-challenger-persona.md): what a
  persona file holds.
- [Add a check](add-a-check.md): what a check file holds.
- [The isolated reviewers](../about/isolated-reviewers.md): the three
  kinds of reviewer and what they share.
- [Templates](../reference/templates.md): the templates a reviewer's
  file starts from.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
