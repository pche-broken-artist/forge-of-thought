---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 100cd5d9b0338f0c
inputs:
  - .claude/skills/recipe/genres/screenplay.md
  - templates/recipe-screenplay.md
  - .claude/skills/render/SKILL.md
  - scripts/md2video.py
  - projects/forge/10-intent.md#POS.1540
---

# Make a teaching video from a recipe

A teaching video of the forge is a cut of real work in the terminal:
a screenplay made from the records of real sessions, and then turned
by a script into a video or into a file the player page plays in the
browser. This page takes you through the whole job, from the session
records to the finished file. It is for anyone who wants to show how
the forge is used, the principal (the person whose thinking is being
forged) above all.

## When to use it

- You have worked real sessions with Claude and want to show a part
  of them to people who have not seen the forge at work.
- You want one script of the video to give either a video file or a
  file for the player page, in one or more languages.

What a screenplay is, and why one script serves both formats, is
explained in
[The screenplay and its player](../about/the-screenplay-and-its-player.md).

## The command

```
/recipe screenplay
```

and then, once the recipe stands:

```
/render <recipe>
```

`<recipe>` is the name of the recipe you composed. A recipe is the
versioned file in the project's `recipes/` that says what a render is
made from, for whom and how. A render is the output generated from it
and is never edited by hand.

## What happens

1. **Register the session records as sources.** Run `/ingest` on the
   records of the sessions you want to show, so that they lie in the
   project's `sources/` as registered sources. How this runs is
   described in [Register a source](register-a-source.md). Every line
   the video's terminal shows comes from these records, found by
   their timestamps.
   You should now see the transcript in `sources/` with its entry in
   the sources' index.

2. **Write the brief of the videos.** The brief says who the videos
   are for, what they are for and which principles of the forge they
   show. The recipe names it among its inputs.
   You should now see the brief in the project, for example
   `00-brief-<videos>.md`.

