---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: a30529f48dd46178
inputs:
  - .claude/skills/recipe/genres/presentation.md
  - .claude/skills/recipe/genres/readme.md
  - .claude/skills/recipe/genres/release-notes.md
  - .claude/skills/recipe/genres/screenplay.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - .claude/skills/recipe/SKILL.md
---

# Recipe genres

This page lists the genres of `/recipe`, the command that composes a
recipe, and states for each its skeleton, its output and its
elicitation checklist. It is for the user who picks a genre and for
the extender who adds one. A recipe is the versioned file that says
how a render is made, and a render is an output generated from the
documents of a project (see the [Glossary](glossary.md)). The
principal is the person whose thinking is being forged, and the one
who answers the checklists.

Bare `/recipe` prints the roster of genres with the description of
each. `/recipe <genre>` composes or iterates a recipe through that
genre: Claude asks the checklist of the genre with the principal,
then composes the recipe from the genre's skeleton.

## Overview

| Genre | What it is for | Where it lives |
|---|---|---|
| `presentation` | A slide-by-slide deck definition, with a plain .pptx from `/render` and a designed one from `/publish` | `.claude/skills/recipe/genres/presentation.md`, skeleton `templates/recipe-presentation.md` |
| `readme` | A project's `README.md`, regenerated at every release | `.claude/skills/recipe/genres/readme.md`, skeleton `templates/recipe-readme.md` |
| `release-notes` | One section per release in six fixed groups, derived from the records of the history logs of the chain | `.claude/skills/recipe/genres/release-notes.md`, skeleton `templates/recipe-release-notes.md` |
| `screenplay` | A teaching video of a terminal conversation cut from session records, made into a video or into the events of the player page by a script | `.claude/skills/recipe/genres/screenplay.md`, skeleton `templates/recipe-screenplay.md` |
| `user-stories-export` | A project's user stories as the export the instance hands over, one heading per story | `.claude/skills/recipe/genres/user-stories-export.md`, skeleton `templates/recipe-user-stories-export.md` |

## The genres

### presentation

- Description: compose a presentation recipe, a slide-by-slide deck
  definition, with a plain .pptx from `/render` and a designed one
  from `/publish`.
- Skeleton: `templates/recipe-presentation.md`.
- Output: a Markdown deck definition, slide by slide. It is source
  material for a presentation and never the presentation itself. The
  PowerPoint files are made from it in two steps, `/render` for the
  plain file and `/publish` for the designed one. The Format section
  of the recipe says what each step needs.
- Role: interviewer. Claude elicits the answers below, offers options
  and trade-offs, and the decisions are the principal's.

Elicitation checklist:

1. **Audience and register.** Who sits in the room; technical or
   executive; how direct.
2. **Purpose and the one message.** What the audience must take away.
   The centre of gravity of the deck is built around it.
3. **Inputs.** Which chain artefacts feed the deck (default the
   intent). A picture may come from another render of the project: a
   slide references it as `render: <file>`, and that render is
   declared among Inputs so that provenance and staleness track it.
4. **Dramaturgy.** Slide count; opening and closing slides; agenda
   slide yes or no; section dividers; the arc from first slide to
   last.
5. **Speaker notes.** Wanted at all? If yes, whether they carry
   traceability citations (position and requirement IDs) back to the
   inputs.
6. **On-slide density.** Maximum bullets and words per slide; what is
   banished to the notes.
7. **Diagram policy.** Which slides carry a diagram; inline Mermaid
   (valid standalone, simple enough to survive conversion into native
   slide shapes) or a reference to an existing render.
8. **Vocabulary discipline.** Terms that must not blur (defined
   terms, house distinctions); the recipe states them explicitly.
9. **What must not appear.** Confidentiality toward this audience:
   internal figures, vendor names, anything the room must not see.
10. **Format.** Always `pptx`. For the plain file: a template or none.
    For the published file, read by the model that designs the deck:
    the template, the model, overflow handling, diagram redraw
    expectations (the placeholders of the Format section of the
    skeleton). How a template is named and what the model defaults to
    is stated in the header of `scripts/md2pptx.py`.

### readme

- Description: compose or iterate a project's readme recipe. The
  render is the project's `README.md`, regenerated at every release.
- Skeleton: `templates/recipe-readme.md`.
- Output: `README.md` in the project root.
- Role: interviewer. Claude elicits the answers below, offers options
  and trade-offs, and the decisions are the principal's. When the
  principal asks for a first version without an interview, Claude
  drafts it from the inputs (the ledger, the brief, the essence of
  the intent) and presents it as a draft to iterate.

Every project carries this recipe. Its render is made at release.

Elicitation checklist:

1. **Primary reader.** The recipients of the assignment, colleagues
   browsing the repository, or the principal returning. The README is
   written for the first of them.
2. **Inputs.** A thought project: ledger, brief, intent, and the
   layers below it once they exist. A library: ledger and the two
   `00-INDEX.md` catalogues. Its README is a catalogue of what the
   library holds, with Role and Use for each document, and how to use
   it (for example the path by which a deck template is named).
3. **What the essence must say** and how much of it: the problem, the
   direction, the recipients; one screen, not the intent.
4. **State.** Which ledger facts appear: chain versions and statuses,
   briefs and mining state, renders, what is waiting on the
   principal.
5. **What must not appear.** Confidentiality toward whoever can reach
   the repository; internal figures; nothing from other projects.

### release-notes

- Description: compose or iterate a thought project's release-notes
  recipe. One section per release in six fixed groups, derived from
  the records of the history logs of the chain.
- Skeleton: `templates/recipe-release-notes.md`.
- Output: `RELEASE-NOTES.md` in the project root.
- Applies to: thought projects only. A library has no intent and
  therefore no release notes; its history is git.
