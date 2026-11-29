---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 29d5ce179996c323
inputs:
  - .claude/skills/recipe/genres/screenplay.md
  - templates/recipe-screenplay.md
  - .claude/skills/render/SKILL.md
  - scripts/md2video.py
  - projects/forge/10-intent.md#POS.1540
---

# Make a teaching video from a recipe

A teaching video shows a real conversation with Claude in a simulated
terminal, cut to its telling moments and captioned. This page is for
you who want to turn the records of real sessions (a session is one
working conversation in Claude Code) into such a video, or into a file
the player page plays in the browser. Any word of the forge you do not
know is in the [Glossary](../reference/glossary.md).

## When to use it

Use it when you want to show someone how a piece of work went, from
the conversation itself. You need:

- the records of the sessions, as files you can register;
- one message the viewer should leave with;
- for the format `video`, Pillow and ffmpeg on your machine.

There are two formats, and a recipe names one of them, never both:

- `video`: an MP4 file of a simulated terminal, without voice-over.
- `html-player`: a file of timed events that the engine's player page,
  `docs/videos/index.html`, plays in the browser.

What a screenplay is and why one script makes both formats is on
[The screenplay and its player](../about/the-screenplay-and-its-player.md).

## The command

You compose the recipe once:

```
/recipe screenplay
```

You make the screenplay and its file as often as you like:

```
/render <recipe>
```

`/publish` has no part in this job: a screenplay has no designed file.

## What happens

### 1. Register the records of the sessions

Register each session record with `/ingest`, as
[Register a source](register-a-source.md) says. The scenes are found
in the extract by their timestamps.

You should now see the transcript in the project's `sources/`.

### 2. Write the brief of the videos

Write a brief that says what the videos are for. The skeleton asks it
for three things:

- the audience;
- the purpose;
- the principles of the forge the videos show.

You should now see a file such as `00-brief-<videos>.md` in the
project.

### 3. Compose the recipe

Type `/recipe screenplay`. Claude interviews you, with options and
their trade-offs, and the decisions are yours. How such an interview
runs is on [Compose a recipe](compose-a-recipe.md). The checklist of
this genre:

| Point | What you decide |
|---|---|
| Audience and register | who watches, whether they have seen Claude Code, how the captions speak |
| Purpose and the one message | what the viewer leaves with, said on the end card, and which principle the video shows |
| Inputs | the transcript and its sessions, the brief, a document the video shows being born |
| The beats | the scenes, each pinned by the time of day of its first line, the lines that must appear, and what is left out |
| The quotes | your lines as typed with only gross errors corrected, which answers of Claude are shown in full, tool calls as one dim line |
| Length | the minutes of video, and what is shortened when there is too much: Claude's lines, never yours and never the captions |
| The title card | the disclosure: real work, how many sessions and hours, the times real, the lines verbatim and shortened |
| What must not appear | names, companies, hosts, paths outside the forge |
| Languages | the language of the sessions as the primary one, and the translations |
| Pace and look | the three reading rates, the date in the tab bar, the labels of the captions by language |
| Format | `video` or `html-player`, and for the player the points below |

The pace is three rates in words a second. Unless you want otherwise,
they are:

- 4 for the lines of the principal (the person whose thinking is
  forged, here you);
- 8 for Claude's answers;
- 16 for lines that only report a file.

For `html-player` you decide three more things:

- **Where the file goes.** With an `output:` path it goes out to the
  engine's `docs/videos/`. Without one it stays in the project's
  `renders/`. A video kept for the company names no `output:`.
- **Its section and its number.** The section is the part of the
  course the video belongs to. The number in the `output:` path is its
  place in the course.
- **Its name.** You give one per language: what the viewer will learn.
  The player page lists it in place of the title card's title.

You should now see `recipes/<recipe>.md` with your answers in it, its
Format section naming one format.

### 4. Render the screenplay

Type `/render <recipe>`. A subagent (a separate Claude that does not
see your conversation) reads the recipe and its inputs and writes the
screenplay. It writes the primary language first. Then it writes each
translation, scene for scene and line for line, with nothing re-cut.
After that Claude scans the files for facts of your instance (one
installation of the forge) and says a hit aloud, for you to judge. A
fact that must go is regenerated out, never edited by hand. What a
render is in general is on [Render an output](render-an-output.md).

You should now see one `renders/<recipe>.<lang>.md` per language, each
with:

- a title card;
- a card of what the viewer will see;
- scenes with the real time of day, each with a caption in two parts,
  Now and Why, and what the terminal shows;
