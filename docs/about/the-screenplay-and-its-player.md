---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 01115a1a689369d0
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

A screenplay is the written form of a teaching video of the forge: a
terminal conversation cut from the records of real work, scene by
scene, from which a script makes the file that is watched. This page
explains what a screenplay holds, why one script makes both of its
formats and what the player page does. It is for whoever makes or
watches such a video, whoever extends the forge and whoever weighs how
it is built.

## What it is

A screenplay is a render, that is the text `/render` generates from a
recipe ([Renders and recipes](renders-and-recipes.md)). Its recipe is
of the genre `screenplay`
([Recipe genres](../reference/recipe-genres.md)). The render holds
four kinds of part:

- a title card, which discloses the composition: that the work is
  real, how many sessions and hours it is cut from, that the times
  are real, and that the lines are verbatim and shortened
- a card of what the viewer will see
- scenes, each with the real time of day, a caption and a fenced
  block of what the terminal shows
- an end card, which says what the viewer leaves with

A session is one working conversation with Claude in the terminal.

The caption of a scene has two parts:

- Now: what happens
- Why: why the forge does it this way

The caption is the teaching. The terminal is the evidence.

The recipe of a screenplay reads two inputs:

- session records registered as sources: a transcript extract, read
  by its timestamps
- the brief that says what the videos are for

Source and brief are terms of the forge
([Glossary](../reference/glossary.md)). A document that the video
shows being born may stand beside the two, as a dependency by path.

The render is never the video. The file that is watched is made from
the render by a script ([Scripts](../reference/scripts.md)). The
recipe's Format section names one of two formats, never both:

- `video`: an MP4, painted frame by frame from the render as a
  simulated terminal
- `html-player`: the timed events for the player page, playable from
  a file on disk as well as from GitHub Pages

The player page is one fixed file of the engine (the repository of the
forge itself). It lies in `docs/videos/` and plays the `html-player`
files of that folder.

## How it works

The way from the records to the played file has three parts. The
recipe fixes the cut, `/render` writes the screenplay, and the script
makes the format file. The job itself is
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

```mermaid
flowchart TD
  S["session records, registered as sources"] --> R["recipe of the genre screenplay"]
  B["brief of the videos"] --> R
  R -->|"/render"| P["screenplay render, one per language"]
  P -->|"script, format video"| V["MP4"]
  P -->|"script, format html-player"| J["timed events"]
  J -->|"recipe names no output"| K["the project's renders/"]
  J -->|"recipe names an output"| D["the engine's docs/videos/"]
  D --> I["player page, written anew by the script"]
```

### The cut

The scenes are pinned in the recipe by the time of their first line
and by the lines that must appear. Every render is then the same cut.

The lines of the principal (the person whose thinking is forged) stand
as typed. Only gross errors are corrected. An answer of Claude is
shown in full where the scene is about it. Elsewhere it is cut to the
sentences that carry the move. A tool call is one dim line. Tool
output and permission prompts are not shown.

Where there is too much, the answers of Claude are shortened. The
lines of the principal and the captions never are. Names, companies,
hosts and paths outside the forge do not appear.

### Languages

A recipe may render in several languages, which it declares in
`languages:`. The first is the primary and the rest are its
translations. For a screenplay the primary is the language of the
sessions. `/render` generates the primary render. In the same run it
translates that render into every other language, scene for scene and
line for line.

Each language has its own render, `renders/<recipe>.<lang>.md`, with
its own provenance (the record of what it was made from). A
translation cites the primary render it was made from. The format
file follows the name of its render. A recipe with one language keeps
`renders/<recipe>.md`. The notation of a render stays English in every
language.

### One script, two formats

`scripts/md2video.py` makes the format file of a screenplay. That file
is the plain file of `/render`, that is the file made from a render by
a script. No model takes part, and the same render gives the same
file every time. `/publish` (the command that makes a designed file
through a model) does nothing with a screenplay, and no published file
of it exists.

The script reads the language, the cards and the scenes from the
render and computes a timeline from them:

- the typing of a line
- the stand before Enter
- the reveal of an answer
- the hold for reading
- the breath at the end of a scene

