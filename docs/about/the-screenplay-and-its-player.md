---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: caf0d11be3675421
inputs:
  - projects/forge/10-intent.md#POS.1530
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/10-intent.md#POS.1550
  - projects/forge/40-solution-design.md#SOL.0420
  - projects/forge/40-solution-design.md#SOL.0650
  - projects/forge/40-solution-design.md#SOL.0660
  - .claude/skills/recipe/genres/screenplay.md
  - templates/html-player.html
---

# The screenplay and its player

A screenplay is the render of a teaching video: a written cut of a
real terminal conversation with Claude, made from a recipe of the
genre `screenplay`, from which one script makes either a video file
or the timed events of the engine's player page. This page explains
what a screenplay is made of, how one script turns it into both
formats, what the player page is, and why it is built this way. It
is for anyone who uses, extends or evaluates the forge.

## What it is

A recipe says how a render is made: its inputs, its audience, its
instructions and its output template, in one versioned file (see
[Renders and recipes](renders-and-recipes.md)). A recipe of the
genre `screenplay` renders a screenplay of a terminal conversation.
The conversation is one between the principal (the person whose
thinking is being forged) and Claude, cut from records of real
working sessions. A session here means one working conversation in
Claude Code.

A screenplay holds these parts, in this order:

- a title card: it discloses how the video was composed (real work,
  how many sessions, how many hours, times real, lines verbatim and
  lines shortened);
- a card of what the viewer will see;
- the scenes: each carries the real time of day, a caption and a
  fenced block of what the terminal shows;
- an end card: it says the one message the viewer leaves with.

The caption of a scene has two parts:

- Now: what happens in the scene;
- Why: why the forge does it this way.

The caption is the teaching. The terminal is the evidence.

The inputs of a screenplay recipe are of two kinds:

- session records registered as sources (a transcript extract, cut
  by timestamps);
- the brief that says what the videos are for.

The render is never the video. The file is made from the render by a
script, in the format the recipe names.

## How it works

### Languages

A recipe may render in several languages. It declares them in
`languages:`, the first the primary, the rest its translations.
`/render` generates the primary render and, in the same run,
translates it into every other language scene for scene and line for
line. Each language gets its own render,
`renders/<recipe>.<lang>.md`, and the format file follows that name.
A recipe with one language keeps `renders/<recipe>.md`.

### The two formats

The recipe's `## Format` section names one of two formats, never
both:

- `video`: an MP4 painted frame by frame as a simulated terminal;
- `html-player`: the timed events for the player page of the engine.

Both are made by one script, `scripts/md2video.py`, chosen by
`--format video | html-player`. The script reads the render: its
front-matter for the language, the cards, and the scenes with their
captions and terminal blocks. From these it computes a timeline:

- the typing of a line;
- the stand before Enter;
- the reveal of an answer;
- the hold for reading;
- the breath at a scene's end.

The timeline follows the pace of reading. The pace is given in words
a second for three kinds of line:

- the principal's lines (4 by default);
- Claude's answers (8 by default);
- the lines that only report a file (16 by default).

For `video`, the script paints every frame as a simulated terminal
and passes the frames to ffmpeg, which encodes the MP4. For
`html-player`, it writes the timeline as events in a file named
`<name>.html-player.js`, which the player page plays. The file lands
beside the render, with the render's name, unless the recipe names
another path. What the script needs installed (Pillow, and ffmpeg on
the path) is said in its help. The script installs nothing. More on
the script is in [Scripts](../reference/scripts.md).

The format file is the plain file of `/render`. It is made
deterministically: the same render gives the same file every time,
and no model takes part. There is no designed step and no published
file, and `/publish` does nothing with a screenplay.

### Pace and look stay in the recipe

The pace of reading, the look of the terminal and the labels of the
captions stand in the recipe's Format section. They reach the script
as arguments. The render carries none of them. The Format section of
a recipe is never copied into any render.

### The player page

The player page is one fixed file of the engine,
`docs/videos/index.html`. It is a single file with no dependency
beyond the browser. It holds:

- a sidebar listing the video files in the order of their names, by
  the title of each file's title card;
- the player: the simulated terminal, the caption band and the
  cards;
- play and pause;
- speed;
- the scenes of a video as chapters;
- the language, where a file has siblings in other languages;
- three font sizes, remembered in the browser.

A recipe whose file goes out to the page names, for the course on the
player page, the section the video belongs to (with its name per
language) and what the viewer will learn. What the viewer will learn
is listed in place of the title card's title.

The page is written anew from its template,
`templates/html-player.html`, by `scripts/md2video.py`, whenever the
script writes a file into the page's folder. The script embeds the
list of the folder's files into the page. What is edited is the
template, never the page. No model touches either. The page is
tracked in git as the plain file of a render is.

A player file may go out to the engine's public folder of videos by
the recipe's `output:` path; why the engine hosts it is explained in
[The public folders of the engine](the-public-folders.md). A video
file (`.mp4`) is not written there: it goes out as an asset of a
release.

The whole job, from the recipe to the played file, is described in
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

## Why

- **One cut for every language.** The quotes of a transcript, the
  beats and the captions are chosen once. A second generation would
  choose them again differently. The translations are therefore cut
  scene for scene from the primary.
- **No model in the conversion.** There is no designed step a model
  could add. The file is therefore made by a script and comes out the
  same every time.
- **Format kept out of the render.** If the Format section were
  copied into the render, the plain file would carry the
  instructions as text.
- **One script for two formats.** The parsing and the pace are one
  mechanism. They therefore live in one script rather than two.
- **A painter and one encoder.** The script paints with Pillow and
  encodes with ffmpeg. Other tools that turn a terminal session into
  a video were weighed: one was broken on Windows, one ended at an
  animated GIF, and driving a browser needed the most code. A
  painter in the language the scripts are already written in, with
  one encoder, was the least to install and runs on Windows, Linux
  and macOS.
- **Events wrapped in a script call.** The events of a player file
  arrive as a script call. The page therefore plays them from a file
  on disk as well as from GitHub Pages.
- **The list embedded in the page.** GitHub Pages cannot list a
  folder. The script therefore writes the list of files into the
  page.
- **A fixed page.** A fixed page with the list embedded was chosen
  against a generated index file beside it, against a course recipe
  with an outline, and against folders as sections. The principal
  chose the order of file names for now. The price is that the script
  touches a page of the engine.
- **One file for the page.** A single file is one thing to serve and
  to copy. It was chosen against a page with scripts and styles
  beside it.

## A worked example

One scene of a screenplay, generic and from no project, shows the
shape. It illustrates the parts of a scene; the exact markup of a
render is set by the recipe's template. The words in angle brackets
stand for what a real screenplay says there.

````
Scene 3 - 10:42

Now: <what happens in this scene>
Why: <why the forge does it this way>

```
> <the principal's line, as typed>
  <Claude's answer, cut to the sentences that carry the move>
  (a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark
> a
```
````

The time is the real time of day of the scene's first line. The
caption's two parts teach. The block below them is the evidence: it
shows what the terminal shows.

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

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
