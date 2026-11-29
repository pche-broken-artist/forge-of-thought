---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 569c9c1ef85489cd
inputs:
  - .claude/skills/publish/SKILL.md
  - templates/ledger.md#Published
  - projects/forge/10-intent.md#POS.0590
  - projects/forge/10-intent.md#POS.1910
---

# Publish a designed file

`/publish` makes the designed Word or PowerPoint file of a recipe,
through a model and its document skills, and puts it into the
project's `published/` folder. This page is for you, the principal
(the person whose thinking is forged), when a render is read and
approved and a finished `.docx` or `.pptx` is wanted.

## When to use it

Use it when the render of a recipe says what you want and you want
the designed file of it. The command is started by you only. No other
command runs it, and Claude never runs it on its own judgement. A
published file that has gone stale is reported, never remade by
itself.

It makes a file and sends nothing anywhere.

## The command

```
/publish <recipe> [slug]
```

`<recipe>` is the name of a recipe of the project, `slug` the project
where Claude cannot tell it from context.

Two things come before it:

- The render must exist. `/publish` never renders: it publishes the
  Markdown as it lies on disk, the text you have read. The Markdown
  and the plain file are made first, as [Render an
  output](render-an-output.md) describes.
- The recipe must have a `## Format` section. A recipe without it ends
  at the Markdown, and a screenplay has no published file.

## What happens

1. Claude reads the recipe. Where the recipe does not exist, it says
   so and stops.
   You should now see the recipe found, or the stop.
2. Claude checks the repository. The command runs on `main` only, and
   a repository behind or diverged from its origin is refused;
   [Pull from the remote](pull-from-the-remote.md) says how to bring
   it current. Where the origin could not be reached, Claude says so
   with git's reason and goes on only on your word.
   You should now see the repository accepted, or the refusal with
   its reason.
3. Claude reads the `## Format` section. Where the recipe has none,
   it says so and stops. Where the section names no format, it asks
   once and offers to bring the recipe in line through `/recipe`.
   You should now see the format, `.pptx` or `.docx`, named.
4. Claude looks for the render, `renders/<recipe>.md` or the path the
   recipe's `output:` gives. Where it does not exist, Claude says so
   and stops.
   You should now see the render found.
5. Where the render is stale, Claude names the version that differs
   before anything runs and waits for your word: publish as it is, or
   stop so that you can render first. Staleness is defined in
   [Render provenance](../reference/render-provenance.md).
   You should now see either no remark, because the render is
   current, or the question.
6. Claude says in one line what runs and that it takes minutes, then
   runs the script of the format, `md2pptx.py` or `md2docx.py`, with
   `--engine claude`. What the scripts need installed is in
   [Scripts](../reference/scripts.md).
   You should now see the one line, and after some minutes the end of
   the run.
7. Claude checks that the file exists, writes its companion, remakes
   the ledger and reports what was published from what.
   You should now see the report.

## What you have afterwards

- The designed file in `published/`, named after the recipe, with the
  extension of its format.
- A companion `published/<recipe>.md` beside it, which records what
  the file was made from. The format is described in [Render
  provenance](../reference/render-provenance.md).
- A row in the Published table of the ledger (the file of state that
  the forge makes at read time from the documents). The row shows the
  file, its recipe, the render it was made from, the model and the
  date. Its state is `current` while the render is the one the
  companion names, and `stale` once the render is newer.

A stale published file is only shown. To remake it, run `/publish`
again on your word.

## Changing the file

The designed file is never edited by hand, because it is an output
made from the render. What you want to change you copy first under a
name of your own. That copy, or a PDF you save from Word or
PowerPoint, is yours: it is kept in `published/` with no companion and
no check. The reasons are in [Renders and
recipes](../about/renders-and-recipes.md).

## If something goes wrong

- The recipe does not exist: Claude says so and stops.
- The recipe has no `## Format` section: it ends at the Markdown, and
  Claude says so and stops.
- The render does not exist: Claude says so and stops. Render first.
- The repository is behind or diverged from its origin: the command
  is refused. Bring it current as [Pull from the
  remote](pull-from-the-remote.md) says.
- The origin could not be reached: Claude says so with git's reason
  and goes on only if you say so.
- The run fails: no companion is written, so the ledger shows no new
  row for it.

## A worked example

The recipe is `team-pitch`, its Format section names a Word file, and
the project slug is `my-project`. You have rendered it and read the
render.

```
/publish team-pitch my-project
```

Claude finds the recipe and the render, finds the repository on
`main` and level with its origin, and sees the render current. It says
that the Word file is being made and that this takes minutes. When the
run ends, `published/team-pitch.docx` and `published/team-pitch.md`
stand in the project, and the Published table of the ledger shows the
file as `current`.

You edit the render and render again. The table now shows the file as
`stale`. You run `/publish team-pitch my-project` once more to remake
it.

## See also

- [Render an output](render-an-output.md): the Markdown and the plain
  file that come first.
- [Pull from the remote](pull-from-the-remote.md): the pull that
  brings a repository behind its origin current.
- [Render provenance](../reference/render-provenance.md): the
  published companion and the definition of a stale render.
- [Scripts](../reference/scripts.md): `md2pptx.py` and `md2docx.py`,
  the `claude` engine and what it needs.
- [Renders and recipes](../about/renders-and-recipes.md): why the
  forge's files are never edited by hand and what the principal's own
  files beside them are.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
