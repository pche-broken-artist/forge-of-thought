---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 3666ed95dc11219c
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

This page lists every skeleton in `templates/`, what it is the skeleton
of and which procedure creates a file from it. It is for the extender,
who needs to know which skeleton a change touches. Terms of the forge
are in the [Glossary](glossary.md); where the templates sit in the
whole is on [What the forge is made of](../extend/what-it-is-made-of.md).

In this page the principal is whoever's thinking is being forged, and
the ledger is the file that shows the state of a project, made from
the records at the moment it is read.

## Overview

| Name | What it is for | Created from it by | Where it lives |
|---|---|---|---|
| CLAUDE.local.md | The instance facts of one machine | `/setup` | `templates/CLAUDE.local.md` |
| project.md | The project file: slug, kind, language | `/new-project`, or the migration | `templates/project.md` |
| gitattributes | The ways of merging by path | `/new-project` | `templates/gitattributes` |
| gitignore | What never enters a project's repository | `/new-project` | `templates/gitignore` |
| brief.md | The brief | `/forge brief` | `templates/brief.md` |
| intent.md | The intent | `/forge intent` | `templates/intent.md` |
| thread.md | One thread | `/thread` | `templates/thread.md` |
| assignment.md | The assignment | `/forge assignment` | `templates/assignment.md` |
| brd.md | The BRD | `/forge brd` | `templates/brd.md` |
| user-stories.md | The user stories | `/forge user-stories` | `templates/user-stories.md` |
| solution-design.md | The solution design | `/forge solution-design` | `templates/solution-design.md` |
| work.md | A work specification | `/work` | `templates/work.md` |
| ledger.md | The ledger | `scripts/forge-ledger.py` | `templates/ledger.md` |
| decisions.md | The decisions record | `/new-project` | `templates/decisions.md` |
| history.md | The history companion of a versioned document | `/new-project`, `/forge <state>`, `/work` | `templates/history.md` |
| index.md | A resource index (sources or research) | `/new-project`; entries by `/ingest` and `/research` | `templates/index.md` |
| index-bundle.md | The index of one bundle of sources | `/ingest` | `templates/index-bundle.md` |
| research.md | One research note | `/research` | `templates/research.md` |
| research-plan.md | The head of a research bundle | `/research` | `templates/research-plan.md` |
| recipe.md | The base of every recipe | no command named | `templates/recipe.md` |
| recipe-readme.md | The readme genre of recipe | `/new-project`; iterated by `/recipe readme` | `templates/recipe-readme.md` |
| recipe-release-notes.md | The release-notes genre | `/new-project`; iterated by `/recipe release-notes` | `templates/recipe-release-notes.md` |
| recipe-presentation.md | The presentation genre | `/recipe presentation` | `templates/recipe-presentation.md` |
| recipe-screenplay.md | The screenplay genre | `/recipe screenplay` | `templates/recipe-screenplay.md` |
| recipe-user-stories-export.md | The user-stories-export genre | `/recipe user-stories-export` | `templates/recipe-user-stories-export.md` |
| html-player.html | The player page of the videos | `scripts/md2video.py` | `templates/html-player.html` |
| docs-map.md | The documentation map | the planner agent of `/document` | `templates/docs-map.md` |
| artefact-definition.md | The definition of a kind of artefact | `/new-artefact` | `templates/artefact-definition.md` |
| critic-definition.md | A critic lens | `/new-reviewer` | `templates/critic-definition.md` |
| challenger-definition.md | A challenger persona | `/new-reviewer` | `templates/challenger-definition.md` |
| check-definition.md | A check | `/new-reviewer` | `templates/check-definition.md` |

## The two rules of the directory

The naming rule: a skeleton named `<type>-definition.md` is the
skeleton of the definition of one member of a type the forge can be
extended by. The types are an artefact, a critic lens, a challenger
persona and a check.

