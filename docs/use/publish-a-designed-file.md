---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 03507883a5dca40e
inputs:
  - .claude/skills/publish/SKILL.md
  - templates/ledger.md#Published
  - templates/recipe.md
  - projects/forge/10-intent.md#POS.0590
  - projects/forge/10-intent.md#POS.1910
---

# Publish a designed file

`/publish` makes the designed Word or PowerPoint file from a render. This page is for you, the principal (the person whose thinking is forged), when the Markdown render is read and you want the `.docx` or `.pptx` that goes to its audience.

## When to use it

Use it when a recipe has a `## Format` section of `pptx` or `docx`, its render exists and you have read it.

Only you start it. No other command runs it, and Claude never runs it on its own judgement.

The render and its plain file come first: see [Render an output](render-an-output.md).

Three cases end without a designed file:

- A recipe without a `## Format` section ends at the Markdown.
- A Format of `png`, `video` or `html-player` has no designed file, so a picture and a screenplay have no published file.
- A recipe that does not exist stops the command.

In the first two, the command says so and stops.

## The command

```
/publish <recipe> [slug]
```

`<recipe>` is the name of a recipe in the project's `recipes/` folder. `[slug]` names the project and may be left out where Claude can tell which one is meant. For example, `/publish board-deck my-project`.

## What happens

1. Claude checks the repository. It works on `main` only. A repository behind its origin, or diverged from it, is refused: bring it current first, as [Pull from the remote](pull-from-the-remote.md) describes. Where the origin could not be reached, Claude says so with git's reason and goes on only on your word.

   You should now see either the next step starting, or a refusal that names the state of the repository.

2. Claude reads the recipe's `## Format` section and decides the file to make, `.pptx` or `.docx`.

   You should now see no stop for a missing or undesigned format.

3. Claude looks for the Markdown render: `renders/<recipe>.md`, or the recipe's `output:` where that names the Markdown file itself. It never renders. What is published is the Markdown as it lies on disk. A missing render stops the command.

   You should now see no stop for a missing render.

4. Where the render is stale, Claude names the version that differs before anything runs. The word is yours: publish as it is, or stop so that you can render first. What stale means is in [Render provenance](../reference/render-provenance.md).

   You should now see the question, if the render is stale, and nothing run until you answer.

5. Claude says in one line what runs and that it takes minutes, then runs the script of the format (`md2pptx.py` or `md2docx.py`, with `--engine claude`). A model makes the file through its document skills, using the template or reference document and the model the Format section names. What the scripts need installed is in [Scripts](../reference/scripts.md).

   You should now see the designed file appear in the project's `published/` folder.

6. Claude verifies that the file exists and writes the companion `published/<recipe>.md`, which records what the file was made from. It then remakes the ledger and reports what was published from what.

   You should now see the report and the companion beside the file.

## What you have afterwards

- The designed file, `published/<recipe>.<pptx or docx>`.
- The companion `published/<recipe>.md`: the project, the file, the recipe with its version, the render with its date and input versions, the model and the date of publishing.
- A row in the Published table of the ledger (the file that records the state of a project's documents), read from the companion. The state is `current` while the render is the one the companion names, and `stale` once the render is newer or missing. A stale published file is reported, never remade by itself.

The designed file is never edited by hand. To change it, copy it first under a name of your own. That copy, or a PDF you save from Word or PowerPoint, is yours: keep it in `published/`. It has no companion and no check. Why the forge's own files stay untouched is in [Renders and recipes](../about/renders-and-recipes.md).

## If something goes wrong

- The recipe does not exist: Claude says so and stops.
- The repository is not on `main`, or is behind or diverged from its origin: the command is refused. Bring it current first.
- The origin could not be reached: Claude names git's reason and waits for your word.
- The render is missing: Claude says so and stops. Run `/render` first.
- The render is stale: Claude names the version that differs and waits for your word.
- The Format names no designed file: Claude says so and stops.
- The run fails: no companion is written, so no row shows a file that was not made.

## A worked example

You have a recipe `team-update` in the project `my-project`, with a Format of `pptx`, and you have rendered and read `renders/team-update.md`.

```
/publish team-update my-project
```

Claude finds the repository on `main` and current, and the render not stale. It says one line: the deck is being made from the render, and it takes minutes. After the run, `projects/my-project/published/team-update.pptx` and `published/team-update.md` exist. The ledger's Published table shows the file as `current`.

You edit the render later and render again. The table now shows the file as `stale`, and you run `/publish team-update my-project` once more when you want the new deck.

## See also

- [Render an output](render-an-output.md): the Markdown and the plain file that come first.
- [Pull from the remote](pull-from-the-remote.md): the pull that brings a repository behind its origin current.
- [Render provenance](../reference/render-provenance.md): the published companion and the definition of a stale render.
- [Scripts](../reference/scripts.md): `md2pptx.py` and `md2docx.py`, the `claude` engine and what it needs.
- [Renders and recipes](../about/renders-and-recipes.md): why the forge's files are never edited by hand and what the principal's own files beside them are.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
