---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 5adba430317701db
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

A screenplay is the render of a teaching video of the forge: a
written cut of a real terminal conversation with Claude, from which
one script makes either a video file or the timed events of a player
page. This page explains what a screenplay is made of, why one
script makes both of its formats, and what the player page does. It
is for anyone who watches, makes or judges such a video: the user,
the extender and the evaluator.

## What it is

A screenplay is the render of a recipe of the genre `screenplay`. A
render is an output generated from documents and never edited by
hand. Its recipe is the versioned file that says the inputs, the
audience, the instructions and the shape of the output. The page
[Renders and recipes](renders-and-recipes.md) explains both, and the
[Glossary](../reference/glossary.md) gives every term of the forge in
one line.

The screenplay is the cut of a terminal conversation between Claude
and the principal (the person whose thinking is being forged). It
has these parts, in this order:

- A title card: it discloses the composition, that is, that the work
  is real, how many sessions and hours it is cut from, that the
  times are real and which lines are verbatim and which shortened.
  A session is one run of a conversation with Claude.
- A card of what the viewer will see.
- Scenes, each with the real time of day.
- In each scene, a caption of two parts: "Now", what happens now, and
  "Why", why the forge does it this way.
- In each scene, a fenced block of what the terminal shows.
- An end card, which says the one message the viewer leaves with.

The caption is the teaching. The terminal is the evidence.

The inputs of such a recipe are session records registered as
sources, cut by their timestamps, and the brief that says what the
videos are for. A document the video shows being born may be a
further input. The questions the principal answers when a screenplay
recipe is composed are listed in full in
[Recipe genres](../reference/recipe-genres.md).

The render is never the video. The file that is played is made from
the render by a script, in the one format the recipe names.

## How it works

### The two formats

The recipe's Format section names one of two formats, never both:

- `video`: an MP4 file in which every frame is painted as a
  simulated terminal from the render.
- `html-player`: the timed events of the video, which the player
  page of the engine plays in the browser.

Both are made by one script, `scripts/md2video.py`, chosen by its
`--format` argument. The script reads the render: its front-matter
for the language, the cards, and the scenes with their captions and
terminal blocks. From these it computes a timeline: the typing, the
stand before Enter, the reveal of an answer, the hold for reading
and the breath at the end of a scene.

The making is deterministic. The same render gives the same file
every time, and no model takes part in it. The format file is the
plain file of `/render`: it lands beside the render, with the
render's name. `/publish` has no part in a screenplay, because there
is no designed step a model could add. So a screenplay has no
published file.

The job of making the file, step by step, is
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).
The script's entry is in [Scripts](../reference/scripts.md).

### The pace and the look

The pace of reading is three rates in words a second:

- the principal's lines (4 unless the principal wants otherwise);
- Claude's answers (8 by default);
- the lines that only report a file (16 by default).

The pace, the look of the terminal, the date shown in the tab bar
and the labels of the captions stand in the recipe's Format section.
They reach the script as arguments. The render carries none of
them.

### Languages

A recipe may declare several output languages. The first is the
primary; the others are its translations. `/render` generates the
primary render and, in the same run, translates it into every other
language scene for scene and line for line. Each language has its
own render, and the format file follows the render's name. The
render's notation stays English; the content is in the render's
language.

### The player page

The player page is one fixed file of the engine,
`docs/videos/index.html`. It is a single file with no dependency
beyond the browser. It has:

- a sidebar of the videos, grouped by the section of the course each
  file names, sections and videos alike in the order of the file
  names;
- each video listed under the name its recipe gives in the render's
  language, in place of the title card's title;
- a file without a section and a name listed under its title, after
  the sections;
- the simulated terminal, with its caption band and its cards;
- play and pause, and the speed;
- the scenes of a video as chapters;
- the choice of language, where a video has siblings in other
  languages;
- three font sizes, remembered in the browser.

The section and the name come from the recipe's Format section, like
the pace. Because the sections and the videos follow the order of
the file names, the numbers in the file names order the course.

The page is written anew from its template,
`templates/html-player.html`, by the script, whenever the script
writes a player file into the engine's folder of videos. The script
embeds the list of the folder's files in the page. What is edited is
the template, never the page, and no model touches either. The page
is tracked in git as the plain file of a render is.

Each player file holds its events wrapped in a script call, so that
the page can load it from a file on disk as well as from the public
web pages of the engine.

A recipe may send its player file out of its project into the
engine's public folder of videos; the reasons are in
[The public folders of the engine](the-public-folders.md).

## Why

- **The Format section stays out of the render.** The render carries
  content only. If it carried the Format section, the plain file
  made from it would carry the instructions as text.
- **The translations are cut from the primary.** The quotes of a
  transcript, the beats and the captions are chosen once. A second
  generation would choose them again, and differently.
- **One script makes both formats.** The parsing of the render and
  the pace are one mechanism. The alternative was two scripts.
- **The video is painted by Pillow and encoded by ffmpeg.** The
  alternatives were VHS, asciinema with agg, and a browser driven by
  Playwright. VHS was found broken on Windows, agg ends at a GIF, and
  the browser was the most code. A painter in the language the
  scripts already are, with one encoder, was the least to install
  and runs on the three platforms. The price is that the video
  format needs Pillow and ffmpeg installed; the script installs
  nothing.
- **The player file is wrapped in a script call.** A page opened
  from disk may not read a plain data file, so the data arrive as a
  script the page can load either way.
- **The page is fixed, with the list embedded.** The public web
  pages cannot list a folder. The alternatives were a generated index
  file beside the page, a course recipe with an outline, and folders
  as sections. The order of the file names was chosen for now. The
  price is that the script touches a page of the engine.
- **The page is a single file.** A single file is one thing to serve
  and to copy. The alternative was a page with its scripts and styles
  beside it.

## A worked example

A generic scene, in outline. The scene opens at its real time of day,
for example 14:05. Its caption has two parts:

- **Now:** The principal asks Claude to show the open questions of
  the intent.
- **Why:** Claude proposes and the principal decides, so every open
  question is put to him one at a time.

Below the caption stands a fenced block of what the terminal shows:
the principal's line as typed, a tool call as one dim line, and
Claude's answer cut to the sentences that carry the move. In the
video the principal's line is typed at four words a second and the
answer is revealed at eight; on the player page the same scene is
one chapter.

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
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
