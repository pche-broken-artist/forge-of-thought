---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 883e941918604b35
inputs:
  - .claude/skills/recipe/SKILL.md
  - .claude/skills/recipe/genres/presentation.md
  - templates/recipe.md
  - templates/recipe-presentation.md
  - .claude/skills/man/SKILL.md
---

# Add a recipe genre

A recipe genre is one kind of render that `/recipe` knows how to
compose, such as a presentation. This page is for the extender who
wants to add a new genre. It shows the two files a genre consists of,
how to prove the genre works and how the addition is recorded.

A recipe is the versioned file a render is made from. It holds the
inputs, the audience, the instructions and the output template in one
place ([Renders and recipes](../about/renders-and-recipes.md)). A
genre guides the composition of one kind of recipe. Other terms of
the forge are explained in one line each in the
[Glossary](../reference/glossary.md).

## Before you start

- A genre is a change to the forge like any other. How a change is
  proved, recorded and released is described in
  [Make a change to the forge](how-a-change-is-made.md).
- The genres that already exist are listed in
  [Recipe genres](../reference/recipe-genres.md). Check there first
  that the kind of render you have in mind is not covered.
- The addition is recorded and released as any change of the forge.

## The files

A genre is two files. Adding a genre means adding these two files and
nothing else.

| File | What it is |
|---|---|
| `.claude/skills/recipe/genres/<genre>.md` | The genre definition: what Claude asks the principal and which skeleton it composes from. |
| `templates/recipe-<genre>.md` | The skeleton of the genre's recipes, extending the base recipe shape of `templates/recipe.md`. |

The `/recipe` command itself (its dispatcher,
`.claude/skills/recipe/SKILL.md`) never changes. Bare `/recipe` lists
the directory `.claude/skills/recipe/genres/`, so a new file there
appears in the roster on its own.

### The genre definition

The model is `.claude/skills/recipe/genres/presentation.md`. A genre
definition carries, in this order:

- **A one-line description** in its front-matter, under
  `description`. Bare `/recipe` shows this line beside the genre's
  name.
- **The genre and its skeleton** in one line: `Genre: <genre>.
  Skeleton: templates/recipe-<genre>.md.`
- **The product and its output**: what the render is, and which files
  are made from it, where the render has a file beside its Markdown.
- **A role**: for the presentation, "interviewer". Claude draws the
  answers out of the principal (the person whose thinking is being
  forged), offers options and trade-offs, and leaves the decisions to
  him.
- **A numbered elicitation checklist**: the questions Claude works
  through with the principal before composing the recipe, one subject
  per item.
- **The closing line** that the language question and the
  composition from the skeleton close every genre.

Do not put the language question into your checklist. Every genre
runs in the same frame, and `/recipe` adds it. The checklist closes
with the question of the render's language, and the recipe is then
composed from the genre's skeleton. Claude proposes the project's
language from its project file (`project.md`) and asks. It never
assumes the language.

### The skeleton

The model is `templates/recipe-presentation.md`. It extends the base
shape of `templates/recipe.md`, which has:

- the front-matter keys `project`, `purpose`, `audience` and
  `version`, with an optional `output` and an optional `languages`;
- the line that names the skeleton, `<!-- Shape:
  templates/recipe-<genre>.md -->`;
- the sections `## Inputs`, `## Instructions`, `## Format` (optional)
  and `## Template`.

Fill these for your genre:

- **`## Inputs`**: the default artefacts the render is generated
  from, by path, one per line.
- **`## Instructions`**: what the renderer must know for this kind of
  render, with placeholders for what the checklist asks.
- **`## Format`**: only where the render has a file beside it. The
  base shape names the formats `pptx`, `docx`, `video`,
  `html-player` and `png`. It has a line for the plain file made by
  `/render` and a line for the published file made by `/publish`
  through a model. A recipe without this section ends at the
  Markdown.
- **`languages:`** in the front-matter: only where the genre allows
  translations. The first language listed is the primary one. The
  rest are its translations, one render per language.
- **`## Template`**: the literal skeleton of the render, with
  placeholders, always Markdown.

## Steps

1. Choose the genre's name. It is the file name in both places and
   the word typed after `/recipe`.
2. Write `.claude/skills/recipe/genres/<genre>.md` in the shape
   described above, using the presentation definition as the model.
3. Write `templates/recipe-<genre>.md`, starting from
   `templates/recipe.md`, using the presentation skeleton as the
   model. Add `## Format` and `languages:` only where your genre needs
   them.
4. Type `/recipe` with no argument.
   You should now see your genre in the roster with its one-line
   description.
5. Type `/man recipe`.
   You should now see your genre listed with its description and its
   elicitation checklist printed in full. This is what a principal
   reads to know what the genre asks before running it.

## Prove it

The proof is a real composition through the new genre, followed by a
render of the recipe it composed. How a composition runs is described
in [Compose a recipe](../use/compose-a-recipe.md). On a project, type:

```
/recipe <genre> example-project
```

Work through the checklist and the language question with Claude, and
confirm the write. After writing, `/recipe` offers the render as the
natural next step. Accept it, or type:

```
/render <recipe>
```

Here `<recipe>` is the name of the recipe the composition wrote into
`recipes/`. The genre is proved when the recipe was composed from
your skeleton and the render was made from that recipe. No check of
the forge verifies a genre file, so a run of the checks does not
prove the genre.

## Record and release

The two new files are recorded and released as any change of the
forge, as described in [Make a change to the forge](how-a-change-is-made.md).

## A worked example

Say you add a genre named `<genre>`.

1. You write `.claude/skills/recipe/genres/<genre>.md` with a
   one-line `description`, the line `Genre: <genre>. Skeleton:
   templates/recipe-<genre>.md.`, a paragraph on what the render is,
   the role of interviewer and a numbered checklist of your own
   questions, closed by the line on the language question and the
   skeleton.
2. You write `templates/recipe-<genre>.md` from `templates/recipe.md`,
   with the line `<!-- Shape: templates/recipe-<genre>.md -->`, your
   default Inputs, your Instructions and your Template. Your render is
   Markdown only, so you leave out `## Format`.
3. Bare `/recipe` now lists `<genre>`, and `/man recipe` prints its
   checklist.
4. You type `/recipe <genre> example-project`. Claude asks your
   checklist, then the language. On your confirmation it writes
   `recipes/<recipe>.md` with its history companion
   `recipes/<recipe>.history.md`.
5. Claude offers `/render <recipe>`, and the render is made.
6. You record and release the two genre files as any change.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
