---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: a9deecd5aa32825b
inputs:
  - .claude/skills/render/SKILL.md
  - scripts/docs-check.py
  - projects/forge/10-intent.md#POS.1910
---

# Render an output

This page is for the user who wants to regenerate a render, and its plain file, from its recipe with `/render`. A render is an audience-specific output generated from the project's documents. A recipe is the versioned file that says how it is made. The principal (the person whose thinking is being forged) iterates the recipe, never the render.

## When to use it

Use it when a recipe or one of its inputs has changed and you want the render to follow, or when Claude has told you a render is stale and offered to regenerate it. A render is regenerated only on this command or by `/release`. Claude never does it on its own judgement.

## The command

```
/render <recipe> [slug]
```

The recipe is the name of a file in the project's `recipes/` folder, without the extension. The slug names the project and may be left out when the project is clear from context. Claude asks if it is ambiguous.

```
/render readme my-project
```

## What happens

1. Claude reads `recipes/<recipe>.md`. If the recipe does not exist, it offers to compose one through `/recipe` and stops.

   You should now see the recipe found, or the offer to compose it.

2. Claude reads the inputs the recipe declares, at their current versions, from disk. Where the recipe reads the ledger, Claude makes it first with its script, because the ledger is made at read time.

   You should now see the inputs read, and the ledger remade where the recipe reads it.

3. The Markdown is generated in isolation. Claude hands the work to a subagent (a separate Claude run that sees neither this conversation nor anything but the recipe and its inputs). The render is derived from the documents, not from what was said about them.

   You should now see the subagent at work, and then the file written.

4. The file is written to `renders/<recipe>.md`, or to the recipe's `output:` path where it declares one. An existing file is overwritten, since history lives in git. The render opens with provenance front-matter, which records the recipe and the inputs with their versions. The block is described in [Render provenance](../reference/render-provenance.md).

   You should now see the render, opening with its provenance.

5. Where the recipe declares `languages:`, the first language is the primary render. Each further language is then a translation, written as a file of its own, `renders/<recipe>.<lang>.md`, scene for scene and line for line. Nothing is re-cut. Each translation's provenance names the primary render it was made from.

   You should now see one file per declared language.

6. Back in the conversation, Claude scans the written file mechanically for facts of the instance with `python scripts/docs-check.py --file <render>`. A hit is said aloud and you judge it. A fact of the instance is regenerated out, never edited by hand.

   You should now see either no hit, or a hit named for your judgement.

7. Claude verifies that the file exists and that its provenance is correct, and remakes the ledger. The ledger's Renders table reads the provenance. Nobody writes a row. Claude reports what was rendered from what.

   You should now see a report of what was rendered from what.

8. Where the recipe has a `## Format` section, the plain file is made beside the render:
   - a `.docx` or `.pptx` through pandoc
   - for a screenplay, the video or the player file through `scripts/md2video.py`, at the render or at the recipe's `output:`

   The screenplay's formats are described in [Make a teaching video from a recipe](make-a-video-from-a-recipe.md). If a tool is missing, Claude says so aloud. The render stands and the plain file is not made.

   You should now see the plain file beside the render, or the name of the missing tool.

9. Where the Format names `png`, the picture is drawn in the render's own run and written to `renders/<recipe>.png`. The Markdown render then carries the provenance and a link to the picture, and nothing else. Nothing is converted afterwards.

   You should now see the picture in `renders/`.

10. Where a published file of the recipe exists, Claude tells you it is now older than its render. It remakes nothing. The designed file is made through a model by a separate command, described in [Publish a designed file](publish-a-designed-file.md).

    You should now see the note that the published file is older than its render, where one exists.

## What you have afterwards

- The render in `renders/`, or at the recipe's `output:` path, with its provenance.
- One translation per further language, where the recipe declares them.
- The plain file beside the render, where the recipe has a `## Format` section.
- The ledger remade, its Renders table reading the new provenance.

Do not edit the render or its plain file by hand. To change them, change the recipe or its inputs and run the command again. A file you make yourself from them and keep in `renders/` under a name of its own, such as an edited copy or a PDF saved by hand, is yours. It is kept in git and the forge leaves it alone. The reason is in [Renders and recipes](../about/renders-and-recipes.md).

## If something goes wrong

- The recipe does not exist: Claude offers to compose it through `/recipe` and stops.
- A tool for the plain file is missing (pandoc, or Pillow and ffmpeg for a picture or a video): Claude says so aloud. The render stands and the plain file is not made. Install the tool and run the command again.
- The scan finds an instance fact: Claude says it aloud and you judge it. A public fixed text of the recipe, or a fact of the engine's own history, stands. Otherwise the render is regenerated without it, never edited.

## A worked example

You have changed an input of the recipe `summary` in the project `my-project`, and you type:

```
/render summary my-project
```

Claude reads `recipes/summary.md`, reads its inputs from disk and generates the Markdown in isolation. It writes `renders/summary.md`, opening with provenance that names the recipe and each input with its version. The scan of the file finds nothing. The recipe has a `## Format` section naming `.docx`, so `renders/summary.docx` is made beside it through pandoc. A published file of the recipe exists, so Claude tells you it is now older than its render. You decide whether to publish it again.

## See also

- [Render provenance](../reference/render-provenance.md): the front-matter block and the one definition of stale.
- [Publish a designed file](publish-a-designed-file.md): the designed file, made through a model.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md): the screenplay's formats in full.
- [Renders and recipes](../about/renders-and-recipes.md): why a render is generated and never a source of truth, and what becomes of the principal's own files beside it.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
