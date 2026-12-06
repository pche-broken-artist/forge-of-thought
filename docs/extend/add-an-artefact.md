---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 01b91e853dd59ea9
inputs:
  - .claude/skills/new-artefact/SKILL.md
  - templates/artefact-definition.md
  - projects/forge/10-intent.md#POS.1980
---

# Add an artefact

This page is for the extender who wants a new kind of artefact in the
chain, and shows how `/new-artefact <name>` leads to everything the
kind needs. The command decides nothing: Claude proposes, the
principal (the person whose thinking is forged) decides, and every
file is born on the principal's word.

## Before you start

- Read [Make a change to the forge](how-a-change-is-made.md). It
  says how a change is proved, recorded and released, and an added
  kind is recorded and released as any change of the forge.
- Clone the forge's own project beside the engine. The command reads
  and writes the position of the kind and the item of the solution
  design there, and a user who only runs the engine does not have it.
  Whoever develops the engine clones it.
- Check that the kind is new. Where `.claude/skills/forge/states/<name>.md`
  already exists, the command stops: a kind that exists is changed
  through the intent, not added.
- Decide how the kind is composed. If a brief of the forge project
  already holds the kind, it is mined. If you give a few sentences of
  what you want, the kind is handed over and Claude returns a
  proposal. With neither, the command walks the Map by interview.
- Say where the new kind meets an existing one: the layer above it
  and the layer below. Claude raises an overlap as a question.

## The files

The command leads to these, in this order:

- A position in the forge intent: why the kind is wanted and what it
  holds that no other artefact holds. It is written through
  `/forge intent forge`, before anything is built.
- The definition `.claude/skills/forge/states/<name>.md`, in the
  seven blocks of `templates/artefact-definition.md`.
- The template `templates/<name>.md`, the pair of the definition. It
  has no skeleton: each template differs whole.
- A row in the table of prefixes, `.claude/reference/id-prefixes.md`,
  where the kind takes a new prefix for its items.
- The reviewers: a persona file where one is decided, and the
  calibration of the critic's contract where the critic must know
  something is no defect in the kind.
- An item of the solution design, which names where the kind is
  realised. It is written through `/forge solution-design forge`.

The seven blocks of a definition are Target, Inputs, Aim, Partner,
Map, Instruments and Course. [Elicitation](../about/elicitation.md)
says what each holds and how the Map is walked. The skeletons are
listed in [Templates](../reference/templates.md), and the prefixes
in [ID scheme](../reference/id-scheme.md).

## Steps

1. Run `/new-artefact <name>`. Claude reads the forge intent with its
   threads and the solution design, the existing definitions and
   their templates, and the rules on IDs and reviewers. You should
   now see Claude go on, because no definition of that name exists.
2. Walk the Map with Claude. It covers these areas, and an area may
   stay empty when it was considered and found not to apply:
   - what the artefact is and why it is wanted;
   - where it stands, what it derives from and its number in the chain;
   - the boundary with the layer above and the layer below;
   - how it is found, the seven blocks;
   - what comes out, its template;
   - its items, the prefixes and where each lives;
   - its wording, any rule of style of its own;
   - its reviewers;
   - how it reaches a reader, whether a render or the README must show
     it;
   - where it is realised, the item of the solution design.

   You should now see each area found or knowingly left empty.
3. Let the files be born in the order of The files above, each on
   your word. Claude may propose research with `/research <topic>`
   where the kind has a practice outside the forge, and it runs only
   on your word. You should now see the definition and its template
   side by side.
4. Add a challenger of the kind's own only where what it hunts
   genuinely differs from the existing ones. It is added through
   `/new-reviewer challenger <persona>`, described on
   [Add a reviewer](add-a-reviewer.md). You should now see a persona
   file for the kind.
5. Read what Claude names at the end: what was born and what stays
   open. You should now see the offer of `/check engine` and the
   proposal of a first `/forge <name>` on a project.

### When the kind needs a trial first

Some kinds cannot be reasoned in the intent before they are tried on
real work. For these the order changes: the brief first, then the
pair of definition and template with its reviewers, then the trial,
then the position and the item of the solution design. Until the
trial is done, the brief is the authority for the kind.

### The rosters

Nothing is added to the rosters. `/forge`, `/man` and the README read
the definitions from disk, so the new kind appears in them once its
definition stands.

## Prove it

Run the conformance check of the engine. Claude offers it once the
kind stands and never runs it on its own judgement:

```
/check engine
```

Whether the definition holds is told by the first artefact of the
kind made on real work. That run is the trial:

```
/forge <name>
```

## Record and release

The addition is recorded in the history of each versioned document it
touches and released as any change of the forge. The steps are on
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

You want a kind called `<name>`.

1. Type `/new-artefact <name>`. Claude finds no
   `.claude/skills/forge/states/<name>.md`, so it goes on.
2. You hand over two sentences of what the kind is for. Claude works
   the Map alone and returns a proposal with a short list of what it
   assumed and what it chose, each choice with what it was chosen
   against.
3. You judge the proposal. On your word Claude writes the position in
   the forge intent, then the definition and the template
   `templates/<name>.md`.
4. The kind takes a new prefix. Claude adds its row to
   `.claude/reference/id-prefixes.md` on your word.
5. You decide the kind needs no challenger of its own, so no persona
   file is born. The item of the solution design is written last.
6. Claude names what was born and what stays open, offers
   `/check engine` and proposes the first `/forge <name>` on a
   project. You should now see `<name>` among the kinds `/forge`
   offers.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Elicitation](../about/elicitation.md): the seven blocks and the
  Map.
- [Where the forge is going](../about/where-it-is-going.md): the
  layers the forge's owner intends to add.
- [Add a reviewer](add-a-reviewer.md): the command that adds the
  persona or the check a kind may need.
- [ID scheme](../reference/id-scheme.md): the table of prefixes a new
  prefix gets its row in.
- [Templates](../reference/templates.md): the skeletons a definition
  and a persona start from.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
