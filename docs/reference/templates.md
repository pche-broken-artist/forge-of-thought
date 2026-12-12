---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 8bf9441a1a3508c8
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
  - templates/sad.md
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
  - templates/recipe-sad-impact.md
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

This page lists every skeleton in `templates/`, says what each is the
skeleton of and which command creates a file from it, and is meant for
the extender who adds to the forge or changes a skeleton. The
principal (the person whose thinking is being forged) never edits a
skeleton in the course of normal work. For where the templates sit in
the whole, see [What the forge is made of](../extend/what-it-is-made-of.md);
for any term, the [Glossary](glossary.md).

## The skeletons at a glance

The "Created by" column names a command only where a skill among the
owners says it makes a file from that skeleton. Where none does, the
cell says "not named by its owners".

| Name | What it is for | Created by | Where it lives |
|---|---|---|---|
| CLAUDE.local.md | the instance facts of one machine | `/setup` | `templates/CLAUDE.local.md` |
| project.md | the project file: kind and language | `/new-project` | `templates/project.md` |
| gitattributes | the ways of merging a project's files by path | `/new-project` | `templates/gitattributes` |
| gitignore | what never enters a project's repository | `/new-project` | `templates/gitignore` |
| brief.md | the brief, the first document of a chain | `/forge` | `templates/brief.md` |
| intent.md | the intent, the trunk of the chain | `/forge` | `templates/intent.md` |
| thread.md | one thread, one file | `/thread` with a text | `templates/thread.md` |
| assignment.md | the assignment | `/forge` | `templates/assignment.md` |
| brd.md | the business requirements document | `/forge` | `templates/brd.md` |
| user-stories.md | the user stories | `/forge` | `templates/user-stories.md` |
| solution-design.md | the solution design | `/forge` | `templates/solution-design.md` |
| sad.md | the solution architecture document | `/forge` | `templates/sad.md` |
| work.md | the specification of a work product | `/work` | `templates/work.md` |
| ledger.md | the ledger of a project | not named by its owners | `templates/ledger.md` |
| decisions.md | the log of the principal's decisions | `/new-project` | `templates/decisions.md` |
| history.md | the history companion of a versioned document | `/new-project`, `/forge`, `/work` | `templates/history.md` |
| index.md | the resource index of `sources/` and `research/` | `/new-project` | `templates/index.md` |
| index-bundle.md | the index of one bundle of sources | not named by its owners | `templates/index-bundle.md` |
| research.md | one research note | not named by its owners | `templates/research.md` |
| research-plan.md | the head of a research bundle | not named by its owners | `templates/research-plan.md` |
| recipe.md | the base recipe of a render | not named by its owners | `templates/recipe.md` |
| recipe-readme.md | the recipe of a project's README | `/new-project` | `templates/recipe-readme.md` |
| recipe-release-notes.md | the recipe of the release notes | `/new-project` | `templates/recipe-release-notes.md` |
| recipe-presentation.md | a recipe for a slide deck | not named by its owners | `templates/recipe-presentation.md` |
| recipe-screenplay.md | a recipe for a screenplay | not named by its owners | `templates/recipe-screenplay.md` |
| recipe-user-stories-export.md | a recipe for an export of the user stories | not named by its owners | `templates/recipe-user-stories-export.md` |
| recipe-sad-impact.md | a recipe for the impact view of the SAD | not named by its owners | `templates/recipe-sad-impact.md` |
| html-player.html | the player page of the videos | not named by its owners | `templates/html-player.html` |
| docs-map.md | the documentation map | not named by its owners | `templates/docs-map.md` |
| artefact-definition.md | the definition of a kind of artefact | `/new-artefact` | `templates/artefact-definition.md` |
| critic-definition.md | the file of a critic lens | `/new-reviewer` | `templates/critic-definition.md` |
| challenger-definition.md | the file of a challenger persona | `/new-reviewer` | `templates/challenger-definition.md` |
| check-definition.md | the file of a check | `/new-reviewer` | `templates/check-definition.md` |

