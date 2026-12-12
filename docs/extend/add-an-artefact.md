---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 2e3bedabe4f39503
inputs:
  - .claude/skills/new-artefact/SKILL.md
  - templates/artefact-definition.md
  - projects/forge/10-intent.md#POS.1980
---

# Add an artefact

This page shows how a new kind of artefact is added to the chain with
`/new-artefact`, for the extender who wants the forge to carry a layer
it does not have yet. The command leads to everything a kind needs and
decides nothing: Claude proposes, and the principal (whoever's thinking
is being forged) decides every file.

## Before you start

Read [Make a change to the forge](how-a-change-is-made.md) first. An
addition is recorded and released as any other change of the forge.

Two conditions hold before the command is of use:

- The forge's own project is cloned beside the engine. Whoever develops
  the forge does this, because the position of the new kind is written
  there.
- The kind does not exist yet. Where `.claude/skills/forge/states/<name>.md`
  exists, the command stops: a kind that exists is changed through the
  intent, not added.

The seven blocks of a definition and the Map are explained in
[Elicitation](../about/elicitation.md). The layers the forge's owner
intends to add are listed in
[Where the forge is going](../about/where-it-is-going.md).

## The files

A new kind touches these places:

- A position in the forge intent, written in the forge's own project.
- `.claude/skills/forge/states/<name>.md`: the definition, made from the
  skeleton `templates/artefact-definition.md`, in seven blocks (Target,
  Inputs, Aim, Partner, Map, Instruments, Course).
- `templates/<name>.md`: the template of the kind. It has no skeleton,
  because each template differs whole.
- A row in `.claude/reference/id-prefixes.md`, where the kind takes a
  new prefix. The table is described in [ID scheme](../reference/id-scheme.md).
- The reviewers: a persona file where the kind needs a challenger of its
  own, and the calibration of the critic's contract where it is decided.
- An item of the solution design, in the forge's own project, which
  names where the kind is realised.

The skeletons are listed in [Templates](../reference/templates.md).

The rosters need nothing. `/forge`, `/man` and the README read the
definitions from disk, so the new kind appears in them by itself.

## Steps

1. Type `/new-artefact <name>`. Claude reads the forge intent, the
   existing definitions and templates, and the table of prefixes. A
   brief of the forge's own project that already holds the kind is mined.
   Where there is none, you give a few sentences of what you want and the
   kind is handed over, or the Map is walked by interview.
2. Say where the new kind meets an existing one: the layer above it and
   the layer below. Raise an overlap as a question. Claude copies no
   definition: the definitions on disk are models of the shape, never of
   the content.
3. Walk the Map of the command. Each area is found, or knowingly left
   empty:
   - what the artefact is and why it is wanted;
   - where it stands in the chain;
   - the boundary with the layers above and below;
   - how it is found, in the seven blocks;
   - what comes out, which is the template;
   - its items and their prefixes;
   - its wording, if it has a rule of style of its own;
   - its reviewers;
   - how it reaches a reader, by a render or the README;
   - where it is realised, which is the item of the solution design.
4. The files are born in this order, each on your word:
   - the position in the intent;
   - the definition, then its template;
   - the row of a new prefix;
   - the reviewers;
   - the item of the solution design.
5. Add a challenger of the kind's own with
   `/new-reviewer challenger <persona>`, only where what it would find
   genuinely differs from the existing personas. See
   [Add a reviewer](add-a-reviewer.md).

Where the kind needs a trial on real work before its position can hold,
the order changes. The brief comes first, then the pair of definition
and template with its reviewers, then the trial. The position and the
item of the design come after it. Until then the brief is the authority.

At its end the command names what was born and what stays open. It
offers `/check engine` and proposes a first `/forge <name>` on a
project.

## Prove it

Run the check of the engine:

```
/check engine
```

The command offers it once the kind stands. It never runs on Claude's
own judgement.

The check does not tell whether the definition holds. The first artefact
of the kind, made through `/forge <name>` on real work, is the trial:

```
/forge <name>
```

## Record and release

The addition is recorded and released as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

You want a kind called `<name>`.

1. You type `/new-artefact <name>`. Claude finds no
   `.claude/skills/forge/states/<name>.md` and goes on.
2. You say that the kind stands below the intent and above nothing else.
   Claude walks the Map with you, one question at a time.
3. Claude proposes the position in the intent. You accept, and it is
   written.
4. Claude proposes the definition in the seven blocks and the template
   `templates/<name>.md`. You accept each, and each is written.
5. The kind takes a new prefix. Claude proposes its row in
   `.claude/reference/id-prefixes.md`, and you accept it.
6. You decide that the kind needs no challenger of its own. No persona
   is added.
7. Claude proposes the item of the solution design. You accept it.
8. Claude names what was born, offers `/check engine`, and proposes
   `/forge <name>` on a project.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving, recording and releasing the change.
- [Elicitation](../about/elicitation.md): the seven blocks and the Map.
- [Where the forge is going](../about/where-it-is-going.md): the layers the forge's owner intends to add.
- [Add a reviewer](add-a-reviewer.md): the command that adds the persona or the check a kind may need.
- [ID scheme](../reference/id-scheme.md): the table of prefixes a new prefix gets its row in.
- [Templates](../reference/templates.md): the skeletons a definition and a persona start from.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
