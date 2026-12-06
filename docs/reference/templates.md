---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: c78044fc23342070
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

This page lists every skeleton in `templates/`, what it is the
skeleton of and which procedure creates a file from it. It is written
for the extender, who adds or changes a kind of document and needs to
know which skeleton serves it. A skeleton is the shape of a file; the
rules of what the file holds belong to its definition (the state file
of an artefact, or the skill of a command). For where the templates
sit in the whole, see
[What the forge is made of](../extend/what-it-is-made-of.md). Terms of
the forge are in the [Glossary](glossary.md).

## Two rules of the directory

The first rule is the name. A skeleton called
`<type>-definition.md` is the skeleton of the definition of one member
of a type the forge can be extended by: an artefact, a critic lens, a
challenger persona or a check.

The second rule is the comments. A file made from a skeleton keeps of
the skeleton's comments the one line that names it,
`<!-- Shape: templates/<name>.md -->`, where the skeleton has it, and
none of the others. Some skeletons carry no such line (for example
`CLAUDE.local.md`, `gitattributes`, `gitignore`, `ledger.md`,
`docs-map.md`, `html-player.html` and the three `-definition` files
that become agent files), so a file made from them has none. Why a
file keeps only that line, and what holds for a file made before the
rule, is in [Upgrades and migration](../about/upgrades-and-migration.md).

## Overview

| Name | What it is for | Created by | Where it lives |
|---|---|---|---|
| CLAUDE.local.md | the instance facts of one installation | `/setup` | `templates/CLAUDE.local.md` |
| project.md | the project file: slug, kind, language | `/new-project` | `templates/project.md` |
| gitattributes | the ways of merging by path | `/new-project` | `templates/gitattributes` |
| gitignore | what never enters a project's repository | `/new-project` | `templates/gitignore` |
| brief.md | the brief, first document of a chain | `/forge brief` | `templates/brief.md` |
| intent.md | the intent, trunk of the chain | `/forge intent` | `templates/intent.md` |
| thread.md | one matter set aside to be taken up later | `/thread` | `templates/thread.md` |
| assignment.md | the assignment to the recipients | `/forge assignment` | `templates/assignment.md` |
| brd.md | the business requirements document | `/forge brd` | `templates/brd.md` |
| user-stories.md | the user stories | `/forge user-stories` | `templates/user-stories.md` |
| solution-design.md | how the things wanted are realised | `/forge solution-design` | `templates/solution-design.md` |
| work.md | the specification of a work product | `/work` | `templates/work.md` |
| ledger.md | the shape of the ledger | the ledger script | `templates/ledger.md` |
| decisions.md | the record of the principal's decisions | `/new-project` | `templates/decisions.md` |
| history.md | the history companion of a versioned document | with the document it belongs to | `templates/history.md` |
| index.md | the index of a resource directory | `/new-project`, `/ingest`, `/research` | `templates/index.md` |
| index-bundle.md | the index of a source bundle | `/ingest` | `templates/index-bundle.md` |
| research.md | one research note | the research procedure | `templates/research.md` |
| research-plan.md | the head of a research bundle | the research procedure | `templates/research-plan.md` |
| recipe.md | the base recipe | `/recipe` (its own comment names none) | `templates/recipe.md` |
| recipe-readme.md | the README recipe | `/new-project` | `templates/recipe-readme.md` |
| recipe-release-notes.md | the release-notes recipe | `/new-project` | `templates/recipe-release-notes.md` |
| recipe-presentation.md | the presentation recipe | `/recipe presentation` | `templates/recipe-presentation.md` |
| recipe-screenplay.md | the screenplay recipe | `/recipe screenplay` | `templates/recipe-screenplay.md` |
| recipe-user-stories-export.md | the export recipe for the stories | `/recipe user-stories-export` | `templates/recipe-user-stories-export.md` |
| html-player.html | the player page of the videos | `scripts/md2video.py` | `templates/html-player.html` |
| docs-map.md | the documentation map | the planner agent of `/document` | `templates/docs-map.md` |
| artefact-definition.md | the definition of a kind of artefact | `/new-artefact` | `templates/artefact-definition.md` |
| critic-definition.md | a critic lens | `/new-reviewer critic` | `templates/critic-definition.md` |
| challenger-definition.md | a challenger persona | `/new-reviewer challenger` | `templates/challenger-definition.md` |
| check-definition.md | a check | `/new-reviewer check` | `templates/check-definition.md` |

## Entries

Each entry gives what the file is the skeleton of, the procedure that
creates from it as the owner of that procedure says, and the fields or
sections of the skeleton in one line. A skeleton named here is not
reproduced.