## Rules that hold for every skeleton

### The naming rule

A skeleton named `<type>-definition.md` is the skeleton of the
definition of one member of a type the forge can be extended by. The
types are an artefact, a critic lens, a challenger persona and a check.

### The comments of a skeleton

A file made from a skeleton keeps of its comments the one line that
names it, `<!-- Shape: templates/<name>.md -->`, where the skeleton has
it, and none of the others. When a file is made, the remaining
comments of the skeleton are deleted. Why a file keeps only this line,
and what holds for a file made before the rule, is on
[Upgrades and migration](../about/upgrades-and-migration.md).

Whether a skeleton carries the line is read from its own text:

Carry the line:
- `project.md`, `brief.md`, `intent.md`, `thread.md`, `assignment.md`
- `brd.md`, `user-stories.md`, `solution-design.md`, `sad.md`, `work.md`
- `decisions.md`, `history.md`, `index.md`, `index-bundle.md`
- `research.md`, `research-plan.md`
- `recipe.md`, `recipe-readme.md`, `recipe-release-notes.md`,
  `recipe-presentation.md`, `recipe-screenplay.md`,
  `recipe-user-stories-export.md`, `recipe-sad-impact.md`

Do not carry the line:
- `CLAUDE.local.md`, `gitattributes`, `gitignore`
- `ledger.md`, `html-player.html`, `docs-map.md`
- `artefact-definition.md`, `critic-definition.md`,
  `challenger-definition.md`, `check-definition.md`

## The skeletons, one by one

Each entry says what the skeleton is the skeleton of, which command
creates from it, what it holds in one line, and whether its text has
the line that names it.

### CLAUDE.local.md

- **Skeleton of:** the instance file at the engine root, which holds
  facts of one installation and is never committed.
- **Created by:** `/setup`, which copies it to the root and fills it by
  interview.
- **Holds:** three bullets: Principal (a role), Conversation language,
  Author (the principal's short handle, signed on every record he
  decides).
- **Line that names it:** none.

### project.md

- **Skeleton of:** the project file, written once when a project is
  created.
- **Created by:** `/new-project`, which gives every project one, as it
  does the other two project files below.
- **Holds:** front-matter with `project` (the slug), `kind`
  (`thought` or `library`) and `language` (ISO 639-1 code of the
  chain's artefacts); no body.
- **Fixture flag:** a fixture project carries one more field,
  `fixture: true`.
- **A project without the file:** it is of the shape before the
  migration. The one remedy is `/migrate`. A command reports that
  shape as a fact, a check raises it as one finding with that fix, and
  nothing else of the new shape is raised against the project.
- **Line that names it:** yes.

### gitattributes

- **Skeleton of:** the `.gitattributes` of a project, the ways of
  merging files by path.
- **Created by:** `/new-project`.
- **Holds:** normalised line endings for every file; the derived
  files (`renders/**`, the three root files `/README.md`,
  `/RELEASE-NOTES.md` and `/CONTRIBUTING.md`, `docs/**` and
  `published/*.md`) taken as ours at a merge; the published
  `*.pptx` and `*.docx` marked binary.
- **Line that names it:** none.

### gitignore

- **Skeleton of:** the `.gitignore` of a project, what never enters
  its repository.
- **Created by:** `/new-project`, which copies it as it stands.
- **Holds:** the ledger file, the lock files of an open Office
  document, and the operating-system files of macOS, Linux and Windows.
- **Line that names it:** none.

### brief.md

- **Skeleton of:** a brief.
- **Created by:** `/forge`, which creates the first version of an
  artefact from its template as version 0.1.
- **Holds:** a fixed header only (`project`, `title`, `author`,
  `version`, `status`); the text below it is free-form.
- **Line that names it:** yes.

### intent.md

- **Skeleton of:** the intent, the trunk of the chain.
- **Created by:** `/forge`.
- **Holds:** header (`version`, `status`, `project`, `audience`);
  sections Essence, Positions, Facts, Rejected directions and the
  optional Candidate structure for the layer below.
- **Line that names it:** yes.

### thread.md

- **Skeleton of:** one thread, one file in `threads/`.
- **Created by:** `/thread` with a text, which is the birth of a
  thread.
- **Header fields:**
  - `id`: the thread's number
  - `concerns`: an artefact as `/forge` names it, or another document
    of the project by path; several, comma-separated
  - `origin`: the principal (the default), a document by path, or
    Claude's synthesis
  - `owner`: the handle of whoever opened it, changed when the thread
    is handed over
  - `priority`: `high`, `medium` or `low`
  - `blocks`: what waits on it, written only where something does
  - `status`: `open` or `closed`
- **Body, in order:**
  - the opening paragraph: the matter in one whole sentence, the
    situation and what is known, what is to be settled and what will
    close the thread, Claude's view where it has one (marked as its
    own), and the date it was opened
  - one dated paragraph for each time the thread is taken up
  - a final dated paragraph marked `closed`: how the matter ended and
    where what was decided now stands
