---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: e5a9fb1182b3c95f
inputs:
  - .claude/skills/recipe/genres/presentation.md
  - .claude/skills/recipe/genres/readme.md
  - .claude/skills/recipe/genres/release-notes.md
  - .claude/skills/recipe/genres/sad-impact.md
  - .claude/skills/recipe/genres/screenplay.md
  - .claude/skills/recipe/genres/user-stories-export.md
  - .claude/skills/recipe/SKILL.md
---

# Recipe genres

This page lists the genres of `/recipe`, the command that composes a render recipe with the principal (the person whose thinking is forged). Each genre has a skeleton, a stated output and an elicitation checklist, and the page gives all of them for the six genres, for the user who composes a recipe and the extender who adds a genre. A genre lives in `.claude/skills/recipe/genres/<genre>.md`, its skeleton in `templates/recipe-<genre>.md`.

## Overview

| Genre | What it is for | Where it lives |
|---|---|---|
| `presentation` | A slide-by-slide deck definition, with a plain `.pptx` from `/render` and a designed one from `/publish` | `.claude/skills/recipe/genres/presentation.md` |
| `readme` | The project's `README.md`, regenerated at every release | `.claude/skills/recipe/genres/readme.md` |
| `release-notes` | One section per release in six fixed groups, derived from the records of the chain's history logs | `.claude/skills/recipe/genres/release-notes.md` |
| `sad-impact` | Every building block and interface of a SAD with its category in the change | `.claude/skills/recipe/genres/sad-impact.md` |
| `screenplay` | A teaching video of a terminal conversation cut from session records | `.claude/skills/recipe/genres/screenplay.md` |
| `user-stories-export` | A project's user stories as the export the instance hands over | `.claude/skills/recipe/genres/user-stories-export.md` |

Bare `/recipe` lists these genres, each with its one-line description, and the recipes the current project already has.

## presentation

Description: Compose a presentation recipe: a slide-by-slide deck definition, with a plain .pptx from /render and a designed one from /publish.

- Skeleton: `templates/recipe-presentation.md`
- Output: a slide-by-slide Markdown deck definition, source material for a presentation and never the presentation itself. The PowerPoint files are made from it in two steps, `/render` for the plain file and `/publish` for the designed one. The recipe's Format section says what each step needs.
- Role: interviewer. It elicits the answers below from the principal, with options and trade-offs offered and the decisions the principal's, then composes the recipe from the skeleton.

Elicitation checklist:

1. **Audience and register.** Who sits in the room; technical or executive; how direct.
2. **Purpose and the one message.** What the audience must take away; the deck's centre of gravity is built around it.
3. **Inputs.** Which chain artefacts feed the deck (default the intent). A picture may come from another render of the project: a slide references it as `render: <file>`, and that render is declared among Inputs so that provenance and staleness track it.
4. **Dramaturgy.** Slide count; opening and closing slides; agenda slide yes or no; section dividers; the arc from first slide to last.
5. **Speaker notes.** Wanted at all? If yes, whether they carry traceability citations (position and requirement IDs) back to the inputs.
6. **On-slide density.** Maximum bullets and words per slide; what is banished to the notes.
7. **Diagram policy.** Which slides carry a diagram; inline Mermaid (valid standalone, simple enough to survive conversion into native slide shapes) or a reference to an existing render.
8. **Vocabulary discipline.** Terms that must not blur (defined Terms, house distinctions); the recipe states them explicitly.
9. **What must not appear.** Confidentiality toward this audience: internal figures, vendor names, anything the room must not see.
10. **Format.** Always `pptx`. For the plain file: a template or none. For the published file, read by the model that designs the deck: the template, the model, overflow handling, diagram redraw expectations (the placeholders of the skeleton's Format section). How a template is named and what the model defaults to is in the header of `scripts/md2pptx.py`.

## readme

Description: Compose or iterate a project's readme recipe: the render is the project's README.md, regenerated at every release.

- Skeleton: `templates/recipe-readme.md`
- Output: `README.md` in the project root.
- Every project carries this recipe, as `.claude/reference/project-layout.md` says. The render is made at release, as `.claude/skills/release/SKILL.md` says.
- Role: interviewer. It elicits the answers below, with options and trade-offs offered and the decisions the principal's, then composes or iterates the recipe from the skeleton. When the principal asks for a first version without an interview, it drafts one from the inputs (the ledger, the brief, the intent's essence) and presents it as a draft to iterate.

