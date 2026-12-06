---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 10b02829448d88de
inputs:
  - .claude/skills/recipe/genres/screenplay.md
  - templates/recipe-screenplay.md
  - .claude/skills/render/SKILL.md
  - scripts/md2video.py
  - projects/forge/10-intent.md#POS.1540
---

# Make a teaching video from a recipe

A teaching video is a cut of real work in a terminal: scenes taken
from the records of real sessions, each with a caption that says what
happens and why. This page is for you if you are the principal (the
person whose thinking is forged and who decides) and want to turn your
own sessions into a screenplay, and the screenplay into a video file
or into a file for the player page. It walks the job from the
registered sessions to the finished file. What a screenplay is and why
one script makes both formats is explained in
[The screenplay and its player](../about/the-screenplay-and-its-player.md).

## When to use it

Use it when you want to show how the work goes rather than describe
it. The material is sessions you have already had: the video shows
them as they happened, cut and shortened, never staged.

You need two things first:

- the records of the sessions, registered as sources of the project;
- the brief of the videos, which says who they are for and what they
  are to show.

## The command

```
/recipe screenplay
```

and, once the recipe exists:

```
/render <recipe> <slug>
```

`<recipe>` is the name of the recipe file in `recipes/` without
`.md`; `<slug>` is the project. A recipe is the versioned file that
says how an output is made; a render is the output made from it and
is never edited by hand ([Glossary](../reference/glossary.md)).

## What happens

1. **Register the session records.** Bring the transcript of the
   sessions into the project with `/ingest`, as any source is
   registered ([Register a source](register-a-source.md)). Every line
   the terminal shows in the video comes from this source, found by
   the time of day.
   You should now see the transcript under `sources/` and its entry
   in the project's `sources/00-INDEX.md`.

2. **Write the brief of the videos.** The brief says the audience,
   the purpose and the principles the videos show. The recipe names
   it among its inputs.
   You should now see a brief file such as `00-brief-<videos>.md` in
   the project.

3. **Compose the recipe.** Type `/recipe screenplay`. Claude
   interviews you through the genre's checklist, offers options and
   leaves each decision to you; the interview every recipe runs
   through is described in [Compose a recipe](compose-a-recipe.md).
   The questions, in order:
   - Audience and register: who watches, whether they have seen
     Claude Code, how the captions speak.
   - Purpose and the one message: what the viewer leaves with (the
     end card says it) and which principle of the forge the video
     shows.
   - Inputs: the transcript and the sessions in it, the brief, and a
     document the video shows being born.
   - The beats: the scenes, each pinned by the time of day of its
     first line, and the lines that must appear, so that every render
     is the same cut; what is left out.
   - The quotes: your lines as typed, with gross errors corrected
     only; which of Claude's answers are shown in full; tool calls as
     one dim line each, tool output and permission prompts not at
     all.
   - Length: the minutes of video, and what is shortened when there
     is too much (Claude's lines, never yours and never the
     captions).
   - The title card: the disclosure that this is real work, how many
     sessions and hours, the times real, the lines verbatim and
     shortened.
   - What must not appear: names, companies, hosts, paths outside the
     forge.
   - Languages: the language of the sessions as the primary, first,
     and the translations.
   - Pace and look: three reading rates in words a second (your
     lines, Claude's answers, lines that only report a file; 4, 8 and
     16 unless you want otherwise), the date shown in the tab bar,
     the labels of the captions by language.
   - Format: `video` or `html-player`, one of them, never both. For
     `html-player` also: whether the file goes out to the engine's
     `docs/videos/` by an `output:` line, with a number for its place
     in the course, or stays in the project's `renders/`; the section
     of the course the video belongs to; and its name per language,
     which the player page lists in place of the title.

   Claude then writes the recipe from the template
   `templates/recipe-screenplay.md`: an Inputs section, an
   Instructions section with the beats, a Format section with the
   format, the pace, the date and, for the player, the section and
   the names, and the Template of the screenplay.
   You should now see `recipes/<recipe>.md` in the project, with
   `languages:` in its front-matter and, for a public player file,
   an `output:` line.

4. **Render the screenplay.** Type `/render <recipe> <slug>`. A
   subagent (a separate Claude run that sees only the recipe and its
   inputs, not your conversation) writes the screenplay: a title
   card, a card of what the viewer will see, the scenes with their
   time of day, caption and terminal block, and an end card. It
   writes the primary language first, then each translation as a
   file of its own, scene for scene and line for line; nothing is
   re-cut. The general run of `/render` is described in
   [Render an output](render-an-output.md).
   You should now see one file per language,
   `renders/<recipe>.<lang>.md`, each opening with its provenance and
   a `language:` line, a translation also with `translated_from:`.

