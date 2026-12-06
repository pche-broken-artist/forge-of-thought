---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: fadb3e874adef453
inputs:
  - .claude/skills/new-reviewer/SKILL.md
  - projects/forge/10-intent.md#POS.1980
---

# Add a reviewer

This page shows how to add a reviewer to the forge: a lens of the
critic, a persona of the challenger or a check. It is for the extender
who wants a new reviewer that its command can run. The command
`/new-reviewer` leads to everything the reviewer needs and decides
nothing: the principal (the person whose thinking is forged) decides.

## Before you start

- Read [Make a change to the forge](how-a-change-is-made.md). It
  explains how the change is proved, recorded and released.
- The decision for the new reviewer is written into the forge
  intent, which lives in the forge's own project. Whoever develops
  the engine clones that project beside the engine.
- The addition is recorded and released as any change of the forge.
- Know the three kinds: [The isolated reviewers](../about/isolated-reviewers.md)
  names them and what they share.

## The files

The reviewer is one agent file:

- `.claude/agents/<kind>-<name>.md`, where `<kind>` is `critic`,
  `challenger` or `check`.
- It starts from the template `templates/<kind>-definition.md`. See
  [Templates](../reference/templates.md).
- Only its front-matter and its Lens section are its own. What the
  kind shares is not said again in the file.

Beside it, Claude may find work in the files around the reviewer.
Each of these is made on your word, one at a time:

- the Lens of a neighbouring reviewer that must now name the new one
- the composition of a save or a release, where the reviewer is
  offered
- the Instruments of the definition of the artefact the reviewer
  serves

What a lens, a persona and a check file each hold is on their own
pages:

- [Add a critic lens](add-a-critic-lens.md)
- [Add a challenger persona](add-a-challenger-persona.md)
- [Add a check](add-a-check.md)

## Steps

The command, typed as it stands:

```
/new-reviewer <critic | challenger | check> <name>
```

1. Claude reads every reviewer on disk, of all three kinds. It raises
   an overlap with any of them as a question. A reviewer is born only
   where what it finds genuinely differs.
2. You choose the way in. With a few sentences of what you want, the
   reviewer is handed over and Claude works from them. Without them,
   Claude finds the reviewer by interview through these matters:
   - why it is wanted
   - what it reads and what it takes as given
   - what it finds that no reviewer finds
   - what it leaves alone
   - the rules it rests on, cited where they are owned
   - its neighbours across the three kinds
   - its Lens, part by part, and what of its contract it makes
     stricter
   - its name, its description, its roster line and its tools
   - where it is offered
   - where its decision stands
   An area may stay empty when it was considered and found not to
   apply.
3. The decision is written into the forge intent. This comes before
   the file is born.
4. The agent file is made from the template, with the template's
   comments deleted. No Lens is copied from another reviewer: the
   files on disk are models of the shape, never of the content.
5. What was found around the reviewer is made on your word, each
   item alone.
6. Claude ends by naming what was born and what stays open. It offers
   `/check engine` and proposes the first run through the command of
   the kind.

The command stops in two cases:

- The kind is none of the three. A new kind of reviewer is not a job
  of this command.
- The file `.claude/agents/<kind>-<name>.md` exists. A reviewer that
  exists is changed in its own file, not added.

The rosters need nothing. `/critique`, `/challenge`, `/check`, `/man`
and the README read the agent files from disk.

## Prove it

```
/check engine
```

Claude offers this once the file stands. It does not run on its own.

```
/check single-source-of-truth
```

This check reads the reviewer's file for what its contract owns. It is
long, so it runs on your word alone.

Then run the new reviewer for the first time on real work, through
the command of its kind: `/critique`, `/challenge` or `/check`. That
run tells whether the Lens holds.

## Record and release

The addition is recorded and released as any change of the forge:
see [Make a change to the forge](how-a-change-is-made.md).

## A worked example

You type:

```
/new-reviewer <kind> <name>
```

1. Claude reads the reviewers on disk and asks whether `<name>`
   overlaps any of them. You answer that it finds what none of them
   finds.
2. You give two sentences of what you want. Claude hands the reviewer
   over to itself and returns a proposal with its Lens, its roster
   line and its tools.
3. You accept. The decision is written into the forge intent, then
   `.claude/agents/<kind>-<name>.md` is made from
   `templates/<kind>-definition.md`, the template's comments deleted.
4. Claude names what was born and what stays open, and offers
   `/check engine`. You accept and run `/check engine`.
5. You run the first review on real work through the command of
   `<kind>`.

For terms of the forge, see the [Glossary](../reference/glossary.md).

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Add a critic lens](add-a-critic-lens.md): what a lens file holds.
- [Add a challenger persona](add-a-challenger-persona.md): what a persona file holds.
- [Add a check](add-a-check.md): what a check file holds.
- [The isolated reviewers](../about/isolated-reviewers.md): the three kinds of reviewer and what they share.
- [Templates](../reference/templates.md): the templates a reviewer's file starts from.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