### CLAUDE.local.md

- **Skeleton of:** the private instance file at the engine root, which
  holds the facts of one installation.
- **Created by:** `/setup`, which copies it to the root and fills it
  by interview. The file is not kept in git.
- **Fields:** three lines, Principal (the role of whoever's thinking
  is forged; the principal), Conversation language, Author (the
  principal's short handle, signed on every record he decides).

### project.md

- **Skeleton of:** the project file of one project.
- **Created by:** `/new-project`, once, at the creation of the
  project.
- **Fields:** `project` (the slug), `kind` (`thought` or `library`)
  and `language` (ISO 639-1 code of the chain's artefacts).
- **A project without the file:** it has the shape from before the
  migration. The one remedy is `/migrate`. A command reports the
  shape as a fact, a check as one finding with that remedy, and
  nothing else of the new shape is raised against it.
- **Fixture flag:** a fixture project carries `fixture: true`.

### gitattributes

- **Skeleton of:** a project's `.gitattributes`, the ways of merging
  by path.
- **Created by:** `/new-project`, which copies it.
- **Holds:** line endings normalised (`* text=auto`); derived files
  merged as ours (`renders/**`, `docs/**`, `published/*.md`); the
  three root files `README.md`, `RELEASE-NOTES.md` and
  `CONTRIBUTING.md` anchored by a leading slash, since a bare name
  matches at every depth; the published `.pptx` and `.docx` files
  marked binary.

### gitignore

- **Skeleton of:** a project's `.gitignore`.
- **Created by:** `/new-project`, which copies it as it stands.
- **Holds:** the ledger (made at read time, never in git); the lock
  files of an open Office document; the noise of macOS, Linux and
  Windows.

### brief.md

- **Skeleton of:** the brief, the first document of a chain.
- **Created by:** `/forge brief`, at its first version.
- **Fields:** the header `project`, `title`, `author`, `version`,
  `status`. Only the header is fixed; the text below is free.

### intent.md

- **Skeleton of:** the intent, the trunk of the chain.
- **Created by:** `/forge intent`, at its first version.
- **Sections:** Essence, Positions, Facts, Rejected directions and an
  optional Candidate structure for the layer below. The header has
  `version`, `status`, `project`, `audience`.

### thread.md

- **Skeleton of:** a thread, one file per thread in `threads/`.
- **Created by:** `/thread`, at the birth of a thread.
- **Header:** `id`, `concerns` (an artefact or another document by
  path), `origin`, `owner`, `priority` (`high`, `medium`, `low`), an
  optional `blocks` and `status` (`open` or `closed`).
- **Body, three parts:** the opening paragraph (the matter in one
  sentence, what is known, what will close it, Claude's view marked as
  his, the opening date); one dated paragraph for each continuation;
  a dated paragraph that closes the thread and says how it ended.

### assignment.md

- **Skeleton of:** the assignment, the layer addressed to the
  recipients.
- **Created by:** `/forge assignment`, at its first version.
- **Sections:** Purpose & Context, Objective, Scope (in and out),
  Requirements in groups, Constraints, Assumptions, Deliverables,
  Open Questions, Success Criteria, Terms. The header has `audience`.
- **Open question:** a TBC item with `(owner: ...)`. The
  [Open questions](../about/open-questions.md) page gives how it is
  written, skeleton by skeleton.

### brd.md

- **Skeleton of:** the business requirements document.
- **Created by:** `/forge brd`, at its first version.
- **Header:** `parent` is the assignment (`20-assignment.md`) or the
  intent (`10-intent.md`). A BRD made from a source is a work product
  instead.
- **Sections:** Purpose & Context, Objective, Stakeholders, Scope,
  Dependencies, Assumptions, Use cases, Business requirements,
  Touched areas of the enterprise, Qualities, Transition, Phasing,
  Success criteria, Open questions, Terms, and a traceability
  appendix. The Qualities categories follow the public ISO/IEC 25010
  standard, and the practice of a regulated business.
- **Open question:** `(owner: <role> | unassigned; blocker: yes | no)`.

### user-stories.md

- **Skeleton of:** the user stories. See
  [The user stories](../about/the-user-stories.md) for the kind.
- **Created by:** `/forge user-stories`, at its first version.
- **Header:** `parent` is the BRD (`30-brd.md`) or the intent
  (`10-intent.md`, a small change on the principal's word). Stories
  made from a source are a work product instead.
- **Parts of a story:** a heading with the story's ID and function
  name, one free sentence, acceptance criteria as items, then Edge
  cases, Risks, Note, Questions and Reference. Groups are optional
  plain headings.
- **Open question:** `(owner: <who>; blocker: yes | no)`.

### solution-design.md

- **Skeleton of:** the solution design, how the things wanted are
  realised.
- **Created by:** `/forge solution-design`, at its first version.
- **Sections:** How the parts work together, Parts, Across the parts
  and Open. A part names what it realises, the choice made (against
  what, at what cost) and where it lives. The header has `audience`.
- **Open question:** `(owner: <who>; blocker: yes | no)` with a
  "Closed by" clause.

### work.md

- **Skeleton of:** the specification of a work product. See
  [The work product](../about/the-work-product.md) for the kind.
- **Created by:** `/work`.
- **Header:** `file` is the file the specification makes, under
  `work/`.
- **Sections:** Task, Inputs, Method, Assumptions, Open and Making.
  Making may carry the line `output: docs/articles/<name>.<ext>`,
  where the file is also to lie among the engine's articles. It is
  left out otherwise.
- **Open question:** `(owner: <who>)` with a "Closed by" clause.

### ledger.md

- **Skeleton of:** the ledger, the single source of truth for state,
  made at read time.
- **Created by:** the ledger script, `scripts/forge-ledger.py`. The
  ledger is not kept in git.
- **Sections:** a header with `project` and `updated`, then the
  tables Briefs, Documents, Renders, Published, Work, Sources,
  Dependencies, Research, Findings, Challenges, the list Waiting on
  principal and the Reports section. For each table its comment says
  which record or field every column is read from.

### decisions.md

- **Skeleton of:** a project's record of decisions, append-only.
- **Created by:** `/new-project`, with the slug filled and the sample
  record removed.
- **Record:** a heading with the decision in one line, then Decision,
  Reason, an optional Verdict line (one per finding or challenge the
  decision rules on: `<ID> rejected | parked until <what> |
  obsolete`) and Date.

### history.md

- **Skeleton of:** the history companion of a versioned document.
- **Created by:** the first write of the document it belongs to (at
  its first version, through `/forge <state>`), and by `/new-project`
  for the recipes it scaffolds. Records are appended through
  `scripts/forge-record.py`.
- **Fields:** a header with `project` and `document`. One line per
  record: date, version, author, subject, kind, reason, and where it
  applies Action and Was. The kinds are `created`, `changed`,
  `closed`, `removed`, `approved`.

### index.md

- **Skeleton of:** the index of `sources/` or of `research/`.
- **Created by:** `/new-project` makes it empty, with the header
  filled. `/ingest` writes the entries of `sources/` and `/research`
  those of `research/`.
- **Header:** `project` and `directory` (`sources` or `research`).
- **Source entry:** What, Origin, Date (with where the date came
  from), Form (`text`, `extract of <original>` or `binary`), Role,
  Use for.
- **Research entry:** Question, Answer in short, Consult when.

### index-bundle.md

- **Skeleton of:** the index of one bundle, `sources/<slug>/`.
- **Created by:** `/ingest`, where a bundle is registered.
- **Fields:** header `bundle`, `project`, `date`, `origin`; one
  paragraph saying what the bundle is and whether it arrived whole or
  grows; then one entry per file with the fields of the sources entry
  of `index.md`.

### research.md

- **Skeleton of:** one research note, one card on one engine.
- **Created by:** the research procedure (`.claude/skills/research/SKILL.md`,
  the agent's brief).
- **Sections:** In short, Question, Key findings, Unexpected, Not
  found, Options, Relevance to this project, Sources, Opened and not
  used, Search record. The header carries `date`, `project`, `topic`,
  `status`, `engine`, `model`, `usage`, `run` and `derived_from`.
- The note and plan are given in full in
  [Research note and bundle](research-bundle.md).

### research-plan.md

- **Skeleton of:** the head of a research bundle, `00-plan.md`.
- **Created by:** the research procedure.
- **Sections:** Summary, the confirmed Plan (Purpose, Perspectives,
  Assumptions, Left out, Cards, Agents, the second engine's review),
  Deviations from the plan, the Synthesis, Notes. The header carries
  `date`, `project`, `topic`, `status`, `engines` and `derived_from`.

### recipe.md

- **Skeleton of:** the base recipe, the file from which a render is
  made.
- **Created by:** its own comment names no procedure. The genre
  recipes below are created by `/new-project` or `/recipe`.
- **Header:** `project`, `purpose`, `audience`, `version`, and the
  optional `output` (overrides the default `renders/<recipe>.md`) and
  `languages` (the first primary, the rest its translations).
- **Sections:** Inputs, Instructions, an optional Format, and Template.
- **Format section:** `Format:` names one of `pptx`, `docx`, `video`,
  `html-player` or `png`. Then the plain file made by `/render`, and
  the published file made by `/publish` through a model, with its
  template and model.

### recipe-readme.md

- **Skeleton of:** the README recipe.
- **Created by:** `/new-project`, with the slug filled; a library gets
  it with library inputs.
- **Fields:** output `README.md`; sections Inputs, Instructions, an
  optional Pinned facts (not rendered) and Template.
- **Pinned facts (not rendered):** facts of the project that no file
  owns yet (prerequisites, how a tool is installed, the public home of
  the repository). The README does not print them. The documentation
  planner reads them as an owner.

### recipe-release-notes.md

- **Skeleton of:** the release-notes recipe.
- **Created by:** `/new-project`, with the slug filled.
- **Fields:** output `RELEASE-NOTES.md`; Inputs (the histories, the
  intent, the decisions, the previous edition), Instructions and a
  Template of one section per release with the groups Action required,
  Added, Changed, Removed, Fixed and Rejected.

### recipe-presentation.md

- **Skeleton of:** the presentation recipe, a slide-by-slide deck
  definition.
- **Created by:** `/recipe presentation`.
- **Fields:** Inputs, Instructions (with a per-slide format of title,
  on-slide text, an optional diagram and speaker notes), Format
  (`pptx`) and a Template slide table.

### recipe-screenplay.md

- **Skeleton of:** the screenplay recipe, from which
  `scripts/md2video.py` makes a video or the events of the player
  page.
- **Created by:** `/recipe screenplay`.
- **Fields:** header with `languages`; Inputs (session records
  registered as sources, the brief of the videos), Instructions (the
  beats, the quotes, the length), Format (`video` or `html-player`,
  never both) and a Template of title card, card, scenes and end card.

### recipe-user-stories-export.md

- **Skeleton of:** the export recipe for the stories. See
  [The user stories](../about/the-user-stories.md).
- **Created by:** `/recipe user-stories-export`.
- **Fields:** Inputs (`35-user-stories.md`), Instructions and a
  Template of the stories in an export form, with no line wrapped.

### html-player.html

- **Skeleton of:** the player page of the engine's videos.
- **Created by:** `scripts/md2video.py` writes the served page
  `docs/videos/index.html` from it. The served page is never edited:
  the skeleton is edited and the page written anew.
- **Fields:** two placeholders, one for the list of html-player files
  and one for a script tag per file.

### docs-map.md

- **Skeleton of:** the documentation map. The map's fields are in
  [Documentation map](documentation-map.md).
- **Created by:** the planner agent of `/document`.
- **Fields:** a header with `target` and `owner`; a Paths section;
  one section per section of the outline, each with one entry per
  page; Unowned; Did not fit.

### artefact-definition.md

- **Skeleton of:** the definition of a kind of artefact.
- **Created by:** `/new-artefact`, which makes the pair of the state
  file from this skeleton and the artefact's own template (which has
  no skeleton).
- **Fields:** a description line, then seven blocks: Target, Inputs,
  Aim, Partner, Map, Instruments, Course.

### critic-definition.md

- **Skeleton of:** a critic lens, the agent file
  `.claude/agents/critic-<lens>.md`.
- **Created by:** `/new-reviewer critic`.
- **Fields:** front-matter (`name`, `description`, `tools`, `model`,
  `skills`) and a Lens section of four parts: what you read, what to
  go after, categories, own report sections.

### challenger-definition.md

- **Skeleton of:** a challenger persona, the agent file
  `.claude/agents/challenger-<persona>.md`.
- **Created by:** `/new-reviewer challenger`.
- **Fields:** the same front-matter and a Lens section of two parts:
  who you are, what to go after.

### check-definition.md

- **Skeleton of:** a check, the agent file
  `.claude/agents/check-<name>.md`.
- **Created by:** `/new-reviewer check`.
- **Fields:** the same front-matter and a Lens section of three parts:
  what you read, what you verify, cost.

## See also

- [Open questions](../about/open-questions.md): how an open question is written, skeleton by skeleton.
- [What the forge is made of](../extend/what-it-is-made-of.md): where the templates sit in the whole.
- [Documentation map](documentation-map.md): the map's fields in full.
- [Research note and bundle](research-bundle.md): the research note and plan in full.
- [The work product](../about/the-work-product.md): the kind the work skeleton serves.
- [The user stories](../about/the-user-stories.md): the kind the stories' skeleton and the export skeleton serve.
- [Upgrades and migration](../about/upgrades-and-migration.md): why a file keeps only the line that names its template, and what holds for a file made before that rule.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
