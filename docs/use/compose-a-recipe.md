---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 99f8af58b82635a3
inputs:
  - .claude/skills/recipe/SKILL.md
  - .claude/skills/recipe/genres/presentation.md
  - .claude/skills/recipe/genres/readme.md
  - .claude/skills/recipe/genres/release-notes.md
  - .claude/skills/recipe/genres/sad-impact.md
  - .claude/skills/recipe/genres/screenplay.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - templates/recipe.md
  - CLAUDE.md#Versioning & status
---

# Compose a recipe

This page shows how you compose a new render recipe, or iterate an
existing one, with `/recipe`. A recipe is the versioned file that
says what a render is made from, for whom and in which shape. It is
for the principal (the person whose thinking is being forged) who
wants a render and has no recipe for it yet, or wants to change one.

## When to use it

Use it when you want a new render, such as a deck, a README or a
set of release notes. Use it also when an existing render is not
right: you never edit the render by hand, you iterate its recipe and
generate the render again. The reason is explained in
[Renders and recipes](../about/renders-and-recipes.md). Terms of the
forge are in the [Glossary](../reference/glossary.md).

## The command

```
/recipe [genre | recipe] [slug]
```

A line that can be typed as it stands:

```
/recipe presentation my-project
```

The three forms:

- Bare `/recipe` reports the roster.
- `/recipe <genre>` composes a recipe through that genre.
- `/recipe <recipe>` iterates the recipe of that name.

The slug names the project. Where it is left out, Claude infers the
project from the conversation and asks if that is ambiguous.

## What happens

1. Bare `/recipe`: Claude lists the genres, each with a line on what
   it is for, and the recipes the project already has, each with its
   version. It recommends a fit where the conversation suggests one.
   You should now see the genre roster and the project's recipes.
2. `/recipe <genre>`: Claude reads the genre's checklist and goes
   through it with you, offering options and trade-offs. The
   decisions are yours. You should now see questions of the genre,
   one topic after another.
3. The last question of every checklist is the language of the
   render. A recipe declares one language. Where the genre allows
   it, it declares several: the first is the primary, the others are
   its translations. Claude proposes the language of the project's
   project file and asks. It never assumes it. You should now see the
   language proposed and a question to confirm it.
4. Claude composes the recipe from the genre's skeleton. Placeholders
   left unused and the comments of the skeleton are removed, except
   the one line that names the skeleton. You should now see the
   recipe proposed for your confirmation.
5. On your confirmation Claude writes the recipe once for the whole
   round. You should now see the recipe file and its history file
   named.
6. Claude offers `/render <recipe>` as the next step, which is
   described in [Render an output](render-an-output.md). You should
   now see that offer.
7. `/recipe <recipe>`, with the name of an existing recipe: Claude
   iterates that recipe, through its genre where one fits, otherwise
   in conversation. The steps from the confirmation on are the same.

A name that is neither a genre nor a recipe of the project makes
Claude list the genres and stop.

## The genres

Each genre has its own checklist. The checklists are in
[Recipe genres](../reference/recipe-genres.md). The six genres today:

- `presentation`: a deck, slide by slide, as a plain file from
  `/render` and a designed one from `/publish`.
- `readme`: the project's README, regenerated at every release.
- `release-notes`: one section per release in fixed groups, derived
  from the records of the chain's history.
- `sad-impact`: the impact of a SAD, every building block and
  interface with its category in the change, for the architects who
  judge it and the one who approves it. See
  [Write a SAD](write-a-sad.md).
- `screenplay`: a teaching video of a terminal conversation, cut
  from session records. See
  [Make a teaching video from a recipe](make-a-video-from-a-recipe.md).
- `user-stories-export`: a project's user stories as the export the
  instance hands over, one heading per story. See
  [Write user stories](write-user-stories.md).

A recipe outside any genre is legitimate. Claude then composes it in
conversation from the base skeleton of a recipe.

## What you have afterwards

- A recipe in the project's `recipes/` folder, with the sections
  Inputs, Instructions, an optional Format and Template.
- A history file beside it, created with the recipe.
- A version of `0.x`. A recipe carries a version and no status. It
  stays at `0.x` unless you name an integer.

## If something goes wrong

- The name is neither a genre nor an existing recipe: Claude lists
  the genres and stops. Choose one, or name the recipe correctly.
- The project is ambiguous: Claude asks which project is meant.
  Give the slug.

## A worked example

You want a README for the project `my-project`.

1. You type `/recipe readme my-project`.
2. Claude goes through the checklist of the genre with you, one
   question at a time, and you decide each point.
3. Claude proposes the project's language from its project file and
   asks. You confirm.
4. Claude shows the composed recipe. You confirm, and Claude writes
   the recipe and its history file with version `0.1`.
5. Claude offers `/render readme`. You accept, and the render is
   made.
6. Later the README is not as you want it. You type
   `/recipe readme my-project` again, name what to change, confirm,
   and generate the render again.

## See also

- [Renders and recipes](../about/renders-and-recipes.md): why the recipe is iterated and the render never edited.
- [Recipe genres](../reference/recipe-genres.md): each genre's checklist in full.
- [Render an output](render-an-output.md): generating the render.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md): the screenplay genre from recipe to played video.
- [Write user stories](write-user-stories.md): the stories the export genre renders.
- [Write a SAD](write-a-sad.md): the SAD whose impact the `sad-impact` genre renders.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
