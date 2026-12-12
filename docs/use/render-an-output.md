---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: e62fb96b6be9cc1f
inputs:
  - .claude/skills/render/SKILL.md
  - scripts/docs-check.py
  - scripts/hook-shell.py
  - templates/recipe.md
  - projects/forge/10-intent.md#POS.1910
---

# Render an output

`/render` regenerates a render, an audience-specific Markdown file made
from the documents of a project, from its recipe, and then makes the
plain file beside it where the recipe asks for one. This page is for
you as the principal (the person whose thinking is being forged) who
wants a render brought up to date.

## When to use it

- A recipe was iterated and its render must follow.
- A render is stale, that is, a file it cites has changed or is gone
  (see [Render provenance](../reference/render-provenance.md)), and you
  want it current.
- A recipe's translation or its plain file (`.docx`, `.pptx`, a video,
  a player page or a picture) must be made again.

A render is regenerated only on this command or by `/release`. Claude
never regenerates one on its own judgement: it reports a stale render
and offers.

## The command

```
/render <recipe> [slug]
```

`<recipe>` is the name of a file in the project's `recipes/` folder,
without `.md`. `[slug]` is the project; where it is left out, Claude
infers the project from context and asks if it is ambiguous.

## What happens

1. Claude reads `recipes/<recipe>.md`.
   You should now see the recipe found. Where it does not exist, Claude
   offers to compose it with `/recipe` and stops.
2. Claude reads the inputs the recipe declares, from disk, at their
   current versions. Where the inputs name the ledger (the file that
   holds the state of every document), Claude makes it first with its
   script.
   You should now see the inputs read at their current state.
3. A subagent (an isolated Claude run that sees only what it is given)
   generates the Markdown from the recipe and its inputs alone. It does
   not see this conversation.
   You should now see the render written to `renders/<recipe>.md`, or
   to the recipe's `output:` path where it declares one.
4. The render opens with provenance front-matter: the project, the
   recipe and its version, the date and each input with its version.
   You should now see that block at the top of the file.
5. Where the recipe declares `languages:`, the subagent writes the
   primary render first and then one translation per language, each a
   file of its own, `renders/<recipe>.<lang>.md`. Each follows the
   primary scene for scene; nothing is re-cut.
   You should now see one file per language.
6. Back in the session, Claude scans the file mechanically for facts of
   your instance with `python scripts/docs-check.py --file <render>`. A
   hit is said aloud and you judge it.
   You should now see either no hit or each hit named for your verdict.
7. Claude verifies the provenance. The ledger's Renders table reads it,
   so nobody writes a row.
   You should now see a report of what was rendered from what.
8. Where the recipe has a `## Format` section, Claude makes the plain
   file beside the render:
   - `docx` or `pptx` through pandoc.
   - `video` or `html-player` of a screenplay through
     `scripts/md2video.py`, at the render or at the recipe's `output:`
     (see [Make a teaching video from a recipe](make-a-video-from-a-recipe.md)
     for the formats in full, and
     [The public folders of the engine](../about/the-public-folders.md)
     for the engine's folders an `output:` may send a file into).
   - `png`: the render's run writes the drawing code (Pillow) into the
     engine's working folder `tmp/` and Claude runs it as
     `python tmp/<file>.py`. The shell hook puts that command to you
     before it runs, so you answer yes. The picture is written to
     `renders/<recipe>.png`, or to the recipe's `output:` where it
     declares one (the engine's folder of articles is among the places,
     see the same page on the public folders). The Markdown render
     stays in the project's `renders/`, carrying the provenance and a
     link to the picture and nothing else.

   You should now see the plain file beside the render, or the picture
   at its place.
9. Where a published file of the recipe exists, Claude tells you it is
   now older than its render. Nothing is remade; the designed file is
   made only by `/publish` (see
   [Publish a designed file](publish-a-designed-file.md)).
   You should now see that remark.

## What you have afterwards

- The render at `renders/<recipe>.md` or at the recipe's `output:`,
  with provenance at the top.
- One translation file per further language, where the recipe declares
  them.
- The plain file or the picture, where the recipe has a `## Format`.
- A ledger remade, whose Renders table shows the render.

Never edit the render or its plain file by hand: change the recipe and
run `/render` again. A file you make yourself from them and keep in
`renders/` under a name of its own is yours. It stays in git and the
forge leaves it alone. The reason is on
[Renders and recipes](../about/renders-and-recipes.md).

## If something goes wrong

- **The recipe does not exist.** Claude offers to compose it with
  `/recipe` and stops.
- **pandoc is missing, or for a video Pillow or ffmpeg.** Claude says so
  aloud. The render stands and the plain file is not made.
- **The scan finds an instance fact.** Claude says it aloud and you
  judge. A fact that belongs to your instance is regenerated out of the
  render, never edited out by hand.
- **A published file is now older than its render.** This is not an
  error. Run `/publish` when you want the designed file renewed.

Terms used here are in the [Glossary](../reference/glossary.md).

## A worked example

You iterated the recipe `summary` of project `<slug>`, which declares no
`## Format` section.

```
/render summary <slug>
```

Claude reads `recipes/summary.md`, makes the ledger because the recipe
reads it, and starts the subagent. It writes
`renders/summary.md` with the provenance block on top. The scan finds no
instance fact, the provenance checks out, and Claude reports that
`summary` was rendered from the inputs named in the block. No plain file
is made, since the recipe ends at the Markdown.

## See also

- [Render provenance](../reference/render-provenance.md): the front-matter block and the one definition of stale.
- [The public folders of the engine](../about/the-public-folders.md): the engine's folders a recipe's `output:` may send a video's file or a picture into.
- [Publish a designed file](publish-a-designed-file.md): the designed file, made through a model.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md): the screenplay's formats in full.
- [Renders and recipes](../about/renders-and-recipes.md): why a render is generated and never a source of truth, and what becomes of the principal's own files beside it.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
