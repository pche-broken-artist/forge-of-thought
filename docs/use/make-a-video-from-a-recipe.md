---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: ffe17d70534e15f6
inputs:
  - .claude/skills/recipe/genres/screenplay.md
  - templates/recipe-screenplay.md
  - .claude/skills/render/SKILL.md
  - scripts/md2video.py
  - projects/forge/10-intent.md#POS.1540
---

# Make a teaching video from a recipe

A teaching video is a cut of real terminal conversations with Claude,
made from session records: a screenplay is rendered from a recipe,
and a script turns the screenplay into a video file or into a file
for the player page of the engine. This page is for the user who
wants to make one, from the session records to the finished file. It
follows the job in the order you do it: register the records, compose
the recipe with `/recipe screenplay`, render it with `/render`, and
read what goes out in public before the engine is saved. What a
screenplay is, and why one script makes both formats, is explained in
[The screenplay and its player](../about/the-screenplay-and-its-player.md).

## When to use it

Use it when real work done with Claude should be shown to others as a
video: a series on using the forge, a tutorial, a short course. The
video is made of the principal's real sessions. The principal is the
person whose thinking is being forged and who decides every answer.
Nothing is staged: the times are real and the lines are verbatim or
shortened.

Use it also when a video stays inside the company. Such a video is
made the same way and simply never leaves the project.

## The command

The job runs through three commands, in this order:

```
/ingest
/recipe screenplay
/render <recipe> <slug>
```

`<recipe>` is the name of the recipe in the project's `recipes/`
folder, and `<slug>` the short name of the project. `/publish` has no
part in this job: a screenplay has no designed file.

## What happens

1. **Register the session records as sources.** Run `/ingest` on the
   transcript of the sessions the video is cut from, as described in
   [Register a source](register-a-source.md). Every line the terminal
   shows in the video comes from this source, found by its
   timestamps. Beside it, the project needs the brief of the videos:
   a document that says who the videos are for, what they are for and
   which principles of the forge they show.
   You should now see the transcript among the project's sources, and
   the brief of the videos in the project.

2. **Compose the recipe.** Run `/recipe screenplay`. Claude asks you
   the questions of the screenplay checklist, one at a time, with
   options where there are any; every decision is yours. The general
   shape of this interview is described in
   [Compose a recipe](compose-a-recipe.md). The questions are:
   - Audience and register: who watches, whether they have seen
     Claude Code, and how the captions speak (plain, factual, no
     praise of the tool).
   - The one message: what the viewer leaves with, said on the end
     card, and which principle of the forge the video shows.
   - Inputs: the transcript source and its sessions, the brief of the
     videos, and any document the video shows being born.
   - The beats: the scenes, each pinned by the time of day of its
     first line, and the lines that must appear. Pinned beats make
     every render the same cut. You also say what is left out, such
     as the hours of wording or the saves.
   - The quotes: the principal's lines as typed, only gross errors
     corrected; which of Claude's answers are shown in full and which
     are cut to the sentences that carry the move.
   - Length: the minutes of video, and that Claude's lines are
     shortened first, never the principal's and never the captions.
   - The title card: the disclosure that this is real work, how many
     sessions and hours, the times real, the lines verbatim and
     shortened.
   - What must not appear: names, companies, hosts and paths outside
     the forge.
   - Languages: the language of the sessions first, as the primary,
     then the translations.
   - Pace and look: three reading rates in words a second (the
     principal's lines, Claude's answers, lines that only report a
     file; 4, 8 and 16 unless you want otherwise), the date shown in
     the tab bar, and the labels of the captions by language.
   - Format: `video` or `html-player`, one of them, never both. For
     `html-player` you also decide whether the file goes out to the
     engine's `docs/videos/` folder by an `output:` path, with a
     number for its place in the course; the section of the course
     the video belongs to; and its name per language, which says what
     the viewer will learn.

   Claude then writes the recipe from the template
   `templates/recipe-screenplay.md`. Its front-matter carries
   `languages:` and, only where the player file goes out in public,
   `output: docs/videos/<NN>-<recipe>.<lang>.html-player.js`. Its
   `## Format` section carries the format, the pace, the date and,
   for the player, the section and the name.
   You should now see `recipes/<recipe>.md` in the project.

3. **Render the screenplay.** Run `/render <recipe> <slug>`. Claude
   reads the recipe and its inputs and hands the writing to a
   subagent, that is a separate Claude run that sees only the recipe
   and its inputs and nothing of your conversation. The subagent
   writes the primary language first and then each translation, scene
   for scene and line for line, nothing re-cut. Each render is a
   screenplay: a title card, a card of what the viewer will see,
   scenes with the real time of day and a caption of two parts (Now:
   what happens; Why: why the forge does it this way) over a block of
   what the terminal shows, and an end card.
   You should now see one render per language,
   `renders/<recipe>.<lang>.md`, each opening with its provenance.

4. **Check the render for facts of your installation.** Claude scans
   each written render with `python scripts/docs-check.py --file
   <render>` and remakes the ledger (the project's table of state,
   made from the documents whenever it is read) with `python
   scripts/forge-ledger.py <slug>`.
   You should now see Claude report what was rendered from what, and
   any hit of the scan said aloud for you to judge.