Elicitation checklist:

1. **Primary reader.** The recipients of the assignment, colleagues browsing the repository, or the principal returning; the README is written for the first of them.
2. **Inputs.** A thought project: ledger, brief, intent, and the layers below it once they exist. A library: ledger and the two `00-INDEX.md` catalogues; its README is a catalogue of what the library holds, with Role / Use for each document, and how to use it (for example the path a deck template is named by).
3. **What the essence must say** and how much of it: the problem, the direction, the recipients; one screen, not the intent.
4. **State.** Which ledger facts appear: chain versions and statuses, briefs and mining state, renders, what is waiting on the principal.
5. **What must not appear.** Confidentiality toward whoever can reach the repository; internal figures; nothing from other projects.

## release-notes

Description: Compose or iterate a thought project's release-notes recipe: one section per release in six fixed groups, derived from the records of the chain's history logs.

- Skeleton: `templates/recipe-release-notes.md`
- Output: `RELEASE-NOTES.md` in the project root. Thought projects only: a library has no intent and therefore no release notes, and its history is git.
- Every thought project carries this recipe, as `.claude/reference/project-layout.md` says. The render is made at release, as `.claude/skills/release/SKILL.md` says. The skeleton owns the shape.
- Role: interviewer, lightly, because this genre has few degrees of freedom.

Elicitation checklist:

1. **Which companions feed the notes.** The default is every chain artefact but the brief: the intent, the assignment, later layers as they appear. A project may narrow it.
2. **The reader.** The recipients tracking the project by default; a different reader changes what Action required means.

## sad-impact

Description: Compose or iterate the recipe that renders the impact of a SAD: every building block and interface with its category in the change, for the architects who judge it and the one who approves it.

- Skeleton: `templates/recipe-sad-impact.md`
- Output: by default `renders/sad-impact.md`. For thought projects that have `50-sad.md`. The impact is a render and never the artefact, and nothing of it is kept in the SAD.
- Fixed in every recipe of the genre, whatever the elicitation opens:
  - The render is made from the elements of the SAD alone and adds none.
  - It shows every building block and every interface, each with its category and its effect, so that a change of an interface shows whatever the categories at its ends.
  - It leaves nothing out in silence: an element without a category, and an interface whose provider or user is not in the inventory, is marked where it stands.
  - The shape (the grouping, what an element shows, a table or a list) is the recipe's.
- Role: interviewer, lightly. The guarantees above are fixed, the shape is open.

Elicitation checklist:

1. **The input.** `50-sad.md`.
2. **The readers.** The architects who judge the impact before the design, the architect or the board who approves, the supplier; what they need decides the rest.
3. **The grouping.** By category, by domain, or both and in which order; whether used elements are listed or only counted.
4. **What an element shows.** Chosen from its fields: the ID, the name, the domain, the category, the effect, what holds it, the owner, the identifier in the model; for an interface its provider and its users, by name.
5. **The head.** Whether the baseline and the target of the SAD open the render, carried as the SAD says them.

The category words and the field labels stay in English whatever the language.

## screenplay

Description: Compose a screenplay recipe: a teaching video of a terminal conversation cut from session records, rendered as a screenplay and made into a video or into the events of the player page by a script.

- Skeleton: `templates/recipe-screenplay.md`
- Output: a screenplay: a title card, a card of what the viewer will see, scenes with the real time of day, each with a caption of two parts (Now: what happens; Why: why the forge does it this way) and a fenced block of what the terminal shows, and an end card. The caption is the teaching, the terminal the evidence. The render is never the video: the script `scripts/md2video.py` makes the file from it, in the format the recipe names. The header of the script says what it needs.
- Inputs: session records registered as sources (a transcript extract, by timestamps) and the brief that says what the videos are for.
- Role: interviewer. It elicits the answers below, with options and trade-offs offered and the decisions the principal's, then composes the recipe from the skeleton.