- **Line that names it:** yes.

### assignment.md

- **Skeleton of:** the assignment.
- **Created by:** `/forge`.
- **Holds:** header (`version`, `status`, `project`, `audience`);
  sections Purpose & Context, Objective, Scope (In scope, and Out of
  scope as `OOS` items), Requirements (`REQ` items in groups),
  Constraints, Assumptions, Deliverables, Open Questions, Success
  Criteria and Terms.
- **Open question:** `TBC.0010 (owner: recipients) …`.
- **Line that names it:** yes.

### brd.md

- **Skeleton of:** the business requirements document.
- **Created by:** `/forge`.
- **Holds:** header (`version`, `status`, `project`, `parent`);
  sections Purpose & Context, Objective, Stakeholders (a table of role
  and involvement), Scope, Dependencies, Assumptions, Use cases,
  Business requirements, Touched areas of the enterprise, Qualities,
  Transition, Phasing, Success criteria, Open questions, Terms and an
  appendix of traceability. Its Qualities section lists one
  non-functional requirement for each of ten categories, taken from
  ISO/IEC 25010 and from the practice of a regulated business.
- **Open question:**
  `TBC.0010 (owner: <role> | unassigned; blocker: yes | no) …`, with a
  closing line "To be supplied from outside".
- **Line that names it:** yes.

### user-stories.md

- **Skeleton of:** the user stories (see
  [The user stories](../about/the-user-stories.md)).
- **Created by:** `/forge`.
- **Holds:** header (`version`, `status`, `project`, `parent`); optional
  group headings; each story as a heading, a free sentence, acceptance
  criteria and the parts Edge cases, Risks, Note, Questions and
  Reference.
- **Open question:**
  `TBC.0010 (owner: <who>; blocker: yes | no) <question>`.
- **Line that names it:** yes.

### solution-design.md

- **Skeleton of:** the solution design.
- **Created by:** `/forge`.
- **Holds:** header (`version`, `status`, `project`, `audience`);
  sections How the parts work together, Parts (`SOL` items, each with
  Realises, Choice and Where), Across the parts and Open.
- **Open question:**
  `TBC.0010 (owner: <who>; blocker: yes | no) … Closed by: <what>.`
- **Line that names it:** yes.

### sad.md

- **Skeleton of:** the solution architecture document.
- **Created by:** `/forge`.
- **Holds:** header (`version`, `status`, `project`, `audience`);
  sections Baseline and target, Business, Information systems
  (Applications and Data), Technology, Interfaces, Infrastructure,
  qualities and security, Principles, Deployment and handover to
  operation, Decisions and Open. Building blocks are `BB` items and
  interfaces `INT` items.
- **Open question:**
  `TBC.0010 (owner: <who>; blocker: yes | no) … Closed by: <what>.`