5. **Make the format file.** Claude runs `python scripts/md2video.py`
   on each language's render, with the format, the pace and the date
   the recipe's Format section names and, for the player, the section
   and that language's name. What it writes depends on the format:
   - `video`: an MP4 of a simulated terminal, beside the render,
     `renders/<recipe>.<lang>.mp4`. The same render gives the same
     file every time.
   - `html-player`: a file of timed events,
     `<recipe>.<lang>.html-player.js`, beside the render, or at the
     recipe's `output:` in `docs/videos/`. There the script also
     renews the player page `docs/videos/index.html`, so that it
     lists every player file of the folder in the order of the file
     names.

   You should now see the script's line `written <file> (<size> kB)`
   for each language and, for a file sent to `docs/videos/`, the
   line `player page renewed with <n> file(s)`.

6. **Read what goes out in public.** A file sent to `docs/videos/`
   is public once the engine is saved. Read it before you save the
   engine: that reading is the one step that clears a public
   version.
   You should now have read every file that lands in `docs/videos/`.

## What you have afterwards

- The recipe `recipes/<recipe>.md`, versioned with its history, which
  is what you iterate when the video should change.
- One screenplay render per language in the project's `renders/`. The
  Markdown render always stays in the project, even when its player
  file goes out.
- The format file: an MP4 beside the render, or a player file beside
  the render or in the engine's `docs/videos/`.

A file in `docs/videos/` is only the file. Its recipe, its render, its
provenance and its history stay in the project, and whoever has the
project can make it again. The engine hosts it because the engine is
the one public place while the project stays where its sources
require; this is explained in
[The public folders of the engine](../about/the-public-folders.md).
A video kept for the company names no `output:` and stays in the
project's `renders/`. MP4 files never enter the engine's tree; they go
out as assets of a release.

Neither the render nor the format file is edited by hand. To change
the video, change the recipe and run `/render` again; the render and
its plain file are described in
[Render an output](render-an-output.md).

## If something goes wrong

- **The recipe does not exist.** `/render` offers to compose it
  through `/recipe` and stops.
- **The scan finds a fact of your installation.** Claude says the hit
  aloud and you judge it. Such a fact is regenerated out of the render
  through the recipe, never edited by hand.
- **Pillow or ffmpeg is missing.** The render stands, the format file
  is not made, and Claude says so. The script prints
  ``Pillow not found - install it with `pip install pillow`.`` or
  `ffmpeg not found on PATH - install it from https://ffmpeg.org.`
  Both are needed only for the `video` format and for a single frame.
  What the script needs is listed in [Scripts](../reference/scripts.md).
- **`ffmpeg failed.`** The video encoder stopped with an error; no
  video was made.
- **`--pace takes three numbers, e.g. 4,8,16.`** The pace in the
  recipe's Format section is not three numbers separated by commas.
- **`<render> has no cards or scenes of a screenplay.`** The render
  does not have the screenplay's shape of headed cards and scenes.
  Render it again from the recipe.
- **`the player's template <path> is missing.`** The player page
  cannot be renewed, because the engine's
  `templates/html-player.html` is not there.
- **The look of the video is in doubt.** The script's `--frame
  <seconds> <file.png>` paints one frame at the given second and
  stops, a check of the look without making the whole video.

## A worked example

A video in two languages, `<lang1>` the primary and `<lang2>` a
translation, played on the engine's player page.

1. `/ingest` registers the transcript of the sessions in the project
   `<slug>`.
2. `/recipe screenplay` composes `recipes/<recipe>.md`. Its
   front-matter names `languages: <lang1>, <lang2>` and
   `output: docs/videos/<NN>-<recipe>.<lang>.html-player.js`; its
   Format section names `html-player`, pace `4,8,16`, the date for the
   tab bar, the section of the course and the name in each language.
3. `/render <recipe> <slug>` writes `renders/<recipe>.<lang1>.md`
   and then `renders/<recipe>.<lang2>.md`, translated from the first.
4. For each language Claude runs a line of this shape:

   ```
   python scripts/md2video.py renders/<recipe>.<lang1>.md --format html-player --pace 4,8,16 --date "<date>" --section "<section>" --name "<name>" -o docs/videos/<NN>-<recipe>.<lang1>.html-player.js
   ```

   The script writes the player file and renews
   `docs/videos/index.html`.
5. You read both player files in `docs/videos/`, then save the
   engine.

Had the recipe named `video` and no `output:`, step 4 would have
written `renders/<recipe>.<lang1>.mp4` and
`renders/<recipe>.<lang2>.mp4` in the project, and nothing would have
left it.

## See also

- [The screenplay and its player](../about/the-screenplay-and-its-player.md): what a screenplay is and why one script makes both formats.
- [The public folders of the engine](../about/the-public-folders.md): why the engine hosts what a project shows in public.
- [Compose a recipe](compose-a-recipe.md): the genre interview every recipe runs through.
- [Render an output](render-an-output.md): the render and its plain file.
- [Register a source](register-a-source.md): registering the session records.
- [Scripts](../reference/scripts.md): `md2video.py`, its options and what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
