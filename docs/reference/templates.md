---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 0fb222b9c5b5c83d
inputs:
  - templates/CLAUDE.local.md
  - templates/project.md
  - templates/gitattributes
  - templates/gitignore
  - templates/brief.md
  - templates/intent.md
  - templates/thread.md
  - templates/assignment.md
  - templates/brd.md
  - templates/user-stories.md
  - templates/solution-design.md
  - templates/work.md
  - templates/ledger.md
  - templates/decisions.md
  - templates/history.md
  - templates/index.md
  - templates/index-bundle.md
  - templates/research.md
  - templates/research-plan.md
  - templates/recipe.md
  - templates/recipe-readme.md
  - templates/recipe-release-notes.md
  - templates/recipe-presentation.md
  - templates/recipe-screenplay.md
  - templates/recipe-user-stories-export.md
  - templates/html-player.html
  - templates/docs-map.md
  - templates/artefact-definition.md
  - templates/critic-definition.md
  - templates/challenger-definition.md
  - templates/check-definition.md
  - .claude/skills/new-project/SKILL.md
  - .claude/skills/setup/SKILL.md
  - .claude/skills/forge/SKILL.md
  - .claude/skills/new-artefact/SKILL.md
  - .claude/skills/new-reviewer/SKILL.md
  - .claude/skills/work/SKILL.md
  - .claude/skills/thread/SKILL.md
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Document chain
  - CLAUDE.md#Templates
---

# Templates

This page lists every skeleton in `templates/`, what it is the skeleton of and which procedure creates a file from it. It is for the extender, who changes or adds a skeleton and needs to know what a file made from it holds. For where the templates sit in the whole, see [What the forge is made of](../extend/what-it-is-made-of.md).

All skeletons live in `templates/`. The column "Where it lives" gives where a file made from the skeleton lands, as far as the inputs say. "Not named by its owners" means that no skill among the inputs says which command makes a file from the skeleton.

| Name | What it is for | Created by | Where it lives |
|---|---|---|---|
| `CLAUDE.local.md` | Facts of one installation | `/setup` | engine root, gitignored |
| `project.md` | The project file | `/new-project` | project root |
| `gitattributes` | Ways of merging by path | `/new-project` | `.gitattributes` in the project |
| `gitignore` | What never enters the repository | `/new-project` | `.gitignore` in the project |
| `brief.md` | The brief | `/forge brief` | `00-brief.md` |
| `intent.md` | The intent | `/forge intent` | `10-intent.md` |
| `thread.md` | One thread | `/thread` with a text | `threads/` |
| `assignment.md` | The assignment | `/forge assignment` | `20-assignment.md` |
| `brd.md` | The business requirements document | `/forge brd` | `30-brd.md` |
| `user-stories.md` | The user stories | `/forge user-stories` | `35-user-stories.md` |
| `solution-design.md` | The solution design | `/forge solution-design` | a layer of the chain |
| `work.md` | The specification of a work product | `/work <name>` | `work/<name>.spec.md` |
| `ledger.md` | The shape of the ledger | not named by its owners | `ledger.md` in the project |
| `decisions.md` | The record of decisions | `/new-project` | `decisions.md` in the project |
| `history.md` | The history companion of a versioned document | `/new-project`, `/forge <state>`, `/work` | beside its document |
| `index.md` | A resource index | `/new-project` | `sources/00-INDEX.md`, `research/00-INDEX.md` |
| `index-bundle.md` | The index of one bundle | not named by its owners | `sources/<slug>/` |
| `research.md` | One research note | not named by its owners | `research/` |
| `research-plan.md` | The head of a research bundle | not named by its owners | `research/YYYY-MM-DD-<topic>/00-plan.md` |
| `recipe.md` | The base recipe | not named by its owners | `recipes/<recipe>.md` |
| `recipe-readme.md` | The readme recipe | `/new-project` | `recipes/readme.md` |
| `recipe-release-notes.md` | The release-notes recipe | `/new-project` | `recipes/release-notes.md` |
| `recipe-presentation.md` | The presentation recipe | not named by its owners | `recipes/` |
| `recipe-screenplay.md` | The screenplay recipe | not named by its owners | `recipes/` |
| `recipe-user-stories-export.md` | The user-stories export recipe | not named by its owners | `recipes/` |
| `html-player.html` | The player page | not named by its owners | `docs/videos/index.html`, written by a script |
| `docs-map.md` | The documentation map | not named by its owners | beside the owning project's ledger |
| `artefact-definition.md` | The definition of a kind of artefact | `/new-artefact` | `.claude/skills/forge/states/<name>.md` |
| `critic-definition.md` | A critic lens | `/new-reviewer critic` | `.claude/agents/critic-<name>.md` |
| `challenger-definition.md` | A challenger persona | `/new-reviewer challenger` | `.claude/agents/challenger-<name>.md` |
| `check-definition.md` | A check | `/new-reviewer check` | `.claude/agents/check-<name>.md` |