5. **Check the render.** Claude scans each written file for the facts
   of your installation. A hit is said aloud and you judge it; such a
   fact is regenerated out, never edited by hand. Claude then remakes
   the ledger (the project's state file, built from its documents)
   and reports what was rendered from what.
   You should now see the report of the render and no hit you have
   not judged.

6. **Make the format file.** `/render` runs
   `python scripts/md2video.py` on each language's render, with the
   format, the pace and the date from the recipe's Format section
   and, for `html-player`, the section and that language's name.
   For `video` the script paints every frame as a simulated terminal
   and writes an MP4 beside the render. For `html-player` it writes
   the timed events as `<recipe>.<lang>.html-player.js`, beside the
   render or at the recipe's `output:` in `docs/videos/`. Where the
   file lands in `docs/videos/`, the script writes the player page
   `docs/videos/index.html` anew, with every file of the folder
   listed in the order of their names. The options of the script and
   what it needs are listed in [Scripts](../reference/scripts.md).
   You should now see the script's lines for each language:
   `<n> parts, <n> events, <n> s, language <lang>`, for a video also
   `<n> frames, <n> s`, for a public player file also
   `player page renewed with <n> file(s): ...`, and last
   `written <file> (<n> kB)`.

7. **Read a public file before saving the engine.** A file sent to
   `docs/videos/` becomes public once the engine is saved, because
   the engine is served on the web from `docs/`. Read it before the
   engine is saved: that reading is the clearing of the public
   version. Why the engine hosts what a project shows in public is
   explained in [The public folders of the engine](../about/the-public-folders.md).
   You should now have read the file and either saved the engine or
   changed the recipe and rendered again.

`/publish` has no part in this job: a screenplay has no designed
file.

## What you have afterwards

- `recipes/<recipe>.md`, the versioned recipe, in the project.
- `renders/<recipe>.<lang>.md`, one screenplay per language, in the
  project.
- One of:
  - `renders/<recipe>.<lang>.mp4` per language, beside the render;
  - `renders/<recipe>.<lang>.html-player.js` per language, kept in
    the project;
  - `docs/videos/<NN>-<recipe>.<lang>.html-player.js` per language
    in the engine, with the player page renewed.

Only the format file goes to the engine. The recipe, the render,
their provenance and their history stay in the project. A video kept
for the company names no `output:` and stays in the project's
`renders/`. An `.mp4` never enters the engine's tree: it goes out as
an asset of a release.

## If something goes wrong

- **Pillow or ffmpeg is missing.** The render stands and the video
  file is not made; Claude says so. The script stops with
  ``Pillow not found - install it with `pip install pillow`.`` or
  `ffmpeg not found on PATH - install it from https://ffmpeg.org.`
  Install the missing tool and render again. The script installs
  nothing itself.
- **`ffmpeg failed.`** The encoding of the video stopped. The render
  stands; run `/render` again once ffmpeg works.
- **`<file> has no cards or scenes of a screenplay.`** The render is
  not in the shape of a screenplay: its headings are not the title
  card, the cards and `## Scene <N> — <HH:MM> — <title>`. Change the
  recipe, not the render, and render again.
- **`--pace takes three numbers, e.g. 4,8,16.`** The pace in the
  recipe's Format section is not three numbers. Correct it in the
  recipe.
- **`the player's template ... is missing.`** The player page could
  not be renewed because `templates/html-player.html` is not in the
  engine.
- **The look is wrong.** The script can paint one frame and stop, a
  check of the look without the whole video:
  `python scripts/md2video.py projects/<slug>/renders/<recipe>.<lang>.md --format video --frame 75 check.png`.
- **The recipe does not exist.** `/render` offers to compose it
  through `/recipe` and stops.

## A worked example

A project `<slug>` has a transcript of two sessions registered under
`sources/` and a brief of its videos. You want one public player
video in two languages, `<primary>` and `<other>`, as the first video
of the course.

You type `/recipe screenplay` and answer the interview. The recipe
Claude writes opens with:

```
---
project: <slug>
purpose: Screenplay of <the video> — <what it shows>
audience: <who watches>
version: 0.1
languages: <primary>, <other>
output: docs/videos/01-<recipe>.<lang>.html-player.js
---
```

and its Format section reads, in short: format `html-player`, pace
4, 8 and 16, the date `"<date>"`, the section `"<section>"`, the
names `<primary> "<name>"`, `<other> "<name>"`.

You type:

```
/render <recipe> <slug>
```

The subagent writes `renders/<recipe>.<primary>.md`, then
`renders/<recipe>.<other>.md` translated from it. Claude scans both,
remakes the ledger and runs, for the primary language:

```
python scripts/md2video.py projects/<slug>/renders/<recipe>.<primary>.md --format html-player --pace 4,8,16 --date "<date>" --section "<section>" --name "<name>" -o docs/videos/01-<recipe>.<primary>.html-player.js
```

and the same for `<other>`. Each run ends with
`player page renewed with <n> file(s): ...` and
`written .../docs/videos/01-<recipe>.<lang>.html-player.js (<n> kB)`.
You open the two files, read them, and only then save the engine.

## See also

- [The screenplay and its player](../about/the-screenplay-and-its-player.md):
  what a screenplay is and why one script makes both formats.
- [The public folders of the engine](../about/the-public-folders.md):
  why the engine hosts what a project shows in public.
- [Compose a recipe](compose-a-recipe.md): the genre interview every
  recipe runs through.
- [Render an output](render-an-output.md): the render and its plain
  file.
- [Register a source](register-a-source.md): registering the session
  records.
- [Scripts](../reference/scripts.md): `md2video.py`, its options and
  what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