The rule of the comments: a file made from a skeleton keeps of its
comments the one line that names it, `<!-- Shape: templates/<name>.md
-->`, where the skeleton has it, and none of the others. Whether a
skeleton has the line is read from its own text:

- Carry the line: project.md, brief.md, intent.md, thread.md,
  assignment.md, brd.md, user-stories.md, solution-design.md, work.md,
  decisions.md, history.md, index.md, index-bundle.md, research.md,
  research-plan.md, recipe.md, recipe-readme.md,
  recipe-release-notes.md, recipe-presentation.md,
  recipe-screenplay.md, recipe-user-stories-export.md.
- Do not carry the line: CLAUDE.local.md, gitattributes, gitignore,
  ledger.md, html-player.html, docs-map.md, artefact-definition.md,
  critic-definition.md, challenger-definition.md,
  check-definition.md.

[Upgrades and migration](../about/upgrades-and-migration.md) gives the
reason a file keeps only that line and what holds for a file made
before the rule.

## The entries

Each entry has the same shape: what the file is the skeleton of, which
procedure creates from it as its owner says it, and its fields or
sections in one line.

### CLAUDE.local.md

- **Skeleton of:** the file of instance facts at the root of the
  engine, kept out of git.
- **Created by:** `/setup` copies it to the root and fills it by
  interview.
- **Holds:** three bullets, Principal (the role), Conversation language
  and Author (the principal's short handle, the author of every record
  he decides).

### project.md

- **Skeleton of:** the project file.
- **Created by:** `/new-project`, or the migration, once at the
  creation of a project; never by a round of work.
