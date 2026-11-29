---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 9e07a8b3b563673c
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
  - CLAUDE.md#Isolated reviewers
  - CLAUDE.md#Templates
---

# Templates

This page lists every skeleton in the engine's `templates/` folder for
the extender: what each is the skeleton of, which command or procedure
creates a file from it, and the fields or sections it fixes. A
template is a skeleton: the shape of a file, with placeholders. The
principal is whoever's thinking is being forged; a command is a slash
command that Claude, the machine side of the forge, runs.

## The rules of the folder

- A skeleton named `<type>-definition.md` is the skeleton of the
  definition of one member of a type the forge can be extended by.
  The types are an artefact, a critic lens, a challenger persona and a
  check.
- A file made from a skeleton keeps of its comments the one line that
  names it, `<!-- Shape: templates/<name>.md -->`, where the skeleton
  has it, and none of the others.
- Not every skeleton carries that line. The files of the
  reviewer-definition skeletons, the ledger, the map, the player page
  and the two git templates have none to keep.

## Overview

| Template | Skeleton of | Created by | Where the made file lives |
|---|---|---|---|
| `CLAUDE.local.md` | the instance facts | `/setup` | the engine root |
| `project.md` | the project file | `/new-project` | project root |
| `gitattributes` | the ways of merging by path | `/new-project` | project root, as `.gitattributes` |
| `gitignore` | what never enters git | `/new-project` | project root, as `.gitignore` |
| `brief.md` | a brief | `/forge brief` | `00-brief.md` |
| `intent.md` | the intent | `/forge intent` | `10-intent.md` |
| `thread.md` | a thread | `/thread` | `threads/` |
| `assignment.md` | the assignment | `/forge assignment` | `20-assignment.md` |
| `brd.md` | the business requirements document | `/forge brd` | `30-brd.md` |
| `user-stories.md` | the user stories | `/forge user-stories` | `35-user-stories.md` |
| `solution-design.md` | the solution design | `/forge solution-design` | project root, numbered |
| `work.md` | a work specification | `/work` | `work/<name>.spec.md` |
| `ledger.md` | the ledger | `scripts/forge-ledger.py` | `ledger.md` |
| `decisions.md` | the decisions record | `/new-project` | `decisions.md` |
| `history.md` | the history companion | the procedure that creates the document | beside the document |
| `index.md` | a resource index | `/new-project`, then `/ingest` and `/research` | `sources/00-INDEX.md`, `research/00-INDEX.md` |
| `index-bundle.md` | the index of a source bundle | the ingest procedure | `sources/<slug>/00-INDEX.md` |
| `research.md` | a research note | `/research` | `research/` |
| `research-plan.md` | the head of a research bundle | `/research` | `research/<date>-<topic>/00-plan.md` |
| `recipe.md` | a recipe | the comment names none | `recipes/<recipe>.md` |
| `recipe-readme.md` | the readme recipe | `/new-project` | `recipes/readme.md` |
| `recipe-release-notes.md` | the release-notes recipe | `/new-project` | `recipes/release-notes.md` |
| `recipe-presentation.md` | a presentation recipe | `/recipe presentation` | `recipes/` |
| `recipe-screenplay.md` | a screenplay recipe | `/recipe screenplay` | `recipes/` |
| `recipe-user-stories-export.md` | the stories export recipe | `/recipe user-stories-export` | `recipes/` |
| `html-player.html` | the player page of the engine's videos | `scripts/md2video.py` | `docs/videos/index.html` |
| `docs-map.md` | the documentation map | the planner agent of `/document` | `docs-map.md` |
| `artefact-definition.md` | the definition of an artefact | `/new-artefact` | `.claude/skills/forge/states/` |
| `critic-definition.md` | a critic lens | `/new-reviewer critic` | `.claude/agents/critic-<lens>.md` |
| `challenger-definition.md` | a challenger persona | `/new-reviewer challenger` | `.claude/agents/challenger-<persona>.md` |
| `check-definition.md` | a check | `/new-reviewer check` | `.claude/agents/check-<name>.md` |

## The files

### `CLAUDE.local.md`

- Skeleton of: the instance facts, the file of one installation.
- Created by: `/setup`, which copies it to the engine root and fills
  it.