The lengths come from the pace of reading, in words a second. There is
one rate for the lines of the principal, one for the answers of Claude
and one for the lines that only report a file. The defaults are 4, 8
and 16.

The parsing and the pace are the same for both formats. What is
written from the timeline differs. For `video` the script paints every
frame and passes the frames to an encoder. For `html-player` it writes
the timeline as timed events into `<name>.html-player.js`.

The pace, the look of the terminal and the labels of the captions
stand in the recipe's Format section. The pace and the look reach the
script as arguments. The render carries none of them.

The file lands beside the render, under the render's name, unless
another path is given. A player file may go out to the engine's public
folder, where the recipe names that folder as its output
([The public folders of the engine](the-public-folders.md)).

### The player page

The player page is a single file with no dependency beyond the
browser. It offers:

- a sidebar of the videos by title, grouped by the section of the
  course each file names, sections and videos in the order of the
  file names
- the player: the simulated terminal, the caption band and the cards
- play and pause
- the speed
- the scenes of a video as chapters
- the language, where a video has siblings in other languages
- three font sizes, remembered in the browser

A video that names no section comes last, under no heading. The titles
and the scenes in the sidebar follow the chosen language where the
video has it. The recipe may give a video a name of its own for the
sidebar, which says what the viewer will learn. It is listed in place
of the title of the title card.

The page is never written by hand and never by a model. The script
writes it anew from its template, `templates/html-player.html`,
whenever it writes a file into the folder, with the list of the
folder's files. What is edited is the template, never the page. The
page is tracked in git. The generated documentation leaves the folder
alone.

## Why

**The pace and the look stay out of the render.** The render carries
content only. Were the Format section copied into it, the plain file
would carry the instructions as text.

**The translations are cut from the primary render.** The quotes of a
transcript, the beats and the captions are chosen once. A second
generation would choose them again, differently.

**There is no designed step.** Both formats are made by the script
alone, and a model could add no design to them. `/publish` therefore
has no part.

**The list of files is embedded in the page.** GitHub Pages cannot
list a folder.

**The events are wrapped in a script call.** The page can then play
the file from disk as well as from GitHub Pages.

**A recipe names one format, never both.** The reason is not recorded.

The solution design records the choices of the build and what each was
weighed against:

| Choice | Weighed against | Reason | Price |
|---|---|---|---|
| One script with two formats | Two scripts | The parsing and the pace are one mechanism | Not recorded |
| Pillow (a drawing library) and ffmpeg (an encoder) | VHS; asciinema with agg; a browser driven by Playwright | VHS was found broken on Windows, agg ends at GIF and the browser took the most code. A painter in the language of the scripts, with one encoder, is the least to install and runs on the three platforms | Not recorded |
| A fixed page with the list of files embedded, in the order of the file names | A generated index file beside the page; a course recipe with an outline; folders as sections | Not recorded | The script touches a page of the engine |
| A single file | A page with scripts and styles beside it | One file is one thing to serve and to copy | Not recorded |

## A worked example

One scene of a screenplay, with a placeholder recipe `example-video`
that declares English and German. The layout shows the parts of a
scene. The exact notation is given by the template of the genre,
`templates/recipe-screenplay.md`.

````
Scene 3, 10:42

Now: The principal asks for the render of a recipe in two languages.
Why: The translation is made in the same run from the primary render,
scene for scene. Both languages then show the same cut.

```
> /render example-video
The screenplay is rendered in English and translated into German,
scene for scene and line for line.
  Write renders/example-video.en.md
  Write renders/example-video.de.md
```
````

The fenced block holds the three kinds of line the pace knows: a line
of the principal, an answer of Claude and two lines that only report a
file. Played at the default pace, the scene runs like this:

1. The caption appears in the caption band, its two parts under the
   labels of the render's language.
2. The line of the principal is typed, at four words a second, and
   stands before Enter.
3. The answer of Claude is revealed, at eight words a second.
4. The two lines that report a file pass at sixteen words a second.
5. The scene closes with a breath before the next one.

In the format `video` these steps are frames of the MP4. In the format
`html-player` they are timed events, and the scene is one chapter of
the video on the player page. The German render holds the same scene
at the same place, translated line for line.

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

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
