---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: b43389fd6fea838b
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

This page shows how you compose a new render recipe, or iterate an
existing one, with `/recipe`. A recipe is the versioned file that says
how one render is made; the render is generated from it and never
edited by hand. The page is for the principal (the person whose
thinking is being forged) who wants a recipe made together with Claude.

## When to use it

- You need a new render, such as a deck, a README or release notes,
  and no recipe for it exists yet.
- A recipe exists and its render is not what you want: you change the
  recipe, never the render.
- You want to see which genres of recipe there are and which recipes
  the project already has.

## The command

```
/recipe [genre | recipe] [slug]
```

The slug is the project's. A line that can be typed as it stands:

```
/recipe presentation <slug>
```

Three forms of the command:

- Bare `/recipe` shows the roster.
- `/recipe <genre>` composes a recipe through that genre.
- `/recipe <recipe>`, with the name of a recipe the project already
  has, iterates it.

## The genres

A genre is a guided way of composing one kind of recipe: Claude asks
the questions of the genre and composes the recipe from the genre's
skeleton. The five genres of today:

- `presentation`: a slide-by-slide deck definition, with a plain
  PowerPoint file from `/render` and a designed one from `/publish`.
- `readme`: the project's README, regenerated at every release.
- `release-notes`: the notes of a thought project, one section per
  release in six fixed groups, derived from the history records of the
  chain.
- `screenplay`: a teaching video of a terminal conversation cut from
  session records, made into a video or into the events of the player
  page by a script.
- `user-stories-export`: the project's user stories as the export you
  hand over, one heading per story and its parts on lines of their
  own.

The full checklist of each genre is on [Recipe genres](../reference/recipe-genres.md).

A recipe that fits no genre is legitimate. Claude composes it with you
in conversation from the base skeleton of a recipe.

## What happens

1. **Bare `/recipe`: the roster.** Claude lists the genres, each with
   one line, and the recipes the project already has, each with its
   version. It recommends a fit where the conversation suggests one.
   If the project is ambiguous, it asks which.
   You should now see the genres and the project's recipes side by
   side.
2. **`/recipe <genre>`: Claude resolves the name.** If the name is a
   genre, it follows that genre. If it is not a genre but a recipe of
   the project, it iterates that recipe, through its genre where one
   fits and otherwise in conversation. If it is neither, Claude lists
   the genres and stops.
   You should now see either the first question of the genre or the
   list of genres.
3. **Claude interviews you.** It goes through the genre's checklist
   with options and trade-offs; the decisions are yours. The checklist
   closes with the language question: the recipe declares one
   language, or several where the genre allows a primary language and
   its translations. Claude proposes the project's language from its
   project file and asks; it never assumes.
   You should now see a question about the language of the render.
4. **Claude composes the recipe.** It uses the genre's skeleton and
   deletes unused placeholders and the template's comments, keeping
   the one line that names the skeleton. It writes once per round, when
   you confirm. A recipe carries a version and no status. It is
   versioned 0.x, and an integer only where you name one. Its history
   goes into a companion file made beside the recipe.
   You should now see the recipe in the project's `recipes/` folder,
   with its history file beside it.
5. **Claude offers the next step.** It offers `/render <recipe>`, which
   makes the render from the recipe.
   You should now see that offer.

## What you have afterwards

- A recipe, `recipes/<recipe>.md`, with its inputs, audience,
  instructions, the optional format and the template of the render.
- Its history companion, `recipes/<recipe>.history.md`.
- The offer to render it. How the render is made is on
  [Render an output](render-an-output.md).

## If something goes wrong

- The name you gave is neither a genre nor a recipe of the project:
  Claude lists the genres and stops. Type the command again with one
  of them.
- The project is ambiguous: Claude asks which project is meant. Give
  the slug as the second argument.

## A worked example

You want a README for a project with the slug `<slug>`.

```
/recipe readme <slug>
```

Claude asks who the README is written for, which documents feed it,
what its essence must say, which facts of the project's state appear
and what must not appear. You answer; Claude offers options where
there are any. It then asks the language question and proposes the
language of the project. You confirm one language. Claude writes
`recipes/readme.md` at version 0.1 with its history file and offers
`/render readme`. You run it and read the render. If it is not what you
want, you type `/recipe readme <slug>` again, and Claude iterates the
recipe.

## See also

- [Renders and recipes](../about/renders-and-recipes.md): why the recipe is iterated and the render never edited.
- [Recipe genres](../reference/recipe-genres.md): each genre's checklist in full.
- [Render an output](render-an-output.md): generating the render.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md): the screenplay genre from recipe to played video.
- [Write user stories](write-user-stories.md): the stories the export genre renders.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