- Holds: three bullets, the principal (the role), the conversation
  language and the author (the principal's short handle, the author of
  every record he decides).

### `project.md`

- Skeleton of: the project file.
- Created by: `/new-project`, or by the migration.
- Holds: front-matter with `project` (the slug), `kind` (`thought` or
  `library`) and `language` (ISO 639-1, the language of the chain's
  artefacts).
- The file is written once at the creation of a project, never by a
  round, and merged as text.
- A fixture project carries `fixture: true` in the same front-matter.
- A project without this file has the shape from before the
  migration. The one remedy is `/migrate`. A command reports that
  shape as a fact, a check as one finding with that fix, and nothing
  else of the new shape is raised against it.

### `gitattributes`

- Skeleton of: the `.gitattributes` of a project, copied by
  `/new-project`.
- Holds: line endings normalised for every file (`* text=auto`); the
  derived paths taken as ours at a merge (`merge=ours`), because they
  are made only on `main` and made again.
- The derived paths are `renders/**`, `docs/**`, `published/*.md` and
  the three root files `/README.md`, `/RELEASE-NOTES.md` and
  `/CONTRIBUTING.md`.
- The three root files are anchored by a leading slash. A bare name
  would match at every depth and, with case-insensitive matching, in
  every case, `recipes/readme.md` among them.
- The published `.pptx` and `.docx` files are marked `binary`, never
  merged.

### `gitignore`

- Skeleton of: the `.gitignore` of a project, copied by `/new-project`
  as it stands.
- Holds: the ledger (`ledger.md`), the lock files of an open Office
  document (`~$*`), and the noise of the operating systems (macOS,
  Linux and Windows).

### `brief.md`

- Skeleton of: a brief.
- Created by: `/forge brief`, at its first version.
- Holds: only a header (`project`, `title`, `author`, `version`,
  `status`). The text below it is free-form.

### `intent.md`

- Skeleton of: the intent, the trunk of the chain.
- Created by: `/forge intent`, at its first version.
- Holds: a header (`version`, `status`, `project`, `audience`) and the
  sections Essence, Positions, Facts, Rejected directions and, as an
  optional staging area, Candidate structure for the layer below.

### `thread.md`

- Skeleton of: a thread, one file in `threads/`.
- Created by: `/thread`.
- Header: `id`, `concerns` (an artefact, or another document of the
  project by path), `origin` (the principal by default, a document by
  path, or Claude's synthesis), `owner` (a handle), `priority` (high,
  medium or low), `blocks` (only where something waits on the thread)
  and `status` (open or closed).
- Body, three parts:
  - The opening paragraph: the matter in one whole sentence, the
    situation, what is to be settled and what will close it, and
    Claude's view where he has one, ending with the opening date.
  - A dated paragraph for each time the thread is taken up.
  - A closing paragraph, dated and marked `closed`, saying how the
    matter ended and where the result now stands.

### `assignment.md`

- Skeleton of: the assignment.
- Created by: `/forge assignment`, at its first version.
- Holds: a header (`version`, `status`, `project`, `audience`) and the
  sections Purpose & Context, Objective, Scope (in scope, out of
  scope), Requirements (in plain groups), Constraints, Assumptions,
  Deliverables, Open Questions, Success Criteria and Terms.
- Open question: an item with an owner, the recipients by default.

### `brd.md`

- Skeleton of: the business requirements document.
- Created by: `/forge brd`, at its first version.
- Header: `version`, `status`, `project` and `parent`. `parent` is the
  assignment or the intent. A BRD made from a source is a work
  product.
- Sections: Purpose & Context, Objective, Stakeholders (roles, never
  names), Scope, Dependencies, Assumptions, Use cases, Business
  requirements (in groups), Touched areas of the enterprise, Qualities,
  Transition, Phasing, Success criteria, Open questions, Terms and an
  appendix of traceability.
- Qualities: one item per category that applies, the categories taken
  from the public standard ISO/IEC 25010 and the practice of a
  regulated business.
- Open question: an item with an owner (a role or `unassigned`) and a
  blocker mark (yes or no), followed by a list of what is to be
  supplied from outside.

### `user-stories.md`