- an end card.

### 5. The format file is made

In the same run Claude runs `python scripts/md2video.py` on each
language's render. It passes the format, the pace and the date from
the recipe's Format section. For the player it passes the section and
that language's name as well. The script's options are on
[Scripts](../reference/scripts.md).

You should now see a line that begins with `written`, with the path
and the size of the file, for each language. Where the file lands:

| Format | `output:` | Where the file lands |
|---|---|---|
| `video` | none | `renders/<recipe>.<lang>.mp4` |
| `html-player` | none | `renders/<recipe>.<lang>.html-player.js` |
| `html-player` | into `docs/videos/` | `docs/videos/<NN>-<recipe>.<lang>.html-player.js` |

Where the file lands in `docs/videos/`, the script also writes the
player page anew with the list of the folder's files. You should then
see a line that begins with `player page renewed with`. The Markdown
render stays in the project in every case.

### 6. Read it, and change the recipe

Watch the video or read the file. To change it, change the recipe and
render again: the screenplay is never edited by hand.

A file in `docs/videos/` becomes public once the engine is saved. Read
it yourself before that save: your reading is what clears it for the
public. Why the engine hosts such a file is on
[The public folders of the engine](../about/the-public-folders.md).

You should now see the video in the list of `docs/videos/index.html`,
under its section and its name, if you sent it there.

## What you have afterwards

- The recipe, from which the video is made again at any time.
- One screenplay per language in `renders/`.
- One file per language in the format you chose, beside its screenplay
  or in `docs/videos/`.
- For a file in `docs/videos/`, a player page that lists it. You never
  edit that page by hand.

The engine carries only the file that went out. Its recipe, its
render and its history stay in the project.

An MP4 never enters the engine's files. It goes out as an asset of a
release.

## If something goes wrong

| What you see | What it means and what you do |
|---|---|
| Claude says the recipe does not exist | `/render` offers to compose it through `/recipe` and stops |
| Claude says Pillow or ffmpeg is missing | the screenplay stands and the video is not made; install what is missing and render again |
| `Pillow not found - install it with ...` | run `pip install pillow`; only the format `video` needs it |
| `ffmpeg not found on PATH - install it from https://ffmpeg.org.` | install ffmpeg; only the format `video` needs it |
| `ffmpeg failed.` | ffmpeg ended with an error, which it prints itself |
| `--pace takes three numbers, e.g. 4,8,16.` | the pace is not three numbers; correct it in the recipe's Format section |
| `<file> has no cards or scenes of a screenplay.` | the file given to the script is not a screenplay of the recipe's template |
| `the player's template <file> is missing.` | the engine's `templates/html-player.html` is not there, so the player page cannot be renewed |
| the video is listed after the sections, under its title | no section and no name reached the script; name them in the recipe's Format section |

To check the look of a video without making the whole file, have the
script paint one frame, here the one at second 75:

```
python scripts/md2video.py projects/<slug>/renders/<recipe>.<lang>.md --format video --frame 75 tmp/check.png
```

## A worked example

You want a player video in two languages, `<primary>` and
`<translation>`, hosted by the engine as the third of its course.

1. You register the transcript with `/ingest` and write
   `00-brief-<videos>.md`.
2. You type `/recipe screenplay`. At the beats you pin five scenes by
   the time of their first lines. At the format you choose
   `html-player` and send the file out. The header of the recipe then
   holds:

   ```yaml
   languages: <primary>, <translation>
   output: docs/videos/03-<recipe>.<lang>.html-player.js
   ```

   Its Format section names the pace `4,8,16`, the date of the tab
   bar, `<section>` and one name per language.
3. You type `/render <recipe>`. Claude writes
   `renders/<recipe>.<primary>.md` and from it
   `renders/<recipe>.<translation>.md`, and runs the script on each.
   For the primary one the call is:

   ```
   python scripts/md2video.py projects/<slug>/renders/<recipe>.<primary>.md --format html-player --pace 4,8,16 --date "<date>" --section "<section>" --name "<name>" -o docs/videos/03-<recipe>.<primary>.html-player.js
   ```

4. Each run prints its three lines:

   ```
   <N> parts, <N> events, <N> s, language <primary>
   player page renewed with <N> file(s): <path>
   written <path> (<N> kB)
   ```

5. You open `docs/videos/index.html`, find the video under
   `<section>`, and read it to the end. A caption is too long, so you
   change the recipe and render again.
6. You are content with it, and only now you have the engine saved.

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

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
