---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: db1df6977a6c8277
inputs:
  - projects/forge/10-intent.md#POS.1530
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/10-intent.md#POS.1550
  - projects/forge/40-solution-design.md#SOL.0420
  - projects/forge/40-solution-design.md#SOL.0650
  - projects/forge/40-solution-design.md#SOL.0660
  - .claude/skills/recipe/genres/screenplay.md
  - templates/html-player.html
  - scripts/md2video.py
---

# The screenplay and its player

A teaching video of the forge is a screenplay: a written cut of a
real terminal conversation between the principal (the person whose
thinking is forged) and Claude, made into a file that plays. This
page explains what a screenplay is made of, the two formats one
script makes from it, the player page that plays them, and why it is
built this way. It is for anyone who watches, makes or judges such a
video.

## What it is

A screenplay is a render. A render is an output generated from
documents by a recipe, never edited by hand; the recipe is the
versioned file that says how (see
[Renders and recipes](renders-and-recipes.md)). A screenplay is the
render of a recipe of the genre `screenplay`.

The render holds, in order:

- a title card: it discloses how the video was composed, such as that
  the work is real, how many sessions and hours it cuts from, that the
  times are real and the lines verbatim or shortened;
- a card of what the viewer will see;
- the scenes, each with the real time of day;
- an end card: it says the one message the viewer leaves with.

Each scene has two parts:

- a caption of two parts: "Now" (what happens now) and "Why" (why the
  forge does it this way);
- a fenced block: what the terminal shows.

The caption is the teaching. The terminal is the evidence.

The inputs of a screenplay recipe are session records registered as
sources and the brief that says what the videos are for. A session is
one sitting of work with Claude in the terminal, and its record is a
transcript extract, cut by timestamps.

The render is never the video. The playable file is made from the
render by a script, in the format the recipe names.

## How it works

### Two formats, one script

The recipe's Format section names one of two formats, never both:

- `video`: an MP4, painted frame by frame as a simulated terminal;
- `html-player`: the timed events of the video, for the player page of
  the engine, playable from a file on disk as well as from GitHub
  Pages.

One script makes both: `scripts/md2video.py` (see
[Scripts](../reference/scripts.md)). It reads the render, computes the
timeline (typing, the stand before Enter, the reveal of an answer,
the hold for reading, the breath at a scene's end) and writes the
format the recipe names. The file lands beside the render, unless the
recipe sends it elsewhere.

The making is deterministic. The same render gives the same file
every time, and no model takes part. The file is the plain file of
`/render`. There is no designed step and no published file:
`/publish` does nothing with a screenplay.

### Pace and look stay in the recipe

The pace of reading, the date shown in the tab bar and the labels of
the captions by language stand in the recipe's Format section. The
pace is three reading rates in words a second: one for the
principal's lines, one for Claude's answers, one for the lines that
only report a file. These settings reach the script as arguments.
The render carries none of them.

### Several languages

A recipe may declare several output languages. The first is the
primary; the rest are its translations. `/render` generates the
primary render and, in the same run, translates it into every other
language scene for scene and line for line. Each language has its own
render, and the format file follows the render's name.

### The player page

The player page is one fixed file of the engine. It is a single file
with no dependency beyond the browser. It holds:

- a sidebar of the videos, grouped by the section of the course each
  file names;
- the player: the simulated terminal with its caption band and cards;
- play and pause;
- speed;
- the scenes of a video as chapters;
- the language, where a video has siblings in other languages;
- three font sizes, remembered in the browser.

In the sidebar, sections and videos alike stand in the order of the
file names. Each video is listed under the name its recipe gives in
the render's language. A file that names no section and no name is
listed under its title, after the sections.

The page is written anew from its template,
`templates/html-player.html`, by the script whenever it writes a file
into the folder of videos. The list of files is embedded in the page.
What is edited is the template, never the page. No model touches
either.

A recipe may send its player file out to the engine's public folder
of videos (see
[The public folders of the engine](the-public-folders.md)).

```
session records + brief of the videos
        |
        v
recipe (genre screenplay) --/render--> screenplay render (one per language)
        |                                    |
   Format section                            v
   (format, pace, look) ----arguments--> scripts/md2video.py
                                             |
                          +------------------+------------------+
                          v                                     v
                   video: an MP4                 html-player: timed events
                                                         |
                                                         v
                                   player page, written anew from its template
```

## Why

- **Why a caption in two parts.** The caption is the teaching and the
  terminal the evidence: the viewer sees what happens and is told why
  the forge does it this way.
- **Why the Format section never enters the render.** The render
  carries content only. Otherwise the plain file would carry the
  instructions as text.
- **Why no `/publish`.** There is no designed step a model could add
  to a screenplay's file.
- **Why translations in the same run.** The quotes of a transcript,
  the beats and the captions are chosen once. A second generation
  would choose them again, differently, and the languages would no
  longer be the same cut.
- **Why the events are wrapped as a script call.** So that the page
  plays a video from a file on disk as well as from GitHub Pages.
- **Why the list of files is embedded in the page.** GitHub Pages
  cannot list a folder.

The choices and their price:

- **One script with two formats, against two scripts.** The parsing
  and the pace are one mechanism.
- **A painter of frames with one encoder, against terminal recorders
  or a driven browser.** One recorder was found broken on Windows,
  another ends at GIF, and a driven browser is the most code. A painter
  in the language the scripts already are, with one encoder, was the
  least to install and runs on the three platforms.
- **A fixed page with the list embedded, against a generated index
  file beside it, a course recipe with an outline, or folders as
  sections.** The principal chose the order of the file names for now.
  The price is that the script touches a page of the engine.
- **A single file, against a page with scripts and styles beside it.**
  One file is one thing to serve and to copy.

## A worked example

One scene of a screenplay, generic and from no project. The layout is
schematic: the exact shape of a render is given by the genre's
template, and the angle brackets stand for what a real scene says.

```
Scene 3, 10:42

Now: <what the principal and Claude do in this scene>
Why: <why the forge does it this way>

> <the principal's line, as typed>

  <the sentences of Claude's answer that carry the move>
  <slug>/10-intent.md 0.4
```

The caption says what happens and why. The block shows what the
terminal showed at 10:42. The last line only reports a file, so it is
read at the rate for such lines.

## See also

- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md):
  the job from the recipe to the played file.
- [Renders and recipes](renders-and-recipes.md): the render and its
  recipe, which a screenplay is one of.
- [The public folders of the engine](the-public-folders.md): why the
  engine hosts what a project shows in public.
- [Scripts](../reference/scripts.md): the script that makes both
  formats.
- [Recipe genres](../reference/recipe-genres.md): the genre's
  checklist in full.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