- Skeleton of: the user stories.
- Created by: `/forge user-stories`, at its first version.
- Header: `version`, `status`, `project` and `parent`. `parent` is the
  BRD or, on the principal's word for a small change, the intent.
  Stories from a source are a work product.
- Body: optional groups as plain headings, then the stories.
- A story is a heading with its name, a free sentence (who or what,
  what is to happen, so that), and acceptance criteria, one behaviour
  each. Then the parts a story may have:
  - Edge cases (a situation and what happens).
  - Risks (a risk and a mitigation or its consequences).
  - Note (what lies behind a link, and the link).
  - Questions (an open-question item with owner and blocker mark).
  - Reference (the items the story rests on).

### `solution-design.md`

- Skeleton of: the solution design.
- Created by: `/forge solution-design`, at its first version.
- Holds: a header (`version`, `status`, `project`, `audience`) and the
  sections How the parts work together, Parts (in groups), Across the
  parts and Open.
- A part is an item with a name, what it is and answers for, what it
  realises, its choice (chosen against what, at what cost, or no real
  alternative) and its location as a path.
- Open question: an item with an owner, a blocker mark and what would
  close it.

### `work.md`

- Skeleton of: the specification of a work product.
- Created by: `/work`.
- Header: `version`, `status`, `project` and `file` (the file this
  specification makes).
- Sections: Task, Inputs (items by ID and files by path, as they
  stand), Method, Assumptions, Open and Making.
- Open question: an item with an owner and what would close it.
- Making says how the file is made from the specification. It may
  carry a line `output: docs/articles/<name>.<ext>`, a path from the
  engine's root, where the file is also to lie among the engine's
  articles; otherwise the line is left out.

### `ledger.md`

- Skeleton of: the ledger, the state of a project.
- Created by: `scripts/forge-ledger.py`, at read time and never in
  git.
- Header: `project` and `updated`.
- Tables: Briefs, Documents, Renders, Published, Work, Sources,
  Dependencies, Research, Findings and Challenges. Then the list
  Waiting on principal, and Reports, which stands only when there is
  something to report.
- A `library` keeps only Renders, Sources, Dependencies, Research and
  Waiting on principal. Its Findings table returns with the first
  finding of a check.

### `decisions.md`

- Skeleton of: the decisions record, append-only.
- Created by: `/new-project`, the slug filled and the sample record
  removed.
- Record: a heading with the decision in one line, then Decision,
  Reason and Date.
- A Verdict line is added only where the decision rules on a finding
  or a challenge. It names the item and is one of `rejected`,
  `parked until <what>` or `obsolete`, one line for each item.

### `history.md`

- Skeleton of: the history companion of a versioned document.
- Created by: the procedure that creates the document. `/forge
  <state>` makes it with an artefact at its first version, and
  `/new-project` with each of the two recipes.
- Header: `project` and `document`.
- A record is one line, appended and never rewritten: date, version,
  author, subject, kind, reason, `Action` and `Was`. The kinds are
  created, changed, closed, removed and approved.
- Reason is left out on `created`. `Action` and `Was` stand only where
  the record has them, `Was` always last.

### `index.md`

- Skeleton of: the resource index of `sources/` and of `research/`.
- Created by: `/new-project`, with the header filled and no entries.
  Entries are added by `/ingest` for sources and by `/research` for
  research.
- Header: `project` and `directory` (`sources` or `research`).
- A source entry has the fields What, Origin, Date (from the content,
  the file or the ingest), Form (text, extract of an original, or
  binary), Role and Use for.
- A research entry has the fields Question, Answer in short and
  Consult when.

### `index-bundle.md`

- Skeleton of: the index of one source bundle, `sources/<slug>/`.
- Created by: the ingest procedure.
- Header: `bundle`, `project`, `date` and `origin`.
- Body: one short paragraph saying what the whole bundle is, whether
  it arrived whole or grows, and why it entered sources. Then one
  entry per file with the fields of a sources entry in `index.md`, in
  that order.

### `research.md`

- Skeleton of: a research note, one card on one engine. The note is
  immutable from its filing.
- Created by: `/research`.
- Header: `date`, `project`, `topic`, `status`, `engine`, `model`,
  `usage`, `run` and `derived_from`.
