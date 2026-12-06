---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: a00fe27af1c10e7e
inputs:
  - .claude/skills/render/SKILL.md
  - scripts/docs-check.py
  - projects/forge/10-intent.md#POS.1910
---

# Render an output

This page shows how you regenerate a render, and its plain file, from its recipe with `/render`. It is for the principal, the person whose thinking is forged and who gives the commands. A render is an output generated from the documents of a project, and a recipe is the versioned file that says what it is made from.

## When to use it

Use `/render` when a render is missing, when it is stale, or when you have changed its recipe and want to see the result. A render is stale when a version cited in its provenance differs from the current version of that file, or when a cited file no longer exists; the exact block and the definition are on [Render provenance](../reference/render-provenance.md).

A render is regenerated only on this command or by `/release`. Claude never regenerates one on its own judgement: it reports a stale render and offers.

## The command

```
/render <recipe> [slug]
```

`<recipe>` is the name of a file in `recipes/`, without the extension. `[slug]` is the project; leave it out where the project is clear from the context, and Claude asks where it is not. Terms of the forge are in the [Glossary](../reference/glossary.md).

## What happens

1. Claude reads `recipes/<recipe>.md`. If the recipe does not exist, it offers to compose one with `/recipe` and stops.

   You should now see the recipe found, or the offer to compose it.

2. Claude reads the inputs the recipe declares, from disk, at their current versions. Where the recipe reads the ledger, Claude first makes it with its script, because the ledger is made at read time and the render reads the file on disk.

   You should now see the inputs read.

3. Claude generates the Markdown in isolation. A subagent (an agent Claude starts for one job, which sees nothing of your conversation) reads the recipe and its inputs alone and writes the file. The render is therefore derived from the documents, not from what was said about them.

   You should now see the render written to `renders/<recipe>.md`, or to the recipe's `output:` path where it declares one. It opens with the provenance front-matter.

4. Where the recipe declares `languages:`, the subagent writes the primary render first. It then writes one translation per language as a file of its own, `renders/<recipe>.<lang>.md`, scene for scene and line for line. Nothing is re-cut.

   You should now see one file per language, each translation citing the primary render it was made from.

5. Back in the session (the running conversation with Claude), the file is scanned mechanically for instance facts with `python scripts/docs-check.py --file <render>`. An instance fact is a value that belongs to one installation, such as a name. A hit is said aloud and you judge it. A fact that has to go is regenerated out, never edited by hand. A public fixed text of the recipe, or a fact of the engine's own history, stands.

   You should now see either no hit, or each hit named for your judgement.

6. Claude verifies that the file exists and that its provenance is correct. The ledger's Renders table reads that provenance, and nobody writes a row. Claude remakes the ledger and reports what was rendered from what.

   You should now see the report of the render and its inputs.

7. Where the recipe has a `## Format` section, the plain file is made beside the render:
   - a `.docx` or a `.pptx` through pandoc, with the reference document and page size the section names;
   - for a screenplay, the video or the player file through `scripts/md2video.py`, at the render or at the recipe's `output:`.

   The screenplay's formats are on [Make a teaching video from a recipe](make-a-video-from-a-recipe.md). If a tool is missing, Claude says so aloud and the render stands without its plain file.

   You should now see the plain file beside the render, or the missing tool named.

8. Where the Format names `png`, the picture is drawn in the render's own run and written to `renders/<recipe>.png`. The Markdown render then carries the provenance and a link to the picture, and nothing else.

   You should now see the picture in `renders/`.

9. Where a published file of the recipe exists, Claude tells you it is now older than its render. It remakes nothing.

   You should now see the notice that the published file is older. The designed file is made through a model by a command of its own: [Publish a designed file](publish-a-designed-file.md).

## What you have afterwards

- The render, `renders/<recipe>.md` or the recipe's `output:` path, opening with its provenance.
- One translation per language, where the recipe declares `languages:`.
- The plain file, where the recipe has a `## Format` section; the picture, where the Format names `png`.
- A remade ledger whose Renders table lists the render.

The render and its plain file are never edited by hand. To change them, change the recipe or its inputs and run `/render` again; why a render is not a source of truth is on [Renders and recipes](../about/renders-and-recipes.md).

A file you make yourself from them and keep in `renders/` under a name of its own is yours: it is kept in git and left alone by the forge. The reason is on [Renders and recipes](../about/renders-and-recipes.md).

## If something goes wrong

- The recipe does not exist: Claude offers to compose it with `/recipe` and stops.
- The instance-fact scan reports a hit: Claude says it aloud and you judge it; a fact that must go is regenerated out.
- A tool of the plain file is missing (pandoc, or Pillow and ffmpeg for a video): Claude says so aloud, the render stands and the plain file is not made.

## A worked example

You have a recipe `recipes/overview.md` that reads the ledger and declares no languages and no `## Format`.

```
/render overview my-project
```

Claude makes the ledger of `my-project`, reads the inputs the recipe declares, and starts a subagent that writes `renders/overview.md` with its provenance. Claude scans the file for instance facts and finds none, verifies the provenance, remakes the ledger and reports that `overview` was rendered from its inputs. The recipe has no `## Format` section, so the run ends at the Markdown.

## See also

- [Render provenance](../reference/render-provenance.md): the front-matter block and the one definition of stale.
- [Publish a designed file](publish-a-designed-file.md): the designed file, made through a model.
- [Make a teaching video from a recipe](make-a-video-from-a-recipe.md): the screenplay's formats in full.
- [Renders and recipes](../about/renders-and-recipes.md): why a render is generated and never a source of truth, and what becomes of the principal's own files beside it.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