## Naming rule

A skeleton named `<type>-definition.md` is the skeleton of the definition of one member of a type the forge can be extended by. The types are an artefact, a critic lens, a challenger persona and a check.

## The rule of the comments

A file made from a skeleton keeps of the skeleton's comments the one line that names it, `<!-- Shape: templates/<name>.md -->`, where the skeleton has it, and none of the others. Each entry below says whether its skeleton carries that line, read from the skeleton's own text. Why a file keeps only that line, and what holds for a file made before the rule, is on [Upgrades and migration](../about/upgrades-and-migration.md).

## The skeletons

Each entry gives what the skeleton is the skeleton of, which command creates a file from it, whether it carries the line that names it, and what it holds.

### `CLAUDE.local.md`

- Skeleton of: the facts of one installation, kept at the engine root.
- Created by: `/setup`, which fills it by interview and never overwrites a file that exists. The file is gitignored.
- Shape line: not carried.
- Holds: three lines. `Principal` (the role of the one whose thinking is forged, the principal), `Conversation language` and `Author` (the principal's short handle, signed on every record he decides).

### `project.md`

- Skeleton of: the project file.
- Created by: `/new-project`.
- Shape line: carried.
- Holds: front-matter with `project` (the slug), `kind` (`thought` or `library`) and `language` (ISO 639-1, the language of the chain's artefacts).
- The project file is written once, at the creation of a project, never by a round of work. It is read wherever the kind and the language of a project are needed.
- A fixture project carries `fixture: true` in it.
- A project without the file is of the shape before the migration. The one remedy is `/migrate`. A command reports that shape as a fact, a check reports it as one finding with that fix, and nothing else of the new shape is raised against the project.

### `gitattributes`

- Skeleton of: the file `.gitattributes` of a project, the ways of merging by path.
- Created by: `/new-project`, which copies it.
- Shape line: not carried.
- Holds: `* text=auto` to normalise line endings. Then `renders/**`, `/README.md`, `/RELEASE-NOTES.md`, `/CONTRIBUTING.md`, `docs/**` and `published/*.md` as `merge=ours`: these are derived files, made only on `main`, taken as ours at a merge and made again. The three root files are anchored with a slash, since a bare name matches at every depth and, with case-insensitive file systems, in every case. Last, `published/*.pptx` and `published/*.docx` as `binary`: the published files are never merged.

### `gitignore`

- Skeleton of: the file `.gitignore` of a project, what never enters the repository.
- Created by: `/new-project`, which copies it as it stands.
- Shape line: not carried.
- Holds: `ledger.md` (the ledger, the file that lists the state of a project's documents, is made at read time and never kept in git); the lock files of an open Office document (`~$*`); and the noise of macOS, Linux and Windows file systems, each in a group of its own.

### `brief.md`

- Skeleton of: the brief, the ask a chain starts from.
- Created by: `/forge brief`, which `/new-project` hands the first brief to.
- Shape line: carried.
- Holds: front-matter with `project`, `title`, `author`, `version` (0.1) and `status` (`draft`). Only the header is fixed. The text below it is free-form.

### `intent.md`

- Skeleton of: the intent, the trunk of the chain.
- Created by: `/forge intent`.
- Shape line: carried.
- Holds: front-matter with `version`, `status`, `project` and `audience`. Sections: Essence; Positions; Facts; Rejected directions; Candidate structure for the layer below. The last is optional, a staging area for what the layer below will need. It is left out where the project takes no layer and deleted once the layer exists and leads.

### `thread.md`

- Skeleton of: one thread, one file in `threads/`.
- Created by: `/thread` with a text.
- Shape line: carried.
- Header fields:
  - `id`: the thread's number.
  - `concerns`: an artefact as `/forge` names it, or another document of the project by its path; several are comma-separated.
  - `origin`: the principal (the default), a document by path, or Claude's synthesis.
  - `owner`: the handle of whoever opened it, from the instance's Author; changed when the thread is handed over.
  - `priority`: `high`, `medium` or `low`.
  - `blocks`: what waits on the thread, only where something does.
  - `status`: `open` or `closed`.
- Body, in order:
  - The matter in one whole sentence, which the ledger prints.
  - The situation and what is known of it.
  - What is to be settled and what will close the thread (for a thread from an issue, that the issue is answered).
  - Claude's view, marked as his, where he has one.
  - The line "Opened" with its date.
  - Then one dated paragraph for each continuation, of which the ledger prints the last.
  - Then, at the end, a dated paragraph "closed" saying how the matter ended and where what was decided now stands.

### `assignment.md`

- Skeleton of: the assignment, handed to the recipients.
- Created by: `/forge assignment`.
- Shape line: carried.
- Holds: front-matter with `version`, `status`, `project` and `audience`. Sections: Purpose & Context; Objective; Scope (In scope, Out of scope); Requirements (grouped by plain headings); Constraints; Assumptions; Deliverables; Open Questions; Success Criteria; Terms.
- Open question item: a `TBC` item with `(owner: recipients)` after the ID, since questions owned by the recipients are part of the assignment.
- Constraints, Assumptions and Success Criteria are deleted if empty, and Success Criteria may be absent or delegated through a deliverable.

### `brd.md`

- Skeleton of: the business requirements document.
- Created by: `/forge brd`.
- Shape line: carried.
- Holds: front-matter with `version`, `status`, `project` and `parent` (the assignment or the intent). Sections: Purpose & Context; Objective; Stakeholders (a table of role and involvement); Scope (with Scope of the document and Impacted systems); Dependencies; Assumptions; Use cases; Business requirements; Touched areas of the enterprise; Qualities; Transition; Phasing; Success criteria; Open questions; Terms; Appendix: traceability.
- A use case has Actor, Trigger, Preconditions, Success outcome, Minimal guarantee, Carries and Exercises, then a table of steps and a table of exceptions.
- Qualities lists one non-functional requirement per category (reliability, performance, security and privacy, compliance, safety, usability, localisation, maintainability, compatibility, data integrity); the skeleton names ISO/IEC 25010 as the source of its categories.
- Phasing is a table of phase, what it delivers, the items carried and what it depends on, with a row "not phased".
- Open question item: a `TBC` item with `(owner: <role> | unassigned; blocker: yes | no)`. A closing line, "To be supplied from outside", lists what the analyst brings that neither the parent nor the forge holds.

### `user-stories.md`

- Skeleton of: the user stories.
- Created by: `/forge user-stories`.
- Shape line: carried.
- Holds: front-matter with `version`, `status`, `project` and `parent` (the BRD or the intent). Optional groups as plain headings. A story has a heading with its number and the function name, one free sentence, and its acceptance criteria as items. Then, each only where the story has it: Edge cases (situation, then what happens); Risks (risk, then mitigation or consequences); Note (what lies behind the link, then the link); Questions; Reference (the items the story rests on).
- Open question item: a `TBC` item with `(owner: <who>; blocker: yes | no)` and the question.

### `solution-design.md`

- Skeleton of: the solution design, how the things wanted are realised.
- Created by: `/forge solution-design`.
- Shape line: carried.
- Holds: front-matter with `version`, `status`, `project` and `audience`. Sections: How the parts work together; Parts; Across the parts; Open. An item of a part has a name, what it is and answers for, `Realises` (the positions it realises), `Choice` (what was chosen, against what and at what cost, or "no real alternative") and `Where` (a path).
- Open question item: a `TBC` item with `(owner: <who>; blocker: yes | no)`, the question and `Closed by: <what>`.

### `work.md`

- Skeleton of: the specification of a work product, the file that holds the way and the why, while the file beside it holds the content. See [The work product](../about/the-work-product.md).
- Created by: `/work <name>`, as version 0.1 with its history companion.
- Shape line: carried.
- Holds: front-matter with `version`, `status`, `project` and `file` (`work/<name>.<ext>`, named by the work alone). Sections: Task; Inputs (items by ID and files by path, never copied); Method; Assumptions; Open; Making.
- Open question item: a `TBC` item with `(owner: <who>)`, the question and `Closed by: <what>`.
- Making says how the file is made from the specification: by what means, in what format and language, and what of the specification the file carries. Where the file is also to lie among the engine's articles, it holds one line `output: docs/articles/<name>.<ext>`, the path from the engine's root. The line is left out otherwise.

### `ledger.md`

- Skeleton of: the shape of the ledger, made at read time by `scripts/forge-ledger.py` and never kept in git.
- Created by: not named by its owners.
- Shape line: not carried.
- Holds: front-matter with `project` and `updated`. Tables, each with its columns:
  - Briefs: file, version, status, mined, note.
  - Documents: file, version, status, date.
  - Renders: render, audience, recipe, inputs, generated.
  - Published: file, recipe, from render, model, published, state.
  - Work: file, specification, inputs, made, state.
  - Sources: file, date, date origin, form.
  - Dependencies: path, library, used by, note.
  - Research: file, date, derived from.
  - Findings: ID, severity, category, state, source review, resolution.
  - Challenges: ID, state, headline, source review, resolution.
  - Waiting on principal: one line per matter.
  - Reports: only where there is something to report.
- A project of kind `thought` keeps every table. A `library` keeps only Renders, Sources, Dependencies, Research and Waiting on principal, and the Findings table returns with a check's first finding.

### `decisions.md`

- Skeleton of: the record of the principal's decisions, append-only.
- Created by: `/new-project`, with the slug filled and the sample record removed.
- Shape line: carried.
- Holds: front-matter with `project`. One record per decision, newest last, with a heading that carries its number and the decision in one line. Fields: `Decision`, `Reason` (including what was weighed against it), `Verdict` and `Date`.
- The Verdict line stands only where the decision rules on a finding or a challenge, one line per ID: `<ID> rejected | parked until <what> | obsolete`. A record is never edited. A later decision supersedes it by a new record that names it.

### `history.md`

- Skeleton of: the history companion of a versioned document, `<file>.history.md`, append-only.
- Created by: `/new-project` (for the recipes it makes), `/forge <state>` (for an artefact) and `/work` (for a specification).
- Shape line: carried.
- Holds: front-matter with `project` and `document` (the versioned document it belongs to). One record per change, one line each, appended at the end: `<date> | <version> | <author> | <subject> | <kind> | <reason> | Action: <what the user must do> | Was: <wording that ceased to hold>`.
- Kinds are created, changed, closed, removed and approved. `Reason` is left out on `created`. `Action` and `Was` appear only where the record has them, `Was` always last. The author is the handle the instance gives its principal.
- At the birth of a document there are two records: one of the file and one naming every item born with it.

### `index.md`

- Skeleton of: a resource index, the light catalogue of a `sources/` or a `research/` directory.
- Created by: `/new-project`, with the header filled and no entries.
- Shape line: carried.
- Holds: front-matter with `project` and `directory` (`sources` or `research`).
- Sources entry, headed by the file or bundle:
  - `What`: what the resource is, in one or two sentences.
  - `Origin`: where it came from.
  - `Date`: `YYYY-MM-DD`, from the content, the file or the ingest; best effort, never asked.
  - `Form`: `text`, `extract of <original>` or `binary`; one form per source.
  - `Role`: free text.
  - `Use for`: what to reach for it for.
- Research entry, headed by `YYYY-MM-DD-<topic>.md`:
  - `Question`: what the note set out to answer.
  - `Answer in short`: two or three lines of the conclusion.
  - `Consult when`: the situations in which the note is worth opening.
- A bundle is one entry pointing to its own index.

### `index-bundle.md`

- Skeleton of: the index of one bundle, `sources/<slug>/`.
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `bundle`, `project`, `date` and `origin`. An opening paragraph saying what the whole bundle is, why it entered sources, and whether it arrived whole or grows. Then one entry per file, with the fields of the sources entry of `index.md`, in its order.

### `research.md`

- Skeleton of: one research note, one card on one engine.
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `date`, `project`, `topic`, `status` (`immutable`), `engine`, `model`, `usage`, `run` and `derived_from`. Sections: In short; Question; Key findings; Unexpected; Not found; Options; Relevance to this project; Sources; Opened and not used; Search record. Options is left out when the card asked for a fact, not a choice. The note and its plan are described in full on [Research note and bundle](research-bundle.md).

### `research-plan.md`

- Skeleton of: the head of a research bundle, `00-plan.md`: the plan as confirmed and, under it, the synthesis.
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `date`, `project`, `topic`, `status` (`draft`), `engines` and `derived_from`. Sections: Summary; Plan (Purpose, Perspectives, Assumptions, Left out, Cards, Agents, The second engine's review of the draft); Deviations from the plan; Synthesis (Completeness card by card, Answers side by side, Unexpected gathered, Not found gathered, Claude's view); Notes. A card has Question, Why it matters, What would answer it, Where to look, Disconfirming query and Stop rule.

### `recipe.md`

- Skeleton of: the base recipe, the versioned file a render is regenerated from.
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `project`, `purpose`, `audience` and `version`, and two optional keys:
  - `output`: a path that overrides the default `renders/<recipe>.md`, read from the project root; a leading slash means the engine root.
  - `languages`: the first is primary, the rest its translations, one render per language.
- Sections: Inputs (artefacts by path, one per line); Instructions; Format (optional); Template (the literal skeleton of the render, always Markdown).
- Format is never copied into the render. A recipe without it ends at the Markdown. An older recipe's `## Build instructions` reads as this section until its next iteration. It holds two lines:
  - `Format:` one of `pptx`, `docx`, `video`, `html-player` or `png`.
  - The plain file, made by `/render` through pandoc (reference path or none, page size `A4` or `Letter`), and the published file, made by `/publish` through a model (template, model, anything else the model must know).
- Three formats differ. A screenplay's `video` or `html-player` is made through `scripts/md2video.py` with the pace, the date and the look stated, and has no published file. A `png` is drawn by the renderer itself, with the width in pixels stated and the height following the content, and has no plain file through a script and no published file.

### `recipe-readme.md`

- Skeleton of: the readme recipe, whose render is the front page of a project's repository.
- Created by: `/new-project`, with the slug filled and a history companion.
- Shape line: carried.
- Holds: front-matter with `project`, `purpose`, `audience`, `version` and `output` (`README.md`). Sections: Inputs; Instructions; Pinned facts (not rendered); Template.
- Pinned facts (not rendered) is optional. It holds facts of the project that no file of the project owns yet, such as prerequisites, how a tool is installed and the public home of the repository. The README does not print them. The documentation's planner reads them there as an owner. Each is one bullet, dropped the day a file owns the fact, and the section is omitted when the project has none.
- The template of the render: What this project is; What you get; How to start; Where it stands (a table of artefact, version, status, date); Documentation; About this README; a dated footer.

### `recipe-release-notes.md`

- Skeleton of: the release-notes recipe.
- Created by: `/new-project` for a thought project, with the slug filled and a history companion.
- Shape line: carried.
- Holds: front-matter with `project`, `purpose`, `audience`, `version` and `output` (`RELEASE-NOTES.md`). Sections: Inputs (the histories of the intent and of the layers below it, the intent, the decisions and the previous edition); Instructions; Template.
- The template has one section per release, newest first, with the groups Action required, Added, Changed, Removed, Fixed and Rejected, and a section for an approved major version that folds in the minors since the previous major.

### `recipe-presentation.md`

- Skeleton of: the presentation recipe, whose render is slide-by-slide source material.
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `project`, `purpose`, `audience`, `version` and the optional `output`. Sections: Inputs; Instructions (including the format of one slide: a heading `SNN`, `On slide`, `Diagram`, `Speaker notes`); Format (`pptx`, a plain file through pandoc and a published file through a model); Template (a table of slide number, slide, content and diagram).

### `recipe-screenplay.md`

- Skeleton of: the screenplay recipe, whose render is the source of a video or of a player-page event file.
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `project`, `purpose`, `audience`, `version`, `languages` and the optional `output`. Sections: Inputs; Instructions (audience, the one message, the beats pinned so that every render is the same cut, the quotes, length, the title card, what must not appear, translation); Format (`video` or `html-player`, one of the two, never both); Template.
- The template of the render: a title card; a card "What you will see"; one scene per beat, with the time, a caption of two parts (`Now` and `Why`) and a fenced block of what the terminal shows; an end card.

### `recipe-user-stories-export.md`

- Skeleton of: the recipe that exports the user stories for stakeholders, delivery and testers. See [The user stories](../about/the-user-stories.md).
- Created by: not named by its owners.
- Shape line: carried.
- Holds: front-matter with `project`, `purpose`, `audience` and `version`. Sections: Inputs (`35-user-stories.md`); Instructions; Template.
- The template reproduces each story in the order of the input, without group headings, front-matter, history or template comment. No line is wrapped.
- Open question item: the ID, the question, `→ <owner>`, and `(blocker)` at the end where the mark says yes.

### `html-player.html`

- Skeleton of: the player page of the engine.
- Created by: not named by its owners among the skills. `scripts/md2video.py` writes the served page, `docs/videos/index.html`, from it: it replaces the file-list placeholder with the list of the folder's player files and the scripts placeholder with a script tag per file.
- Shape line: not carried.
- Never edit the served page. Edit the skeleton and let the script write the page anew.

### `docs-map.md`

- Skeleton of: the documentation map, the file the documentation pages are planned from. It is never shown to the reader. See [Documentation map](documentation-map.md) for its fields in full.
- Created by: not named by its owners.
- Shape line: not carried.
- Holds: front-matter with `target` (`engine` or a project slug) and `owner` (`projects/<slug>`). Sections: Paths (a line each for the user, the extender and the evaluator); one section per section of the outline (start, use, about, extend, reference); Unowned; Did not fit.
- An entry per page has the fields `title`, `line`, `kind`, `reader`, `says`, `inputs`, `links`, `must-not`, `made`, `evidence` (derived pages only) and `state`.

### `artefact-definition.md`

- Skeleton of: the definition of a kind of artefact, the state file that `/forge <state>` works.
- Created by: `/new-artefact`, which makes the pair of this skeleton and a template that has no skeleton.
- Shape line: not carried.
- Holds: front-matter with `description`. Seven blocks, all present: Target; Inputs; Aim; Partner; Map; Instruments; Course. A block empty on purpose says so with the reason. A closing line says how the files are made.

### `critic-definition.md`

- Skeleton of: a critic lens, the agent file `critic-<lens>.md`.
- Created by: `/new-reviewer critic <name>`.
- Shape line: not carried.
- Holds: front-matter with `name`, `description`, `tools` (`Read, Glob, Grep`), `model` (`inherit`) and `skills` (the critic contract), and a Lens section. The Lens has four parts: what you read; what to go after; categories (the vocabulary of a finding's category); own report sections.

### `challenger-definition.md`

- Skeleton of: a challenger persona, the agent file `challenger-<persona>.md`.
- Created by: `/new-reviewer challenger <name>`.
- Shape line: not carried.
- Holds: front-matter with `name`, `description`, `tools` (`Read, Glob, Grep, WebSearch, WebFetch`), `model` (`inherit`) and `skills` (the challenger contract), and a Lens section. The Lens has two parts: who you are; what to go after.

### `check-definition.md`

- Skeleton of: a check, the agent file `check-<name>.md`.
- Created by: `/new-reviewer check <name>`.
- Shape line: not carried.
- Holds: front-matter with `name`, `description`, `tools` (`Read, Glob, Grep`), `model` (`inherit`) and `skills` (the check contract), and a Lens section. The Lens has three parts: what you read; what you verify; cost.
- The three reviewer skeletons share one rule for the description: when it carries a colon followed by a space, the whole description is put in single quotes, or the agent does not register.

## See also

- [Open questions](../about/open-questions.md): how an open question is written, skeleton by skeleton.
- [What the forge is made of](../extend/what-it-is-made-of.md): where the templates sit in the whole.
- [Documentation map](documentation-map.md): the map's fields in full.
- [Research note and bundle](research-bundle.md): the research note and plan in full.
- [The work product](../about/the-work-product.md): the kind the work skeleton serves.
- [The user stories](../about/the-user-stories.md): the kind the stories' skeleton and the export skeleton serve.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a file keeps only the line that names its template, and what holds for a file made before that rule.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