- **Holds:** front-matter with `project` (the slug), `kind`
  (`thought` or `library`) and `language` (ISO 639-1, the language of
  the chain's artefacts).
- **A project without the file** is of the shape before the
  migration. The one remedy is `/migrate`. A command reports the shape
  as a fact, a check as one finding with that fix, and nothing else of
  the new shape is raised against the project.
- **A fixture project** carries `fixture: true`.

### gitattributes and gitignore

- **Skeleton of:** the `.gitattributes` and the `.gitignore` of a
  project.
- **Created by:** `/new-project` copies them into every project.
- **gitattributes holds:** line endings normalised for every file;
  `renders/**`, the three root files `/README.md`,
  `/RELEASE-NOTES.md` and `/CONTRIBUTING.md`, `docs/**` and
  `published/*.md` merged as ours, since they are made only on main and
  made again; `published/*.pptx` and `published/*.docx` binary, never
  merged.
- **gitignore holds:** `ledger.md`, the lock files of an open Office
  document, and the noise of macOS, Linux and Windows.
- These two have no front-matter and no sections.

### brief.md

- **Skeleton of:** the brief.
- **Created by:** `/forge brief`, handed over by `/new-project`.
- **Holds:** the header only (`project`, `title`, `author`, `version`,
  `status`); the text below it is free-form.

### intent.md

- **Skeleton of:** the intent.
- **Created by:** `/forge intent`.
- **Holds:** header with `version`, `status`, `project`, `audience`;
  sections Essence, Positions, Facts, Rejected directions and, as an
  optional staging area, Candidate structure for the layer below.

### thread.md

- **Skeleton of:** one thread, one file in `threads/`.
- **Created by:** `/thread`, whose skill says the shape of the file is
  this template's.
- **Header fields:** `id` (the thread's number), `concerns` (an
  artefact as `/forge` names it, or another document by path; several
  comma-separated), `origin` (the principal by default, a document by
  path, or Claude's synthesis), `owner` (the handle of whoever opened
  it), `priority` (high, medium or low), `blocks` (only where something
  waits on it), `status` (open or closed).
- **Body:** the opening paragraph (the matter in one sentence, the
  situation, what will close it, Claude's view marked as his, the
  opening date); one dated paragraph for each continuation; a last
  paragraph dated and marked `closed` with how the matter ended.

### assignment.md

- **Skeleton of:** the assignment.
- **Created by:** `/forge assignment`.
- **Holds:** header with `version`, `status`, `project`, `audience`;
  sections Purpose & Context, Objective, Scope, Requirements,
  Constraints, Assumptions, Deliverables, Open Questions, Success
  Criteria and Terms.

### brd.md

- **Skeleton of:** the BRD.
- **Created by:** `/forge brd`.
- **Holds:** header with `parent`; sections Purpose & Context,
  Objective, Stakeholders, Scope, Dependencies, Assumptions, Use cases,
  Business requirements, Touched areas of the enterprise, Qualities,
  Transition, Phasing, Success criteria, Open questions, Terms and an
  Appendix with the traceability table. The Qualities categories are
  those of ISO/IEC 25010 with the practice of a regulated business.

### user-stories.md

- **Skeleton of:** the user stories, see
  [The user stories](../about/the-user-stories.md).
- **Created by:** `/forge user-stories`.
- **Holds:** header with `parent`; optional plain group headings; per
  story a heading, a free sentence, acceptance criteria and the
  optional parts Edge cases, Risks, Note, Questions and Reference.

### solution-design.md

- **Skeleton of:** the solution design.
- **Created by:** `/forge solution-design`.
- **Holds:** header with `audience`; sections How the parts work
  together, Parts (items with what each realises, the choice made and
  where it lives), Across the parts and Open.

### work.md

- **Skeleton of:** a work specification, see
  [The work product](../about/the-work-product.md).
- **Created by:** `/work`, as a step of its own on the principal's
  word.
- **Holds:** header with `file` (the file this specification makes,
  `work/<name>.<ext>`); sections Task, Inputs, Method, Assumptions,
  Open and Making.
- **The `output:` line:** where the file is also to lie among the
  engine's articles, Making carries the line
  `output: docs/articles/<name>.<ext>`, a path from the engine's root;
  otherwise the line is left out.

### ledger.md

- **Skeleton of:** the ledger.
- **Created by:** `scripts/forge-ledger.py`; the skeleton owns the
  shape and the script keeps its comments.
- **Holds:** header with `project` and `updated`; tables Briefs,
  Documents, Renders, Published, Work, Sources, Dependencies, Research,
  Findings and Challenges; the list Waiting on principal; a Reports
  section that stands only when there is something to report. A
  `library` keeps only Renders, Sources, Dependencies, Research and
  Waiting on principal, and the Findings table returns with a check's
  first finding.

### decisions.md

- **Skeleton of:** the decisions record.
- **Created by:** `/new-project`, with the slug filled and the sample
  record removed.
- **Holds:** one record per decision, numbered, newest last, never
  edited.
- **Record:** Decision, Reason, Verdict and Date.
- **The Verdict line:** `<ID> rejected | parked until <what> |
  obsolete`. It stands only where the decision rules on a finding or a
  challenge, one line for each ID ruled on. A partial verdict is read
  as the verdict on the whole ID.

### history.md

- **Skeleton of:** the history companion of a versioned document.
- **Created by:** `/new-project` for the recipes it makes, `/forge
  <state>` for an artefact, `/work` for a specification.
- **Holds:** header with `project` and `document`; one line per
  record: date, version, author, subject, kind, reason, Action, Was.
  The kinds are created, changed, closed, removed and approved. Reason
  is left out on `created`; `Action` and `Was` only where the record
  has them.

### index.md

- **Skeleton of:** the resource index of `sources/` or `research/`.
- **Created by:** `/new-project` makes the two indexes with the header
  filled and no entries; `/ingest` writes the entries of sources and
  `/research` those of research.
- **Header:** `project` and `directory` (sources or research).
- **Sources entry:** a heading with the file or bundle, then What,
  Origin, Date (from the content, the file or the ingest), Form (text,
  extract of an original, or binary; one form per source), Role (free
  text) and Use for.
- **Research entry:** a heading with the note's file name, then
  Question, Answer in short and Consult when.

### index-bundle.md

- **Skeleton of:** the index of one bundle, `sources/<slug>/`.
- **Created by:** the rules are those of `/ingest`, step 1.
- **Holds:** header with `bundle`, `project`, `date` and `origin`; one
  short paragraph saying what the whole is and whether it arrived whole
  or grows; one entry per file, with the fields of the sources entry
  of index.md in its order.

### research.md

- **Skeleton of:** one research note, one card on one engine. See
  [Research note and bundle](research-bundle.md).
- **Created by:** `/research`.
- **Holds:** header with `date`, `project`, `topic`, `status`,
  `engine`, `model`, `usage`, `run` and `derived_from`; sections In
  short, Question, Key findings, Unexpected, Not found, Options,
  Relevance to this project, Sources, Opened and not used and Search
  record.

### research-plan.md

- **Skeleton of:** the head of a research bundle, `00-plan.md`.
- **Created by:** `/research`.
- **Holds:** header with `date`, `project`, `topic`, `status`,
  `engines` and `derived_from`; sections Summary, Plan (Purpose,
  Perspectives, Assumptions, Left out, Cards, Agents, The second
  engine's review of the draft), Deviations from the plan, Synthesis
  and Notes. A card has Question, Why it matters, What would answer it,
  Where to look, Disconfirming query and Stop rule.

### recipe.md

- **Skeleton of:** the base of every recipe.
- **Created by:** no command is named by the inputs.
- **Header:** `project`, `purpose`, `audience`, `version`; optional
  `output` (a path overriding the default `renders/<recipe>.md`, read
  from the project root, a leading slash meaning the engine root) and
  optional `languages` (the first primary, the rest its translations,
  one render per language).
- **Sections:** Inputs, Instructions, optional Format and Template.
- **Format section:** a recipe without it ends at the Markdown. An
  older recipe's `## Build instructions` reads as this section until
  its next iteration. It is never copied into the render. It names:
  - `Format:` one of pptx, docx, video, html-player, png.
  - the plain file, made by `/render` through pandoc, with a reference
    file (or none) and a page size, A4 or Letter.
  - for a screenplay, `video` or `html-player`, made through
    `scripts/md2video.py` with the pace, the date and the look; it has
    no published file.
  - for `png`, a picture drawn by the renderer itself, with the width
    in pixels stated and the height following the content; no plain
    file through a script and no published file.
  - the published file, made by `/publish` through a model, with a
    template (or none) and the model.

### recipe-readme.md

- **Skeleton of:** the readme genre of recipe, output `README.md`.
- **Created by:** `/new-project` makes it for a project; it is iterated
  by `/recipe readme`.
- **Sections:** Inputs, Instructions, Pinned facts (not rendered) and
  Template.
- **Pinned facts (not rendered):** optional. It holds facts of the
  project that no file of the project owns yet, such as prerequisites,
  how a tool is installed or the public home of the repository. The
  README does not print them; the planner of the documentation reads
  them as an owner. One bullet each, dropped the day a file owns the
  fact, and the section is omitted when the project has none.
- **Template:** What this project is, What you get, How to start,
  Where it stands, Documentation (omitted when the project has no
  `docs/`), About this README, and a dated footer.

### recipe-release-notes.md

- **Skeleton of:** the release-notes genre, output `RELEASE-NOTES.md`.
- **Created by:** `/new-project` makes it for a project; it is
  rendered by `/release`.
- **Sections:** Inputs (the histories of the intent and of the layers
  below it, the intent, the decisions and the previous edition),
  Instructions and Template.
- **Template:** one section per release, newest first, with the groups
  Action required, Added, Changed, Removed, Fixed and Rejected; an
  approved major opens with a few sentences of highlights.

### recipe-presentation.md

- **Skeleton of:** the presentation genre.
- **Created by:** `/recipe presentation`.
- **Sections:** Inputs, Instructions, Format (pptx) and Template.
- **Template:** one section per slide, with on-slide text, an optional
  diagram and speaker notes, listed in a table of number, slide,
  content and diagram.

### recipe-screenplay.md

- **Skeleton of:** the screenplay genre.
- **Created by:** `/recipe screenplay`.
- **Header:** the base fields with `languages`; `output` for an
  html-player in the engine's public folder.
- **Sections:** Inputs, Instructions, Format (one of `video` or
  `html-player`, never both) and Template.
- **Template:** title card, a card of what the viewer will see, scenes
  (a time, a caption of Now and Why, a fenced block of the terminal)
  and an end card.

### recipe-user-stories-export.md

- **Skeleton of:** the user-stories-export genre; the stories are
  described in [The user stories](../about/the-user-stories.md).
- **Created by:** `/recipe user-stories-export`.
- **Sections:** Inputs (`35-user-stories.md`), Instructions and
  Template.
- **Template:** two headings, a purpose line, then each story with its
  criteria and its optional parts, each question on one line.

### html-player.html

- **Skeleton of:** the player page of the videos.
- **Created by:** `scripts/md2video.py` writes the served page
  `docs/videos/index.html` from it. The script replaces the FILES
  placeholder with the list of the folder's html-player files and the
  SCRIPTS placeholder with a script tag per file.
- **Never edit the served page:** edit the skeleton and let the script
  write the page anew.

### docs-map.md

- **Skeleton of:** the documentation map.
- **Created by:** the planner agent of `/document`.
- **Holds:** header with `target` and `owner`; a Paths section by
  reader; one section per section of the outline; Unowned; Did not
  fit. An entry has title, line, kind, reader, says, inputs, links,
  must-not, made, evidence (derived pages only) and state. The fields
  in full are in [Documentation map](documentation-map.md).

### artefact-definition.md

- **Skeleton of:** the definition of a kind of artefact, a state file
  of `.claude/skills/forge/states/`.
- **Created by:** `/new-artefact`; the template of the artefact itself
  has no skeleton, each differing whole.
- **Holds:** a front-matter description and seven blocks: Target,
  Inputs, Aim, Partner, Map, Instruments and Course.

### critic-definition.md, challenger-definition.md and check-definition.md

- **Skeleton of:** an agent file of `.claude/agents/`: a critic lens,
  a challenger persona and a check.
- **Created by:** `/new-reviewer` from `templates/<type>-definition.md`;
  the file has the front-matter and the Lens section and nothing else.
- **Front-matter:** `name`, `description`, `tools`, `model` and
  `skills` naming the contract of its kind.
- **Lens section:** the critic's has four parts (what you read, what
  to go after, categories, own report sections); the challenger's two
  (who you are, what to go after); the check's three (what you read,
  what you verify, cost).

## The open question as each skeleton has it

How an open question is written, skeleton by skeleton, is on
[Open questions](../about/open-questions.md). The item as each
skeleton shows it:

| Skeleton | Item |
|---|---|
| assignment.md | `TBC.0010 (owner: recipients) …` |
| brd.md | `TBC.0010 (owner: <role> \| unassigned; blocker: yes \| no) …` |
| user-stories.md | `TBC.0010 (owner: <who>; blocker: yes \| no) <question>` |
| solution-design.md | `TBC.0010 (owner: <who>; blocker: yes \| no) … Closed by: <what>.` |
| work.md | `TBC.0010 (owner: <who>) … Closed by: <what>.` |

## See also

- [Open questions](../about/open-questions.md): how an open question is written, skeleton by skeleton.
- [What the forge is made of](../extend/what-it-is-made-of.md): where the templates sit in the whole.
- [Documentation map](documentation-map.md): the map's fields in full.
- [Research note and bundle](research-bundle.md): the research note and plan in full.
- [The work product](../about/the-work-product.md): the kind the work skeleton serves.
- [The user stories](../about/the-user-stories.md): the kind the stories' skeleton and the export skeleton serve.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a file keeps only the line that names its template, and what holds for a file made before that rule.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
