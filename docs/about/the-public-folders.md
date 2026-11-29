---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 9e0c3f44c08523ee
inputs:
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/40-solution-design.md#SOL.0660
  - projects/forge/40-solution-design.md#SOL.1040
  - .claude/skills/work/SKILL.md
  - .claude/skills/man/SKILL.md
---

# The public folders of the engine

The public folders are the two places in the engine where a project
shows a file of its own in public: `docs/videos/` and
`docs/articles/`. This page is for whoever wants to show something in
public, extends the forge or judges it. It says what may go out, how
it goes out and why the engine hosts it. A term not explained here
stands in the [Glossary](../reference/glossary.md).

## What it is

A project of the forge may send a file out of itself into the engine's
repository. The sending is one `output:` path. Two kinds of file go
out, each into a folder of its own:

| What sends it | What goes out | Folder of the engine |
|---|---|---|
| a recipe (the file that says how a render is made) | its player file, which plays a teaching video in a browser | `docs/videos/` |
| the specification of a [work product](the-work-product.md) | the file of the work product, an article | `docs/articles/` |

The engine is public on GitHub, and GitHub Pages serves it from
`docs/`. It is the one public place of the principal's instance. The
principal is the person whose thinking is forged, and an instance is
one installation of the forge. The project that made the file does not
move: it stays where its sources require, for example in a private
repository.

The player file and its page are explained in
[The screenplay and its player](the-screenplay-and-its-player.md).

## How it works

**What the engine carries.** The engine carries the file only. Whoever
has the project makes the file again. The project keeps the rest:

- the recipe or the specification
- the render
- the provenance (what the file was made from)
- the history

**What goes out.** It is chosen file by file, in the recipe or in the
specification. A video kept for the company names no `output:`. It
stays in the project's `renders/`. How a player file is sent is
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md),
how an article is sent is
[Work a work product](../use/work-a-work-product.md).

**The copy and the scan of an article.** The `output:` line stands in
the part of the specification that says how the file is made,
`## Making`. When the file is made, Claude copies it into
`docs/articles/` as it lies. The copy is scanned for instance facts,
as a render is. Claude says every hit aloud, and the principal judges
it.

**The clearing.** The principal reads the file before the engine is
saved. This reading is the clearing of a public version, and it is one
step.

**Beside the documentation.** Both folders are flat. Neither belongs to
[the documentation](the-documentation.md), although they lie in the
same `docs/`. The documentation run and its checks generate and verify
the documentation around them and leave them alone.

**How the videos are shown.** The player files stand in the order of
their names. One page of the folder, `docs/videos/index.html`, plays
them. The forge keeps it current: the page is written anew from its
template, `templates/html-player.html`, whenever the script that makes
the player files writes into the folder. What is edited is the
template, never the page. The index of the documentation does not list
the folder.

**How an article is found.** The documentation's index has a section
Articles. It lists each article by its title, which is a link, and its
opening paragraph. So the manual, `/man`, finds an article for a
question on why the forge works as it does. Of an article chosen,
Claude reads the headings first, then the part that answers, never the
whole. How to ask is
[Look up a command, or ask how to do something](../use/look-up-a-command.md).

**The video files.** Files in `.mp4` never enter the tree of the
engine. They go out as assets of a release.

**GitHub Pages.** The principal switches it on once, by hand, on `main`
and `/docs`. The files are then served as they lie: an empty file,
`docs/.nojekyll`, sees to it. The documentation keeps being read in
the repository view.

### A worked example

A project `garden-plan` lies in a private repository. It has an article
as a work product, `work/why-we-plan-in-rows.md`, and the article is to
be read in public. The `## Making` of its specification carries one
line:

```
output: docs/articles/why-we-plan-in-rows.md
```

1. The file is made in the project, on the principal's word.
2. Claude copies it as it lies to the engine's
   `docs/articles/why-we-plan-in-rows.md`.
3. The copy is scanned, and the principal judges each hit.
4. Claude renews the index, whose section Articles now lists the
   article by its title and opening paragraph.
5. The principal reads the file, and then the engine is saved.

The engine now has the article. The specification, its history and the
project's sources are still only in `garden-plan`.

## Why

**Why the engine hosts it.** A project must stay where its sources
require, and that may be a private place. The engine is public
already. A file sent there is seen, and the project behind it is not
moved.

**Why the article is kept as it lies.** The alternative was a generated
page of the documentation made from it. Such a page would retell the
article.

**Why the articles have a folder of their own.** The alternative was to
put them into `docs/videos/`. The player page lists every file of its
folder, so the articles would stand among the videos.

**Why the list of videos is embedded in the page.** GitHub Pages cannot
list a folder, so the page carries the list of its files. The cost is
that a script touches a page of the engine.

**Why the page is a single file.** The alternative was a page with
scripts and styles beside it. One file is one thing to serve and to
copy.

**Why the files are flat and the videos stay out of the tree.** The
reason is not recorded.

**Why the videos follow their names.** The order of names was the
principal's choice for now, over an outline and over folders as
sections. The reason is not recorded.

## See also

- [The screenplay and its player](the-screenplay-and-its-player.md):
  what a teaching video is made of and how its page plays it.
- [The work product](the-work-product.md): the work product, whose file
  an article is.
- [The documentation](the-documentation.md): the documentation, which
  the two folders are not.
- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md):
  sending a player file out.
- [Work a work product](../use/work-a-work-product.md): sending an
  article out.
- [Look up a command, or ask how to do something](../use/look-up-a-command.md):
  the manual, which may answer from an article.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
