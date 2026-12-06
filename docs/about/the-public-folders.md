---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 380a2dc64acba829
inputs:
  - .claude/reference/development.md#The files of the public repository
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/40-solution-design.md#SOL.0660
  - projects/forge/40-solution-design.md#SOL.1040
  - .claude/skills/work/SKILL.md
  - .claude/skills/man/SKILL.md
---

# The public folders of the engine

The public folders of the engine are two folders, `docs/videos/` and
`docs/articles/`, into which a project may send a file it wants to
show in public. This page explains what the two folders are, how a
file reaches them, what stays behind in the project and why. It is
for anyone who uses the forge, extends it or weighs it up.

## What it is

The engine is the repository of the forge itself, the one a user
clones. It is public on GitHub and served by GitHub Pages from its
`docs/` folder. That makes it the one public place of an instance
(one installation of the forge).

A project is different. It stays where its sources require, which
may be a private repository or a company's own code host. So when a
project wants to show a file in public, it sends that file out of
the project into the engine's repository by an `output:` path.

Two kinds of file go out this way:

- a teaching video: a [recipe](../reference/glossary.md) (the
  versioned file that says how a render is made) sends its player
  file into `docs/videos/`; what a teaching video is made of is
  explained in [The screenplay and its player](the-screenplay-and-its-player.md);
- an article: a work specification sends its file into
  `docs/articles/`; the file is the output of a
  [work product](the-work-product.md).

A video kept for the company names no `output:` and stays in the
project.

## How it works

### The engine carries the file only

Only the file itself goes out. Everything it is made from stays in
the project:

- its recipe or its work specification;
- its render;
- its provenance;
- its history.

Whoever has the project can make the file again.

```
  the project (private, where its sources require)     the engine (public)
  ------------------------------------------------     -------------------
  recipe or work specification                         docs/videos/<file>
  render, provenance, history     -- output: path -->  docs/articles/<file>
```

### What goes out, and how it is cleared

What goes out is chosen in the recipe or in the work specification,
file by file. Nothing leaves a project without a line that names it.

An article is copied into `docs/articles/` as it lies, when its work
product is made. The copy is then scanned for instance facts (the
facts of one installation, such as names and accounts, which must
not reach a public file). A hit is said aloud, and the principal
(the person whose thinking is forged, with final authority on all
content) judges it.

The principal reads the file before the engine is saved. That
reading is the clearing of a public version, and it is one step.

### The documentation leaves both folders alone

Neither folder belongs to [the documentation](the-documentation.md).
The documentation run and its checks generate and verify the pages
around the two folders and leave the folders themselves alone. Both
folders are flat.

### The folder of videos

The files of `docs/videos/` stand in the order of their names. One
page of the folder plays them. The forge keeps that page current
with the folder, and nobody edits it by hand. The page is written
anew from its template whenever a file is written into the folder,
with the list of files embedded in it.

Video files themselves never enter the tree of the repository. They
go out as assets of a release.

### The folder of articles

An article is listed in the documentation's index with its title,
linked, and its opening paragraph as its line.

The manual of the forge can read an article too. Asked a question
with `--deep`, it reads the one article it names: its headings
first, then the part or parts that answer, never the whole.

### GitHub Pages

GitHub Pages is switched on by the principal once, by hand, on
`main` and `/docs`. The files are served as they lie. The
documentation keeps being read in the repository view.

## Why

The engine hosts the public files because it is the one public place
of an instance. A project often cannot be public, because its sources
require it to stay where they are. The engine gives the project a
public window without moving the project.

The engine carries the file and nothing else. Because the recipe or
the specification, the render, the provenance and the history stay
in the project, whoever has the project can make the file again.

An article is kept as it lies rather than given a generated page of
the documentation. A generated page would only retell the article.

The articles have a folder of their own beside the videos rather
than sharing `docs/videos/`. The player page lists every file of its
own folder.

The page of the folder of videos carries its list of files embedded.
GitHub Pages cannot list a folder, so the list must be in the page.

Why the clearing is one step, why the documentation leaves the two
folders alone and why GitHub Pages is switched on by hand: the
reason is not recorded.

Why video files stay out of the tree and go out as release assets:
the reason is not recorded.

## A worked example

A project has a work product whose file is a short article. The
principal wants it public.

1. The work specification's `## Making` carries one `output:` line
   with a path into the engine's folder of articles:

   ```
   output: docs/articles/<slug>.md
   ```

2. When the work product is made, its file is copied as it lies to
   `docs/articles/<slug>.md` in the engine.
3. The copy is scanned for instance facts. Any hit is said aloud,
   and the principal judges it.
4. The documentation's index is renewed. The article appears in it
   with its title and its opening paragraph.
5. The principal reads the file before the engine is saved. This
   clears the public version.

The specification, the history of the work product and everything
else it is made from stay in the project.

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
- [Look up a command, or ask how to do something](../use/look-up-a-command.md):
  the manual, whose `--deep` answer reads an article.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