- Role: interviewer, lightly, because this genre has few degrees of
  freedom.

Every thought project carries this recipe. Its render is made at
release, and the skeleton owns the shape.

Elicitation checklist:

1. **Which companions feed the notes.** The default is every chain
   artefact but the brief: the intent, the assignment, later layers
   as they appear. A project may narrow it.
2. **The reader.** The recipients tracking the project by default; a
   different reader changes what Action required means.

### screenplay

- Description: compose a screenplay recipe, a teaching video of a
  terminal conversation cut from session records, rendered as a
  screenplay and made into a video or into the events of the player
  page by a script.
- Skeleton: `templates/recipe-screenplay.md`.
- Output: a screenplay, never the video. The video file or the player
  events are made from it by `scripts/md2video.py`, in the format the
  recipe names; the header of the script says what it needs.
- Role: interviewer. Claude elicits the answers below, offers options
  and trade-offs, and the decisions are the principal's.

The screenplay is made of a title card, a card of what the viewer will
see, scenes with the real time of day, and an end card. Each scene has
a caption of two parts and a fenced block of what the terminal shows.
The two parts of the caption are "Now" (what happens) and "Why" (why
the forge does it this way). The caption is the teaching, the terminal
the evidence. The inputs are session records registered as sources (a
transcript extract, by timestamps) and the brief that says what the
videos are for. The route from recipe to played file is described in
[Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md).

Elicitation checklist:

1. **Audience and register.** Who watches; whether they have seen
   Claude Code; how the captions speak (plain, factual, no praise of
   the tool).
2. **Purpose and the one message.** What the viewer leaves with. The
   end card says it; which principle of the forge the video shows.
3. **Inputs.** The transcript source and the sessions in it; the
   brief of the videos; a document the video shows being born, as a
   dependency by path.
4. **The beats.** The scenes pinned by the time of their first line
   and the lines that must appear, so that every render is the same
   cut; what is left out (the hours of wording, the saves).
5. **The quotes.** The principal's lines as typed, what is corrected
   (gross errors only) and what is kept (no diacritics, the speed);
   which of Claude's answers are shown in full because the scene is
   about them, the rest cut to the sentences that carry the move;
   tool calls as one dim line, tool output and permission prompts not
   at all; the verdict line in today's form.
6. **Length.** Minutes of video, and what is shortened when there is
   too much: Claude's lines, never the principal's and never the
   captions.
7. **The title card.** The disclosure of the composition: real work,
   how many sessions, how many hours, times real, lines verbatim and
   shortened.
8. **What must not appear.** Names, companies, hosts, paths outside
   the forge; the facts of the instance are never material.
9. **Languages.** The language of the sessions as the primary and
   which translations (`languages:`, `templates/recipe.md`). The
   notation of the render stays English, the content is in the
   language of the render.
10. **Pace and look.** The three reading rates in words a second (the
    principal's lines, Claude's answers, file reports; 4, 8, 16
    unless the principal wants otherwise), the date shown in the tab
    bar, the labels of the captions by language.
11. **Format.** `video` or `html-player`, one of them, never both. For
    `html-player`: whether the file goes out to the `docs/videos/`
    folder of the engine by `output:`, with its number for the order
    of the course, or stays in the `renders/` folder of the project
    for the company. Also the course on the player page: the section
    the video belongs to and its name per language, what the viewer
    will learn, listed in place of the title of the title card.

For this genre the language question is point 9 and closes the
checklist; the composition from the skeleton follows.

### user-stories-export

- Description: compose or iterate the recipe that renders a project's
  user stories as the export the instance hands over. One heading per
  story, its parts on lines of their own, ready to paste into a wiki
  or a tracker.
- Skeleton: `templates/recipe-user-stories-export.md`.
- Output: by default `renders/user-stories-export.md`.
- Applies to: thought projects that have `35-user-stories.md`. The
  export is a render and never the artefact. The stories themselves
  are described in [Write user stories](../use/write-user-stories.md).
- Role: interviewer, lightly, because this genre has few degrees of
  freedom.

The shape of the export is the skeleton's. It has no table, because a
Markdown table cannot break a line inside a cell and a paste into a
wiki or a tracker runs a story into one paragraph. A recipe keeps the
shape and changes only what the checklist below opens. The labels of a
story stay in English whatever the language.

Elicitation checklist:

1. **The input.** `35-user-stories.md` by default; a work product in
   `work/` where the stories were made from a source.
2. **The section heading and the purpose line.** The skeleton holds
   placeholders for the second heading and the sentence under it. They
   are filled with the words of the export the instance hands over, as
   the principal gives them, in the language of the render.

## The shared closing

Every genre closes with the same two steps.

1. The language question. The recipe declares the language of its
   render, or its languages where the genre allows them. Claude
   proposes the language of the project from its project file and
   asks; it never assumes. The `screenplay` genre asks it as point 9
   of its checklist.
2. The composition from the skeleton of the genre. Unused
   placeholders and the comments of the template are deleted, but the
   line that names the skeleton stays.

The recipe is written once per round, on the principal's
confirmation, and its history is created with it. Claude then offers
`/render <recipe>` as the next step. A recipe outside any genre stays
legitimate: it is composed conversationally from `templates/recipe.md`.
The whole job is described in [Compose a recipe](../use/compose-a-recipe.md),
and a new genre is added as described in
[Add a recipe genre](../extend/add-a-recipe-genre.md).

## See also

- [Compose a recipe](../use/compose-a-recipe.md): composing through a genre.
- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md): the screenplay genre from recipe to played file.
- [Write user stories](../use/write-user-stories.md): the stories the export genre renders.
- [Add a recipe genre](../extend/add-a-recipe-genre.md): adding a genre.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