- **Line that names it:** yes.

### work.md

- **Skeleton of:** the specification of a work product (see
  [The work product](../about/the-work-product.md)).
- **Created by:** `/work`, as a step of its own on the principal's
  word.
- **Holds:** header (`version`, `status`, `project`, `file`, the file
  the specification makes); sections Task, Inputs, Method,
  Assumptions, Open and Making.
- **The `output:` line of Making:** where the file is also to lie among
  the engine's articles, Making carries a line
  `output: docs/articles/<name>.<ext>`, the path from the engine's
  root. The line is left out otherwise.
- **Open question:** `TBC.0010 (owner: <who>) … Closed by: <what>.`
- **Line that names it:** yes.

### ledger.md

- **Skeleton of:** the ledger, the single source of truth for the state
  of a project (a table file made at read time and never kept in git).
- **Created by:** not named by its owners.
- **Holds:** header (`project`, `updated`); tables Briefs, Documents,
  Renders, Published, Work, Sources, Dependencies, Research, Findings
  and Challenges; the list Waiting on principal; and a Reports section
  that stands only when there is something to say. Each table's comment
  says which record or field each column is read from.
- **Line that names it:** none.

### decisions.md

- **Skeleton of:** the append-only log of the principal's decisions.
- **Created by:** `/new-project`, with the slug filled and the sample
  record removed.
- **Holds:** header (`project`); one record per decision with Decision,
  Reason, Verdict and Date.
- **The Verdict line:** `**Verdict:** <ID> rejected | parked until
  <what> | obsolete`. It stands only where the decision rules on a
  finding or a challenge, one line for each ID it rules on.
- **Line that names it:** yes.

### history.md

- **Skeleton of:** the history companion of a versioned document.
- **Created by:** `/new-project` (the companions of the recipes it
  makes), `/forge` (the companion of an artefact) and `/work` (the
  companion of a specification).
- **Holds:** header (`project`, `document`); one line for each change,
  appended at the end and never rewritten, of the form date, version,
  author, subject, kind (`created`, `changed`, `closed`, `removed` or
  `approved`), reason, `Action` and `Was`, where the record has them.
- **Line that names it:** yes.

### index.md

- **Skeleton of:** the resource index of `sources/` and of `research/`.
- **Created by:** `/new-project`, with the header filled and no
  entries.
- **Header:** `project` and `directory` (`sources` or `research`).
- **A sources entry**, headed by the file or bundle, has the fields:
  - What: what the resource is, in one or two sentences
  - Origin: where it came from
  - Date: `YYYY-MM-DD`, from the content, the file or the ingest;
    best effort, never asked
  - Form: `text`, `extract of <original>` or `binary`; one form per
    source
  - Role: free text
  - Use for: what to reach for it for
- **A research entry**, headed by the file name `YYYY-MM-DD-<topic>.md`,
  has the fields Question, Answer in short and Consult when.
- **Line that names it:** yes.

### index-bundle.md

- **Skeleton of:** the index of one bundle of sources, `sources/<slug>/`.
- **Created by:** not named by its owners.
- **Holds:** header (`bundle`, `project`, `date`, `origin`); one short
  paragraph on what the whole bundle is and why it entered sources
  (it also says whether the bundle arrived whole or grows); then one
  entry per file with the fields of the sources entry of `index.md`,
  in its order.
- **Line that names it:** yes.

### research.md

- **Skeleton of:** one research note, one card answered by one engine.
  See [Research note and bundle](research-bundle.md) for it in full.
- **Created by:** not named by its owners.
- **Holds:** header (`date`, `project`, `topic`, `status`, `engine`,
  `model`, `usage`, `run`, `derived_from`); sections In short,
  Question, Key findings, Unexpected, Not found, Options, Relevance to
  this project, Sources, Opened and not used and Search record.
- **Line that names it:** yes.

### research-plan.md