3. **Compose the recipe.** Type `/recipe screenplay`. Claude
   interviews you through the genre's checklist, offers options and
   trade-offs, and leaves every decision to you. The interview every
   recipe runs through is described in
   [Compose a recipe](compose-a-recipe.md). The screenplay genre asks
   about:
   - the audience and the register: who watches, whether they have
     seen Claude Code, how the captions speak;
   - the one message: what the viewer leaves with, said on the end
     card;
   - the inputs: the transcript, the brief, and a document the video
     shows being born, named by its path;
   - the beats: the scenes, each pinned by the time of day of its
     first line, and the lines that must appear, so that every render
     is the same cut;
   - the quotes: your lines as you typed them, with gross errors
     only corrected, and which of Claude's answers are shown in full;
   - the length in minutes, and what is shortened when there is too
     much (Claude's lines, never yours and never the captions);
   - the title card: that this is real work, how many sessions and
     hours, that the times are real and the lines verbatim and
     shortened;
   - what must not appear: names, companies, hosts, paths outside the
     forge;
   - the languages: the language of the sessions first, as the
     primary, then the translations;
   - the pace and the look: three reading rates in words a second
     (your lines, Claude's answers, lines that only report a file;
     4, 8 and 16 unless you want otherwise), the date shown in the tab
     bar and the labels of the captions;
   - the format: `video` or `html-player`, one of them, never both.

   For `html-player` the interview also asks:
   - whether the file goes out to the engine's `docs/videos/` through
     an `output:` line in the recipe's front-matter, with a number in
     its name for its place in the course, or stays in the project's
     `renders/`;
   - the section of the course on the player page the video belongs
     to;
   - its name on the player page in each language: what the viewer
     will learn, listed in place of the title card's title.

   You should now see `recipes/<recipe>.md` with its sections Inputs,
   Instructions, Format and Template, and `languages:` in its
   front-matter.

4. **Render the screenplay.** Type `/render <recipe>`. Claude reads
   the recipe and has a subagent (a separate Claude that sees only the
   recipe and its inputs, never your conversation) write the
   screenplay. It writes the primary language first. It then writes
   each translation as a file of its own, scene for scene and line for
   line, without re-cutting anything. How a render is made in general
   is described in [Render an output](render-an-output.md).
   You should now see one render per language,
   `renders/<recipe>.<lang>.md`. Each opens with its provenance and
   holds a title card, a card of what the viewer will see, the scenes
   with their time of day, a caption of two parts ("Now" and "Why")
   and a block of what the terminal shows, and an end card.

5. **The check of the render.** Claude scans each render for facts of
   your installation, such as names or hosts, with
   `python scripts/docs-check.py --file <render>`. A hit is said
   aloud and you judge it. A fact that must go is regenerated out,
   never edited by hand. Claude then remakes the ledger (the file of
   the project's state, built from the documents).
   You should now see Claude report what was rendered from what.

6. **Make the format file.** For each language's render, Claude runs
   `python scripts/md2video.py` with the format, the pace and the date
   the recipe's Format section names. For `html-player` it also passes
   the section of the course and that language's name. The script's
   options and what it needs are listed in
   [Scripts](../reference/scripts.md).
   - With `video`, the script paints every frame as a simulated
     terminal and writes an MP4 beside the render,
     `renders/<recipe>.<lang>.mp4`.
   - With `html-player`, it writes `<recipe>.<lang>.html-player.js`
     beside the render, or at the recipe's `output:` in
     `docs/videos/`. Where the file lands in `docs/videos/`, the script
     also writes the player page `docs/videos/index.html` anew, with
     every player file of the folder listed in the order of their
     names.

   You should now see, for each language, the script's lines
   `<N> parts, <N> events, <N> s, language <lang>` and
   `written <file> (<N> kB)`. A video also shows
   `<N> frames, <N> s`. A player file sent to `docs/videos/` also
   shows `player page renewed with <N> file(s): ...index.html`.

7. **Read a public file before the engine is saved.** A file sent to
   `docs/videos/` becomes public once the engine is saved. Read the
   file before you save the engine: that reading is the clearing of
   the public version. Why the engine hosts what a project shows in
   public is explained in
   [The public folders of the engine](../about/the-public-folders.md).
   You should now have read every file the run sent to `docs/videos/`.

`/publish` has no part in this job: a screenplay has no designed file.

## What you have afterwards

- `recipes/<recipe>.md`: the recipe, which you iterate and render
  again whenever you want.
- `renders/<recipe>.<lang>.md`: one screenplay per language, the
  translations naming the primary render they were made from.
- With `video`: `renders/<recipe>.<lang>.mp4` beside each render.
- With `html-player` and no `output:`:
  `renders/<recipe>.<lang>.html-player.js` beside each render, kept
  in the project. A video kept for the company names no `output:` and
  stays here.
- With `html-player` and an `output:` into `docs/videos/`: the player
  file in that folder and the renewed player page. The engine carries
  the file only. The recipe, the render and their history stay in the
  project.

## If something goes wrong

- **Pillow or ffmpeg is missing.** The render stands, the format file
  is not made, and Claude says so. The script stops with
  ``Pillow not found - install it with `pip install pillow`.`` or
  `ffmpeg not found on PATH - install it from https://ffmpeg.org.`
  Install the tool and run `/render <recipe>` again. The script
  installs nothing itself.
- **`ffmpeg failed.`** ffmpeg could not write the video.
- **`--pace takes three numbers, e.g. 4,8,16.`** The pace in the
  recipe's Format section is not three numbers separated by commas.
  Correct the recipe and render again.
- **`<render> has no cards or scenes of a screenplay.`** The render is
  not in the screenplay's shape. Render it again from the recipe.
  Never edit the render by hand.
- **`the player's template ... is missing.`** The player page cannot
  be renewed, because `templates/html-player.html` is not in the
  engine.
- **The look is wrong.** To check one frame without making the whole
  video, the script paints a single picture with
  `--frame <seconds> <file.png>`.

## A worked example

A recipe named `<recipe>`, in a project `<slug>`, with the primary
language `<primary>` and one translation `<other>`, in the format
`html-player`, sent to the course.

1. The session records are registered with `/ingest`, and the brief
   of the videos is written.
2. `/recipe screenplay` composes `recipes/<recipe>.md`. Its
   front-matter carries:

   ```
   languages: <primary>, <other>
   output: docs/videos/<NN>-<recipe>.<lang>.html-player.js
   ```

   Its Format section names `html-player`, the pace `4,8,16`, the date
   `<date>`, the section `<section>` and a name per language.
3. `/render <recipe>` writes `renders/<recipe>.<primary>.md` and then
   `renders/<recipe>.<other>.md`. For each one it runs a line such as:

   ```
   python scripts/md2video.py projects/<slug>/renders/<recipe>.<primary>.md --format html-player --pace 4,8,16 --date "<date>" --section "<section>" --name "<name>" -o docs/videos/<NN>-<recipe>.<primary>.html-player.js
   ```

4. The script reports each file written and the player page renewed.
   You open the two files in `docs/videos/` and read them. Only then
   do you save the engine.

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
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
