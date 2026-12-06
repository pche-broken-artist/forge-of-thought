---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: eb0bfdf328fe1162
inputs:
  - .claude/skills/recipe/SKILL.md
  - .claude/skills/recipe/genres/presentation.md
  - .claude/skills/recipe/genres/readme.md
  - .claude/skills/recipe/genres/release-notes.md
  - .claude/skills/recipe/genres/screenplay.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - templates/recipe.md
  - CLAUDE.md#Versioning & status
---

# Compose a recipe

The command `/recipe` composes a render recipe, or iterates one that
exists, in a conversation with you, the principal (the person whose
thinking is being forged). This page is for anyone who wants a new
render, such as a deck or a README, or who wants to change how an
existing render is made.

## When to use it

- You want a new render and need its recipe first: the recipe is what
  you iterate, and the render is regenerated from it, never edited by
  hand (see [Renders and recipes](../about/renders-and-recipes.md)).
- You want to change an existing recipe.
- You want to see which genres of recipe exist and which recipes your
  project already has.

A genre is a kind of render with a checklist of questions and a
skeleton of its own. A recipe that fits no genre is still legitimate.

## The command

```
/recipe [genre | recipe] [slug]
```

The slug names the project; where it is ambiguous, Claude asks.

For a first look, type it bare:

```
/recipe
```

For a guided composition, name a genre and the project:

```
/recipe presentation example-slug
```

For an iteration, name the recipe instead of a genre:

```
/recipe example-recipe example-slug
```

## What happens

1. Bare `/recipe` reports the roster. Claude lists the genres, each
   with a one-line description, and the recipes of the project with
   their versions. It recommends a fit where the conversation
   suggests one.

   You should now see the list of genres and the project's recipes.

2. With a genre, Claude works through that genre's checklist with you.
   It offers options and trade-offs, and the decisions are yours. The
   checklists are in [Recipe genres](../reference/recipe-genres.md).

   You should now see Claude asking the genre's questions one after
   another.

3. The checklist closes with the language question. The render is in
   one language, or in several where the genre allows it: the first is
   the primary and the rest are its translations. Claude proposes the
   project's language from its project file and asks. It never assumes
   it.

   You should now see a proposal of the project's language, awaiting
   your answer.

4. Claude composes the recipe from the genre's skeleton. Unused
   placeholders are deleted, and so are the skeleton's comments except
   the line that names the skeleton. The recipe is written once per
   round, on your confirmation.

   You should now see the recipe written and its version named.

5. With the name of an existing recipe instead of a genre, Claude
   iterates that recipe, through its genre's checklist where one fits
   and conversationally otherwise.

   You should now see Claude asking what you want changed in the
   recipe.

6. A recipe outside any genre is composed conversationally from the
   base skeleton. A recipe has the same parts either way: its inputs,
   its instructions, optionally a format section for the files to be
   made, and the template of the render.

7. After writing, Claude offers `/render <recipe>` as the next step.

   You should now see the offer to render.

## The genres of today

- presentation: a slide-by-slide deck definition, with a plain
  `.pptx` from `/render` and a designed one from `/publish`.
- readme: the project's README, regenerated at every release.
- release-notes: one section per release in six fixed groups, derived
  from the records of the chain's history logs.
- screenplay: a teaching video of a terminal conversation cut from
  session records, made into a video or into the events of the player
  page by a script. See
  [Make a teaching video from a recipe](make-a-video-from-a-recipe.md).
- user-stories-export: a project's user stories as the export that
  is handed over, one heading per story, for pasting into a wiki or a
  tracker. See [Write user stories](write-user-stories.md).

## What you have afterwards

- A recipe in the project's `recipes/` folder.
- Its history companion, `recipes/<recipe>.history.md`, created with
  the recipe from the history template.
- A version of 0.x. A recipe carries a version and no status. It
  stays 0.x unless you name an integer. Claude never proposes one.

## If something goes wrong

- The name you gave is neither a genre nor an existing recipe of the
  project: Claude lists the genres that exist and stops. Check the
  spelling against the roster.
- The project is ambiguous: Claude asks which slug is meant.

## A worked example

You type:

```
/recipe presentation example-slug
```

Claude works through the presentation checklist with you, one
question at a time, and closes with the language question. It proposes
the language from the project file of `example-slug`, and you confirm
it or name another. Claude shows the composed recipe and asks whether
to write. On your confirmation it writes the recipe at version 0.1
with its history companion, and offers `/render` for the new recipe.
Rendering is described in
[Render an output](render-an-output.md).

## See also

- [Renders and recipes](../about/renders-and-recipes.md): why the recipe is iterated and the render never edited.
- [Recipe genres](../reference/recipe-genres.md): each genre's checklist in full.
- [Render an output](render-an-output.md): generating the render.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md): the screenplay genre from recipe to played video.
- [Write user stories](write-user-stories.md): the stories the export genre renders.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