- **Skeleton of:** the head of a research bundle, `00-plan.md`: the
  confirmed plan and, under it, the synthesis. See
  [Research note and bundle](research-bundle.md) for it in full.
- **Created by:** not named by its owners.
- **Holds:** header (`date`, `project`, `topic`, `status`, `engines`,
  `derived_from`); sections Summary, Plan (Purpose, Perspectives,
  Assumptions, Left out, Cards, Agents, and the second engine's review
  of the draft), Deviations from the plan, Synthesis and Notes. A card
  has Question, Why it matters, What would answer it, Where to look,
  Disconfirming query and Stop rule.
- **Line that names it:** yes.

### recipe.md

- **Skeleton of:** the base recipe of a render.
- **Created by:** not named by its owners.
- **Holds:** header (`project`, `purpose`, `audience`, `version`, and
  the optional `output` and `languages`); sections Inputs,
  Instructions, the optional Format and Template.
- **Format section:** the line `Format:` names one of `pptx`, `docx`,
  `video`, `html-player` or `png`. Then follow the plain file, made by
  `/render` (a reference path, a page size; for a `video` or an
  `html-player` the pace, the date and the look; for a `png` the width
  in pixels), and the published file, made by `/publish` through a
  model (a template path, the model's name, anything else it must
  know). A recipe without the section ends at the Markdown.
- **The `output:` line:** optional; it overrides the default
  `renders/<recipe>.md`. Where the Format makes a file of its own, a
  video or a picture, it gives the place of that file. The path is
  read relative to the project root, and a leading slash means the
  engine root.
- **The `languages:` line:** optional; the first language is primary
  and the rest are its translations, one render per language.
- **Line that names it:** yes.

### recipe-readme.md

- **Skeleton of:** the recipe of a project's README.
- **Created by:** `/new-project`, with its history companion.
- **Holds:** header (`project`, `purpose`, `audience`, `version`,
  `output`); sections Inputs, Instructions, Pinned facts (not
  rendered) and Template. The template has the title, a subtitle and
  the sections What this project is, What you get, How to start, Where
  it stands, Documentation and About this README.
- **Pinned facts (not rendered):** optional. It holds facts of the
  project that no file owns yet, such as prerequisites, how a tool is
  installed or the public home of the repository. The README does not
  print them. The documentation's planner reads them as an owner. One
  bullet each; a fact is dropped the day a file owns it; the section
  is left out where the project has none.
- **Line that names it:** yes.

### recipe-release-notes.md

- **Skeleton of:** the recipe of the release notes.
- **Created by:** `/new-project`, with its history companion.
- **Holds:** header (`project`, `purpose`, `audience`, `version`,
  `output`); sections Inputs (the histories of the chain, the previous
  edition of the notes), Instructions and Template. A release section
  has the groups Action required, Added, Changed, Removed, Fixed and
  Rejected.
- **Line that names it:** yes.

### recipe-presentation.md

- **Skeleton of:** a recipe whose render is slide-by-slide source
  material for a presentation.
- **Created by:** not named by its owners.
- **Holds:** header (`project`, `purpose`, `audience`, `version`);
  sections Inputs, Instructions (with the per-slide format: title,
  on-slide text, diagram, speaker notes), Format (`pptx`) and Template
  (a table of slide number, slide, content and diagram).
- **Line that names it:** yes.

### recipe-screenplay.md

- **Skeleton of:** a recipe whose render is the screenplay of a video.
- **Created by:** not named by its owners.
- **Holds:** header (`project`, `purpose`, `audience`, `version`,
  `languages`); sections Inputs, Instructions (the beats, the quotes,
  the length, the translation), Format (`video` or `html-player`,
  never both) and Template (title card, a card of what the viewer will
  see, scenes with Now and Why and the terminal lines, an end card).
- **The `output:` line:** for the `html-player` format it points into
  the engine's `docs/videos/` folder; it is left out to keep the
  render in `renders/`.
- **Line that names it:** yes.

### recipe-user-stories-export.md

