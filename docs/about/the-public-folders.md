---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: d868a118864f38d2
inputs:
  - .claude/reference/development.md#The files of the public repository
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/40-solution-design.md#SOL.0660
  - projects/forge/40-solution-design.md#SOL.1040
  - .claude/skills/work/SKILL.md
  - .claude/skills/man/SKILL.md
  - .claude/skills/render/SKILL.md
---

# The public folders of the engine

The public folders of the engine are two folders of its `docs/`,
`docs/videos/` and `docs/articles/`, where a project puts the files
it shows in public. This page explains what may go out into them,
how a file gets there, what stays behind in the project and why the
engine hosts these files at all. It is for anyone who uses the
forge, extends it or weighs it.

## What it is

The engine is the repository a user clones: the forge's own files,
with every project kept in a repository of its own beside it. One
installation of the forge is an instance. The person whose thinking
is forged is the principal.

A project may send a file of its own out of the project into the
engine's repository. It does so by an `output:` path:

- a recipe (the versioned file a render is made from) names in its
  `output:` the file its Format makes, or the picture it draws;
- a work specification (the file that says what a work product is
  and how it is made) names in its `output:` the file of the work
  product.

Where the file goes depends on what it is:

- a video's file goes into `docs/videos/`;
- any other file goes into `docs/articles/`, a picture a recipe
  draws among them.

Without an `output:` the file stays in the project.

The engine is public on GitHub and served by GitHub Pages from
`docs/`. It is the one public place of an instance. The project that
made the file stays where its sources require it to stay, for
example a private repository.

## How it works

### The engine carries the file only

Everything else stays in the project:

- the recipe or the specification;
- the render;
- its provenance;
- its history.

Whoever has the project makes the file again.

Of a recipe, only the file its Format makes or the picture it draws
may go out. The Markdown render always stays in the project's
`renders/`. How a render is made is on
[Render an output](../use/render-an-output.md).

### What goes out is chosen file by file

The choice is made in the recipe or in the specification, file by
file. A video kept for the company names no `output:` and stays in
the project.

When a work specification names an `output:` path into
`docs/articles/`, Claude copies the file there as it lies, when it
makes the file. The copy is then scanned for instance facts, as a
render is. A hit is said aloud and judged by the principal. The file
an article is, and how it is made, is explained on
[The work product](the-work-product.md), and the steps are on
[Work a work product](../use/work-a-work-product.md).

The principal reads the file before the engine is saved. That
reading is the clearing of a public version, in one step.

### The documentation leaves both folders alone

Neither folder belongs to the documentation. The run that generates
the documentation, and its checks, generate and verify the pages
around the two folders and leave them alone. What the documentation
is, is explained on [The documentation](the-documentation.md).

### The folder of videos

The files of `docs/videos/` stand in the order of their names. One
page of the folder plays them. The forge keeps that page current
with the folder, never by hand. What a teaching video is made of and
how its page plays it is explained on
[The screenplay and its player](the-screenplay-and-its-player.md),
and sending a player file out is on
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

Video files never enter the tree. They go out as assets of a
release.

### The folder of articles

An article is listed in the documentation's index, in a section of
its own. Each entry gives the article's title, linked, and its
opening paragraph as its line.

The manual of the forge (the command `/man`) reads an article when
it is asked with `--deep`. It reads the one article it names, and
from nowhere else. It reads the article's headings first, then only
the part or parts that answer the question. How to ask the manual
is on
[Look up a command, or ask how to do something](../use/look-up-a-command.md).

### GitHub Pages

The principal switches GitHub Pages on once, by hand. The files are
served as they lie.

## Why

**Why the engine hosts the files.** The engine is public, while a
project stays where its sources require. The engine is therefore the
one public place of an instance, and a file the project wants to show
goes there.

**Why only the file goes out.** The reason is not recorded beyond
this: whoever has the project makes the file again from it.

**Why the choice is made file by file and cleared in one step.** The
reason is not recorded.

**Why the documentation leaves the folders alone.** The reason is
not recorded.

**Why the video player is one page with the list built in.** GitHub
Pages cannot list a folder, so the list of files is embedded in the
page. The page is a single file because one file is one thing to
serve and to copy.

**Why an article is kept as it lies.** A generated page of the
article would retell it. The article is therefore published as it
lies, rather than turned into a page of the documentation.

**Why the articles have a folder of their own.** The player page
lists every file of its own folder. An article in `docs/videos/`
would be listed by the player, so the articles stand in a folder
beside it.

**Why video files stay out of the tree.** The reason is not
recorded.

**Why GitHub Pages is switched on by hand.** The reason is not
recorded.

## A worked example

A project has a work specification for a short article,
`<slug>`, that it wants to show in public. Its `## Making` section
carries one line:

```
output: docs/articles/<slug>.md
```

When the work product is made:

1. Claude makes the file in the project, as for any work product.
2. Claude copies it, as it lies, to `docs/articles/<slug>.md` in the
   engine.
3. The copy is scanned for instance facts. Any hit is said aloud and
   the principal judges it.
4. The documentation's index is renewed, and the article appears in
   its section of articles with its title and opening paragraph.
5. The principal reads the file before the engine is saved. That
   reading clears it for public view.

The specification, its history and everything else about the article
stay in the project. Without the `output:` line, the file would have
stayed in the project too.

## See also

- [The screenplay and its player](the-screenplay-and-its-player.md):
  what a teaching video is made of and how its page plays it.
- [The work product](the-work-product.md): the work product, whose
  file an article is.
- [The documentation](the-documentation.md): the documentation,
  which the two folders are not.
- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md):
  sending a player file out.
- [Work a work product](../use/work-a-work-product.md): sending an
  article out.
- [Render an output](../use/render-an-output.md): the render, whose
  picture may go out by the recipe's `output:`.
- [Look up a command, or ask how to do something](../use/look-up-a-command.md):
  the manual, whose `--deep` answer reads an article.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