Elicitation checklist:

1. **Audience and register.** Who watches; whether they have seen Claude Code; how the captions speak (plain, factual, no praise of the tool).
2. **Purpose and the one message.** What the viewer leaves with (the end card says it); which principle of the forge the video shows.
3. **Inputs.** The transcript source and the sessions in it; the brief of the videos; a document the video shows being born, as a dependency by path.
4. **The beats.** The scenes pinned by the time of their first line and the lines that must appear, so that every render is the same cut; what is left out (the hours of wording, the saves).
5. **The quotes.** The principal's lines as typed, what is corrected (gross errors only) and what is kept (no diacritics, the speed); which of Claude's answers are shown in full because the scene is about them, the rest cut to the sentences that carry the move; tool calls as one dim line, tool output and permission prompts not at all; the verdict line in today's form.
6. **Length.** Minutes of video, and what is shortened when there is too much: Claude's lines, never the principal's and never the captions.
7. **The title card.** The disclosure of the composition: real work, how many sessions, how many hours, times real, lines verbatim and shortened.
8. **What must not appear.** Names, companies, hosts, paths outside the forge; the instance's facts are never material.
9. **Languages.** The language of the sessions as the primary and which translations (`languages:`, `templates/recipe.md`); the render's notation stays English, the content is in the render's language.
10. **Pace and look.** The three reading rates in words a second (the principal's lines, Claude's answers, file reports; 4, 8, 16 unless the principal wants otherwise), the date shown in the tab bar, the labels of the captions by language.
11. **Format.** `video` or `html-player`, one of them, never both. For `html-player`: whether the file goes out to the engine's `docs/videos/` by `output:`, with its number for the order of the course, or stays in the project's `renders/` for the company; and the course on the player page: the section the video belongs to and its name per language, what the viewer will learn, listed in place of the title card's title.

The language question is point 9 here, and the composition from the skeleton closes the genre.

## user-stories-export

Description: Compose or iterate the recipe that renders a project's user stories as the export the instance hands over: one heading per story, its parts on lines of their own, pasted into a wiki or a tracker.

- Skeleton: `templates/recipe-user-stories-export.md`
- Output: by default `renders/user-stories-export.md`. For thought projects that have `35-user-stories.md`. The export is a render and never the artefact.
- The shape of the export is the skeleton's: no table, since a Markdown table cannot break a line inside a cell and a paste into a wiki or a tracker runs a story into one paragraph. A recipe keeps the shape and changes only what the elicitation below opens.
- Role: interviewer, lightly, because this genre has few degrees of freedom.

Elicitation checklist:

1. **The input.** `35-user-stories.md` by default; a work product in `work/` where the stories were made from a source.
2. **The section heading and the purpose line.** The skeleton holds placeholders for the second heading and the sentence under it; they are filled with the words of the export the instance hands over, as the principal gives them, in the render's language.

The labels of a story stay in English whatever the language.

## The closing every genre shares

The checklist of every genre closes with the language question: the render's language, or languages where the genre allows them (`languages:` in `templates/recipe.md`), is what the recipe declares. Claude proposes the project's language from its project file and asks, and never assumes. The recipe is then composed from the genre's skeleton, with unused placeholders and the template's comments deleted but the line that names the skeleton. It is composed with the principal, written once per round on confirmation, and `/render <recipe>` is offered as the next step. The `screenplay` genre asks the language question as its point 9.

## See also

- [Compose a recipe](../use/compose-a-recipe.md): composing through a genre.
- [Make a teaching video from a recipe](../use/make-a-video-from-a-recipe.md): the screenplay genre from recipe to played file.
- [Write user stories](../use/write-user-stories.md): the stories the export genre renders.
- [Write a SAD](../use/write-a-sad.md): the SAD whose impact the `sad-impact` genre renders.
- [Add a recipe genre](../extend/add-a-recipe-genre.md): adding a genre.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