- **Skeleton of:** a recipe whose render is an export of the user
  stories for a wiki or a tracker (see
  [The user stories](../about/the-user-stories.md)).
- **Created by:** not named by its owners.
- **Holds:** header (`project`, `purpose`, `audience`, `version`);
  sections Inputs, Instructions and Template. The template is a
  heading, a purpose line in italics and then the stories in the
  shape of the stories' skeleton. A question stands on one line as
  `TBC.NNNN <question> → <owner>`.
- **Line that names it:** yes.

### recipe-sad-impact.md

- **Skeleton of:** a recipe whose render is the impact of the change,
  drawn from the SAD.
- **Created by:** not named by its owners.
- **Holds:** header (`project`, `purpose`, `audience`, `version`);
  sections Inputs, Instructions and Template. The template is a
  title, the baseline and target, and groups of lines for building
  blocks and for interfaces, each with its category and its effect.
- **Line that names it:** yes.

### html-player.html

- **Skeleton of:** the player page of the engine's videos.
- **Created by:** not named by its owners. The served page is written
  from this skeleton by the script that makes videos, which replaces a
  `FILES` placeholder with the list of the folder's player files and a
  `SCRIPTS` placeholder with one script tag for each. The served page
  is never edited; the skeleton is edited and the page written anew.
- **Holds:** one HTML page with its styles and code; only its head
  comment is described here.
- **Line that names it:** none.

### docs-map.md

- **Skeleton of:** the documentation map (see
  [Documentation map](documentation-map.md) for its fields in full).
- **Created by:** not named by its owners.
- **Holds:** header (`target`, `owner`); sections Paths (one line for
  each reader: user, extender, evaluator), one section for each part of
  the outline (start, use, about, extend, reference), Unowned and Did
  not fit. An entry for a page has the fields title, line, kind,
  reader, says, inputs, links, must-not, made, evidence (derived pages
  only) and state.
- **Line that names it:** none.

### artefact-definition.md

- **Skeleton of:** the definition of a kind of artefact.
- **Created by:** `/new-artefact`, which makes the pair of a definition
  from this skeleton and a template, the second having no skeleton.
- **Holds:** a description in the front-matter and the seven blocks
  Target, Inputs, Aim, Partner, Map, Instruments and Course, with a
  closing line on how the files are made.
- **Line that names it:** none.

### critic-definition.md

- **Skeleton of:** the file of a critic lens.
- **Created by:** `/new-reviewer`, which makes the agent file from it,
  its front-matter and its Lens section and nothing else.
- **Holds:** front-matter (`name`, `description`, `tools`, `model`,
  `skills`) and a Lens section with four parts: what the lens reads,
  what to go after, the categories, and its own report sections.
- **Line that names it:** none.

### challenger-definition.md

- **Skeleton of:** the file of a challenger persona.
- **Created by:** `/new-reviewer`, in the same way.
- **Holds:** front-matter (`name`, `description`, `tools`, `model`,
  `skills`) and a Lens section with two parts: who the persona is, and
  what to go after.
- **Line that names it:** none.

### check-definition.md

- **Skeleton of:** the file of a check.
- **Created by:** `/new-reviewer`, in the same way.
- **Holds:** front-matter (`name`, `description`, `tools`, `model`,
  `skills`) and a Lens section with three parts: what the check reads,
  what it verifies, and its cost.
- **Line that names it:** none.

## See also

- [Open questions](../about/open-questions.md): how an open question is written, skeleton by skeleton.
- [What the forge is made of](../extend/what-it-is-made-of.md): where the templates sit in the whole.
- [Documentation map](documentation-map.md): the map's fields in full.
- [Research note and bundle](research-bundle.md): the research note and plan in full.
- [The work product](../about/the-work-product.md): the kind the work skeleton serves.
- [The user stories](../about/the-user-stories.md): the kind the stories' skeleton and the export skeleton serve.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a file keeps only the line that names its template, and what holds for a file made before that rule.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
