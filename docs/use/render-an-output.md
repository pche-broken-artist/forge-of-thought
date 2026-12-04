---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 1685e57190c342ac
inputs:
  - .claude/skills/render/SKILL.md
  - scripts/docs-check.py
  - projects/forge/10-intent.md#POS.1910
---

# Render an output

This page shows how to regenerate a render, and its plain file, with
`/render`. A render is an audience-specific output generated from a
project's documents, such as a pitch or a summary. It is written for
the principal (the person whose thinking is forged), who runs the
command whenever a recipe or its inputs have changed.

## When to use it

- A recipe or one of its inputs has changed and the render is
  out of date.
- A render does not exist yet and its recipe does.
- You want the plain `.docx`, `.pptx` or video file made again beside
  the render.

A render is regenerated only on this command or by `/release`. Claude
never regenerates one on its own judgement. It tells you a render is
stale and offers.

## The command

```
/render <recipe> [slug]
```

For example, for a recipe named `executive-summary` in a project with
the placeholder slug `example-project`:

```
/render executive-summary example-project
```

The slug is optional where the project is clear from context. If the
recipe `recipes/<recipe>.md` does not exist, Claude offers to compose
it with `/recipe` and stops.

## What happens

1. Claude reads the recipe and its declared inputs from disk. Where
   the recipe reads the ledger (the state file made at read time from
   the documents), Claude makes it first with its script.

   You should now see the recipe and its inputs read at their current
   versions.

2. A subagent (an isolated helper that sees only what it is given, not
   this conversation) generates the Markdown from the recipe and its
   inputs alone. It writes `renders/<recipe>.md`, or the path of the
   recipe's `output:` if the recipe declares one. The file opens with
   provenance front-matter (see [Render provenance](../reference/render-provenance.md)).

   You should now see the render file written, opening with its
   front-matter.

3. Where the recipe declares `languages:`, the subagent writes the
   primary render first and then one translation per language, each as
   a file of its own, `renders/<recipe>.<lang>.md`. A translation
   follows the primary scene for scene and line for line. Nothing is
   re-cut.

   You should now see one file per declared language.

4. Back in the session (the running conversation with Claude), the
   file is scanned mechanically for facts of your installation with
   `python scripts/docs-check.py --file <render>`. A hit is said
   aloud and you judge it.

   You should now see either no hit, or a hit named for you to judge.

5. Claude verifies that the file exists and that its provenance is
   correct. The ledger's Renders table reads that provenance. Nobody
   writes a row. Claude remakes the ledger and reports what was
   rendered from what.

   You should now see a report of the render and its inputs.

6. Where the recipe has a `## Format` section, the plain file is made
   beside the render:
   - a `.docx` or a `.pptx` through pandoc
   - for a screenplay, the video or the player file through
     `scripts/md2video.py`, at the render or at the recipe's `output:`
     (see [Make a teaching video from a recipe](make-a-video-from-a-recipe.md))

   A missing tool is said aloud, and the render stands.

   You should now see the plain file beside the render, or a message
   naming the tool that is missing.

7. Where the Format names `png`, the render's own run draws the
   picture and writes it to `renders/<recipe>.png`. The Markdown
   render then holds the provenance and a link to the picture and
   nothing else. Nothing is converted afterwards.

   You should now see the picture file and a render that only links
   to it.

8. Where a published file of the recipe exists, Claude tells you it
   is now older than its render. It remakes nothing: the designed
   file is made through a model, on its own command (see
   [Publish a designed file](publish-a-designed-file.md)).

   You should now see that notice, if a published file exists.

## What you have afterwards

- The render, `renders/<recipe>.md` or the recipe's `output:` path,
  with provenance front-matter.
- One translation file per further language, where the recipe
  declares `languages:`.
- The plain file or the picture, where the recipe has a `## Format`
  section.
- A ledger remade, its Renders table reading the new provenance.

The render and its plain file are never edited by hand: change the
recipe or its inputs and regenerate. A file you make yourself from
them and keep in `renders/` under a name of its own, such as an edited
copy or a PDF saved by hand, is yours. It is kept in git and the forge
leaves it alone (see [Renders and recipes](../about/renders-and-recipes.md)).

## If something goes wrong

- The recipe does not exist: Claude offers to compose it with
  `/recipe` and stops.
- The scan finds an instance fact: it is said aloud and you judge it.
  A fact that does not belong is regenerated out, never edited by
  hand.
- A tool for the plain file is missing (pandoc, or Pillow and ffmpeg
  for a video): the render stands, the plain file is not made, and
  Claude says so. Install the tool and run the command again.

## A worked example

A recipe `executive-summary` in the project `example-project` declares
`languages:` with a primary language and a second language, and has a
`## Format` section naming `docx`.

You type:

```
/render executive-summary example-project
```

Claude finds that the recipe's inputs do not include the ledger, so it
makes no ledger first. The subagent writes
`renders/executive-summary.md` in the primary language, then
`renders/executive-summary.<lang>.md` for the second language, the
translation citing the primary render in its provenance. The scan of
each file finds no instance fact. Claude verifies the provenance,
remakes the ledger and reports each render with its inputs. Pandoc
then makes a `.docx` beside each render. A published file of the
recipe exists, so Claude tells you it is now older than its render.

## See also

- [Render provenance](../reference/render-provenance.md): the
  front-matter block and the one definition of stale.
- [Publish a designed file](publish-a-designed-file.md): the designed
  file, made through a model.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md):
  the screenplay's formats in full.
- [Renders and recipes](../about/renders-and-recipes.md): why a render
  is generated and never a source of truth, and what becomes of the
  principal's own files beside it.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