- Sections: In short, Question, Key findings, Unexpected, Not found,
  Options, Relevance to this project, Sources, Opened and not used and
  Search record.
- Options is left out when the card asked for a fact, not a choice.
- The note and the plan in full: [Research note and
  bundle](research-bundle.md).

### `research-plan.md`

- Skeleton of: the head of a research bundle, `00-plan.md`.
- Created by: `/research`.
- Header: `date`, `project`, `topic`, `status` (`draft` from the
  confirmation of the plan, `immutable` from the filing of the
  synthesis), `engines` and `derived_from`.
- Sections: Summary, Plan, Deviations from the plan, Synthesis and
  Notes.
- The Plan holds Purpose, Perspectives, Assumptions, Left out, Cards,
  Agents and the second engine's review of the draft. A card has the
  fields Question, Why it matters, What would answer it, Where to
  look, Disconfirming query and Stop rule.
- The Synthesis holds Completeness (card by card), Answers side by
  side, Unexpected (gathered), Not found (gathered) and Claude's view.

### `recipe.md`

- Skeleton of: a recipe, the instructions from which a render is made.
- Created by: no input names a command for this base skeleton. Its
  genre skeletons below name theirs.
- Header: `project`, `purpose`, `audience` and `version`. Two lines
  are optional: `output` (a path replacing the default
  `renders/<recipe>.md`; a leading slash means the engine root) and
  `languages` (the first is primary, the rest are its translations,
  one render per language). A recipe carries no status.
- Sections: Inputs, Instructions, an optional Format and Template.
- Format, when present, is never copied into the render. It names one
  of `pptx`, `docx`, `video`, `html-player` or `png`:
  - The plain file, made by `/render` through pandoc, with a
    reference document or none and a page size (A4 or Letter).
  - For a screenplay, `video` or `html-player`, made through
    `scripts/md2video.py`, with the pace, the date and the look
    stated.
  - For `png`, a picture the renderer draws itself, with its width in
    pixels. It has no plain file through a script and no published
    file.
  - The published file, made by `/publish` through a model, with a
    template or none and the model's name.
- A recipe without a Format ends at the Markdown. An older recipe's
  `## Build instructions` reads as Format until its next iteration.
- Template is the literal skeleton of the render, always Markdown.

### `recipe-readme.md`

- Skeleton of: the readme recipe, whose render is `README.md` at the
  project root.
- Created by: `/new-project`, with its history companion. On a
  library the inputs are the ledger and the two resource indexes.
- Header: `project`, `purpose`, `audience`, `version` and `output`.
- Sections: Inputs, Instructions, an optional Pinned facts (not
  rendered) and Template.
- Pinned facts hold facts of the project that no file owns yet, such as
  prerequisites, how a tool is installed or the public home of the
  repository. The README does not print them. The documentation's
  planner reads them as an owner. Each is one bullet, and the section
  is omitted when the project has none.
- The template has the sections What this project is, What you get,
  How to start, Where it stands, Documentation (omitted when the
  project has no `docs/`) and About this README, then the render date.

### `recipe-release-notes.md`

- Skeleton of: the release-notes recipe, whose render is
  `RELEASE-NOTES.md`.
- Created by: `/new-project`, with its history companion.
- Header: `project`, `purpose`, `audience`, `version` and `output`.
- Inputs: the history of the intent and of each layer below it, the
  intent, the decisions and the previous edition.
- Template: one section per release, newest first, headed with the
  version and the date. Its groups are Action required, Added,
  Changed, Removed, Fixed and Rejected. An approved major carries a
  highlights paragraph, and the earlier releases are carried over
  verbatim.

### `recipe-presentation.md`

- Skeleton of: a presentation recipe, whose render is a slide-by-slide
  deck definition.
- Created by: `/recipe presentation`.
- Header: as in `recipe.md`, with `output` optional.
- Sections: Inputs, Instructions, Format (`pptx`) and Template.
- Each slide has an On slide part, an optional Diagram (an inline
  Mermaid block or a reference to a render of the project) and
  Speaker notes. The template is a table of slides with their
  content and diagram.

### `recipe-screenplay.md`

- Skeleton of: a screenplay recipe, from which `scripts/md2video.py`
  makes the video or the events of the player page.
