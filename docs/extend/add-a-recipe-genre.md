---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 70fe79b41b41fe9a
inputs:
  - .claude/skills/recipe/SKILL.md
  - .claude/skills/recipe/genres/presentation.md
  - templates/recipe.md
  - templates/recipe-presentation.md
  - .claude/skills/man/SKILL.md
---

# Add a recipe genre

A recipe genre is one kind of render that `/recipe` can compose a
recipe for, defined by two files. A recipe is the versioned file
that says how a render is made: its inputs, its audience, its
instructions and the template of the output (see
[Renders and recipes](../about/renders-and-recipes.md)). This page
is for the extender who wants `/recipe` to offer a new genre. It
says which two files you add, what each holds, and how you prove
that the genre works.

## Before you start

- Read [Make a change to the forge](how-a-change-is-made.md): it
  says how a change is proved, recorded and released.
- A new genre is recorded and released as any change of the forge.
- See [Recipe genres](../reference/recipe-genres.md) for the genres
  that exist, so that the new one does not repeat one of them.
- Terms of the forge are each explained in one line in the
  [Glossary](../reference/glossary.md).

The principal (the person whose thinking is forged, who makes every
decision) answers the questions of a genre when a recipe is
composed. Claude asks them.

## The files

A genre is two files and nothing else:

- `.claude/skills/recipe/genres/<genre>.md`: the genre's
  definition, which says what Claude asks and which skeleton the
  recipe is made from.
- `templates/recipe-<genre>.md`: the skeleton of a recipe of this
  genre.

The dispatcher, `.claude/skills/recipe/SKILL.md`, never changes. You
do not register the genre anywhere. Bare `/recipe` lists the
directory `.claude/skills/recipe/genres/` and shows each genre with
its one-line description. `/man recipe` prints each genre's
description and its elicitation checklist in full.

### The definition

The presentation genre (`.claude/skills/recipe/genres/presentation.md`)
is the model. The definition holds, in this order:

- A front-matter `description`: one line saying what the genre
  composes. It is what bare `/recipe` and `/man recipe` show.
- One line naming the genre and its skeleton, such as
  `Genre: <genre>. Skeleton: templates/recipe-<genre>.md.`
- What the product is: what the render of a recipe of this genre
  is, and what files are made from it.
- A role: what Claude is during the composition (the presentation
  genre's role is interviewer, offering options and trade-offs while
  the decisions stay the principal's).
- A numbered elicitation checklist: the questions Claude asks the
  principal, one per item, each with a bold name and what it covers.
  Where the render has a file beside the Markdown, one item asks
  for its format.
- A closing line saying that the language question and the
  composition from the skeleton close every genre.

Do not add a language question to the checklist. Every genre runs in
the same frame, set by the dispatcher:

1. The checklist of the genre is worked.
2. The checklist closes with the language question. Claude proposes
   the project's language from its project file (`project.md`) and
   asks.
3. The recipe is composed from the genre's skeleton. Unused
   placeholders and the skeleton's comments are deleted, but the
   line that names the skeleton stays.
4. The recipe is written on the principal's confirmation, with its
   history file beside it.
5. Claude offers `/render <recipe>` as the next step.

### The skeleton

The skeleton extends the base recipe shape, `templates/recipe.md`.
The presentation skeleton (`templates/recipe-presentation.md`) is
the model. It holds:

- The front-matter of the base shape: `project`, `purpose`,
  `audience`, `version: 0.1`, and the optional `output:` as a
  comment.
- `languages:` in the front-matter, where the genre allows
  translations. In the base shape it is optional: the first language
  is the primary, the rest are its translations, one render per
  language.
- A title line, `# Recipe — <name>`, as the base shape has it.
- The line that names the skeleton:
  `<!-- Shape: templates/recipe-<genre>.md -->`.
- A comment saying what the genre is and which command composes it.
- `## Inputs`: the artefacts the render is generated from, one per
  line (the base shape starts with `10-intent.md`).
- `## Instructions`: everything the renderer must know, written with
  placeholders the checklist's answers fill.
- `## Format`, where the render has a file beside it, such as a
  PowerPoint file. It names the format, how the plain file is made
  by `/render` and how the published file is made by `/publish`. A
  recipe without this section ends at the Markdown.
- `## Template`: the literal skeleton of the render, always Markdown,
  with placeholders.

## Steps

1. Choose the genre's name, a slug such as `<genre>`.
   You should now see that no file
   `.claude/skills/recipe/genres/<genre>.md` exists yet.
2. Write `templates/recipe-<genre>.md` from the base shape, with the
   sections above.
   You should now see a skeleton whose `## Instructions` carry a
   placeholder for every answer the checklist will give.
3. Write `.claude/skills/recipe/genres/<genre>.md`, naming that
   skeleton.
   You should now see a definition whose checklist asks for every
   placeholder of the skeleton, and nothing about the language.
4. Run bare `/recipe`.
   You should now see `<genre>` in the list of genres, with its
   one-line description.
5. Run `/man recipe`.
   You should now see the genre's description and its elicitation
   checklist printed in full.

## Prove it

The proof is a composition on a project, then a render of what it
composed. Type, with a project of your own in place of
`<project-slug>`:

```
/recipe <genre> <project-slug>
```

Answer the checklist and the language question, and confirm the
write. You should now see `recipes/<recipe>.md` and
`recipes/<recipe>.history.md` in the project. The composition is
described step by step in [Compose a recipe](../use/compose-a-recipe.md).

Then type the command Claude offers:

```
/render <recipe>
```

You should now see the render made from the recipe, in the shape of
its `## Template`.

If `/recipe <genre>` finds no genre file and no recipe of that name,
it lists the genres that exist and stops. Check the file name in
`.claude/skills/recipe/genres/`.

## Record and release

The two files are recorded and released as any change of the forge,
as [Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

You add a genre `<genre>` whose render is a Markdown document only,
with no file beside it, and in two languages.

- `templates/recipe-<genre>.md` carries the base front-matter with
  `languages: <primary, translation>`, the line
  `<!-- Shape: templates/recipe-<genre>.md -->`, `## Inputs` with
  `10-intent.md`, `## Instructions` with placeholders, and
  `## Template`. It has no `## Format` section.
- `.claude/skills/recipe/genres/<genre>.md` carries its
  `description`, the line
  `Genre: <genre>. Skeleton: templates/recipe-<genre>.md.`, what the
  product is, the role of interviewer, a numbered checklist with no
  format item and no language item, and the closing line on the
  language question and the composition.

Bare `/recipe` now lists `<genre>`. `/recipe <genre> <project-slug>`
composes `recipes/<recipe>.md` in the project, and `/render <recipe>`
makes one render per language.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Recipe genres](../reference/recipe-genres.md): the genres that
  exist.
- [Renders and recipes](../about/renders-and-recipes.md): what a
  recipe is.
- [Compose a recipe](../use/compose-a-recipe.md): the composition
  that proves a genre.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