- Created by: `/recipe screenplay`.
- Header: as in `recipe.md`, with `languages`. For an `html-player`
  the optional `output` points into the engine's `docs/videos/`.
- Sections: Inputs, Instructions, Format and Template.
- Format is one of `video` or `html-player`, never both.
- The template has a title card, a card What you will see, scenes and
  an end card. A scene has a time, a caption of two parts (Now and
  Why) and a fenced block of what the terminal shows.

### `recipe-user-stories-export.md`

- Skeleton of: the export recipe for the user stories, whose render
  is a plain list of stories for a wiki or a tracker.
- Created by: `/recipe user-stories-export`.
- Header: `project`, `purpose`, `audience` and `version`.
- Inputs: the user stories file. The template has two headings, a
  purpose line in italics and then the stories, each with the parts it
  has. The export carries no group headings, no front-matter, no
  history and no template comment.
- The kind it serves: [The user stories](../about/the-user-stories.md).

### `html-player.html`

- Skeleton of: the player page of the engine's videos.
- Created by: `scripts/md2video.py` writes the served page
  `docs/videos/index.html` from it. The script replaces a placeholder
  for the list of the folder's player files and a placeholder for a
  script tag per file.
- The served page is never edited. The skeleton is edited and the
  script writes the page anew.

### `docs-map.md`

- Skeleton of: the documentation map.
- Created by: the planner agent of `/document`.
- Header: `target` (`engine` or a project slug) and `owner`.
- Sections: Paths (the pages of each reader: user, extender,
  evaluator), then one section per section of the outline (`start`,
  `use`, `about`, `extend`, `reference`), then Unowned and Did not
  fit.
- A page entry has the fields title, line, kind (how-to, explanation
  or reference), reader, says, inputs, links, must-not, made
  (mirrored or derived), evidence (derived pages only) and state (new,
  keep, regenerate or remove).
- The fields in full: [Documentation map](documentation-map.md).

### `artefact-definition.md`

- Skeleton of: the definition of a kind of artefact.
- Created by: `/new-artefact`. The definition lies in
  `.claude/skills/forge/states/`, paired with a template of the
  artefact that has no skeleton, each template differing whole.
- Holds: front-matter with a `description`, and seven blocks: Target,
  Inputs, Aim, Partner, Map, Instruments and Course. Every block is
  present, and a block empty on purpose says so with the reason. The
  skeleton ends with one line on how the files are made.

### `critic-definition.md`

- Skeleton of: a critic lens, the file `.claude/agents/critic-<lens>.md`.
- Created by: `/new-reviewer critic`.
- Holds: front-matter with `name`, `description`, `tools` (`Read`,
  `Glob`, `Grep`), `model` and `skills`, and a Lens section of four
  parts: what the lens reads, what it goes after, its categories and
  its own report sections.
- Where the description carries a colon followed by a space, the
  whole description goes in single quotes, or the agent does not
  register.

### `challenger-definition.md`

- Skeleton of: a challenger persona, the file
  `.claude/agents/challenger-<persona>.md`.
- Created by: `/new-reviewer challenger`.
- Holds: the same front-matter, with the tools `Read`, `Glob`, `Grep`,
  `WebSearch` and `WebFetch`, and a Lens section of two parts: who the
  persona is and what it goes after.
- The same rule of the quoted description holds.

### `check-definition.md`

- Skeleton of: a check, the file `.claude/agents/check-<name>.md`.
- Created by: `/new-reviewer check`.
- Holds: the same front-matter as a critic lens, and a Lens section of
  three parts: what the check reads, what it verifies (each rule with
  its owner cited) and its cost.
- The same rule of the quoted description holds.

## See also

- [What the forge is made of](../extend/what-it-is-made-of.md): where
  the templates sit in the whole.
- [Open questions](../about/open-questions.md): how an open question
  is written, skeleton by skeleton.
- [The work product](../about/the-work-product.md): the kind the work
  skeleton serves.
- [The user stories](../about/the-user-stories.md): the kind the
  stories' skeleton and the export skeleton serve.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a
  file keeps only the line that names its template, and what holds
  for a file made before that rule.
- [Documentation map](documentation-map.md): the map's fields in full.
- [Research note and bundle](research-bundle.md): the research note
  and plan in full.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
