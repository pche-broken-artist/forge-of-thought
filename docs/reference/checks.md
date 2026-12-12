---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 8d59ce6893809ffc
inputs:
  - .claude/agents/check-light.md
  - .claude/agents/check-project.md
  - .claude/agents/check-engine.md
  - .claude/agents/check-history.md
  - .claude/agents/check-boundary.md
  - .claude/agents/check-single-source-of-truth.md
  - .claude/agents/check-brd.md
  - .claude/agents/check-user-stories.md
  - .claude/agents/check-sad.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
---

# Checks

This page lists the nine checks of the forge: what each one reads, what it verifies, what it costs and when it fits. A check is an isolated subagent (a helper Claude launches that sees none of the conversation) that verifies conformance with the conventions. It is not a critic of the documents and not a challenger of the thinking. The page is for the user who picks a check and for the extender who wants to see how the existing ones are written. Running a check is described in [Check conformance](../use/check-conformance.md), adding one in [Add a check](../extend/add-a-check.md), and the terms of the forge are in the [Glossary](glossary.md).

## Overview

| Name | What it is for | When it fits | Where it lives |
|---|---|---|---|
| `light` | Bookkeeping of a project: front-matter, history companions, the ledger's reports, indexes, published companions, thread files | A save | `.claude/agents/check-light.md` |
| `project` | Structure, IDs, language, immutables, recipes and renders of a project | Beside `light` at a release | `.claude/agents/check-project.md` |
| `engine` | The core against itself and against the forge intent | A release | `.claude/agents/check-engine.md` |
| `history` | The division between a document and its history | When a document is cleaned, never at a save or a release | `.claude/agents/check-history.md` |
| `boundary` | The division between an intent and its solution design | After a round on the intent or before a major, never at a save or a release | `.claude/agents/check-boundary.md` |
| `single-source-of-truth` | That every rule, procedure and file shape is written in one place | Before a major or after a round on the operating layer, not at every release | `.claude/agents/check-single-source-of-truth.md` |
| `brd` | The mechanics of a BRD | After a pass of `/forge brd` | `.claude/agents/check-brd.md` |
| `user-stories` | The mechanics of user stories | After a pass of `/forge user-stories` | `.claude/agents/check-user-stories.md` |
| `sad` | The mechanics of a SAD ([The SAD](../about/the-sad.md)) | After a pass of `/forge sad` | `.claude/agents/check-sad.md` |

Which checks a save and a release run:

- A save runs `light` on every repository in scope, unless `--quick` is given.
- A release of a project runs `light` and `project` on it.
- A release of the engine runs `engine` on the engine root, and `light` and `project` on the forge's own project.

The other checks run only when the principal (whoever's thinking is forged) asks for them.

## light

- **Description:** verifies a project's bookkeeping: front-matter and the history companions against the templates, the ledger script's own reports, the index entries, the published companions and the thread files against the directories and the rules. Fit for a save.
- **Model:** its own, `opus`.
- **Reads:** one project, the path the task names; for the engine that is `projects/forge`.
- **Verifies:**
  - Front-matter and history: every rule of Versioning & status in `CLAUDE.md`, for every versioned document and its companion, the placement of the history and the form of its log as `templates/history.md` gives it. A Version History table in a document or its companion is a finding, settled by moving it to the history archive of `.claude/reference/project-layout.md`, on the principal's word, project by project. Whether a text belongs in the document or its history is the `history` check's.
  - The ledger's own reports: each line of the Reports section and each `unparsed:` line of the ledger's header (`templates/ledger.md`) is a finding. A project whose ledger header says `shape: before the migration` is reported as `templates/project.md` says.
  - Records and companions: published companions and the files of `published/` agree; every specification in `work/` has its history companion; a work file that cites an item by ID not named among its specification's Inputs is a finding; every thread file carries the header of `templates/thread.md`, and a closed one is unchanged since its closing; a state word that the templates do not know is a finding.
  - Dependencies: every path in the Dependencies table exists on disk. A missing library is an advisory finding.
  - Resource indexes: `sources/00-INDEX.md` and `research/00-INDEX.md` exist and agree with their directories. A sources entry without its `Date` and `Form` fields is an immediate fix. The entries are never judged for what they say.
  - What a save added, against its template: of a file made from a template, it reads the newest of what the file holds (the header, the newest records of a history, the newest record of `decisions.md`). The whole of a file against its template is the `project` check's.
- **Cost:** the ledger's header and Reports, the front-matter of every document, the companions' newest records, the directory listings. Seconds, not minutes.
- **Note:** most of what it finds is pure bookkeeping and is marked "immediate fix".

## project

- **Description:** verifies a project's structure, IDs, language, immutables, recipes and renders against the conventions.
- **Model:** the session's (`inherit`).
- **Reads:** one project, the path the task names, or, when the task names none, every project under `projects/` except `forge`, each reported on its own. The bookkeeping that `light` covers is not read, except the shape of a whole file against its template.
- **Verifies:**
  - Kind: the project file `project.md` declares `kind: thought | library` and `language`; `.gitattributes` exists; `threads/` exists in a thought project. A library needs no chain, and its documents may be overwritten by their owner. The absence of `logo.png` is never a finding.
  - Structure: the files and folders of `.claude/reference/project-layout.md` exist. A layer below the intent that the project does not have is never a finding. Recipes and renders are paired, and published files that a companion claims trace to a recipe that has a `## Format` section. The README and release-notes recipes exist. A brief whose mining record says `mined` is cited somewhere in the intent.
  - ID hygiene: the ID scheme in `CLAUDE.md`, and the prefixes of `.claude/reference/id-prefixes.md`, in every document that carries IDs.
  - Language: prime directive 6 of `CLAUDE.md`, for every artefact and record. A brief is exempt; a render is in the languages its recipe declares; a work product is in the language its specification says.
  - Immutables: the immutable documents are never edited after creation, and signs of editing that the ledger or the history companions reveal are flagged. The `00-INDEX.md` catalogues are exempt.
  - Recipes and renders: shape and freshness, never content. Every declared input exists, and an `output:` path points inside the repository. The staleness of a render is never a finding.
  - Shape: every file made from a template is read whole against it (the header, the fixed parts and fields in their order, the words the template gives). Optional parts, sections left out because they were empty, and comments left from a skeleton are never a finding. A closed thread, an archive, a research file and a source are not read for their shape.
- **Cost:** the project's files, read once; the conventions read from their owners.

## engine

- **Description:** verifies the core (`CLAUDE.md`, templates, skills, agents, scripts) against itself and against the forge intent: every position honoured, nothing withdrawn still advertised, every decision reflected.
- **Model:** the session's (`inherit`).
- **Reads:** the engine root the task names (`CLAUDE.md`, `.claude/reference/`, `templates/`, `.claude/skills/`, `.claude/agents/`, `scripts/`) and the forge intent, `projects/forge/10-intent.md`, with its threads and `projects/forge/decisions.md`. The forge project's own conformance is the `project` and `light` checks'; whether a rule is stated in more than one place is the `single-source-of-truth` check's.
- **Verifies:**
  - Core internal consistency: the table of commands (`.claude/reference/commands.md`) against the skills on disk; described agents against `.claude/agents/`; every skill an agent names in its front-matter exists; scripts on disk against the index of scripts (`.claude/reference/scripts.md`); the README against `CLAUDE.md` and the table of commands (never currency); the templates against the conventions of `CLAUDE.md` and `.claude/reference/id-prefixes.md`.
  - Core against the forge intent: every position is honoured by the core documents; nothing withdrawn or rejected is still advertised in the core; decisions referenced from the intent exist in `decisions.md`, and every decision record is reflected in the intent where it applies.
  - Rename and removal sweep: a search for the old names recorded in decision records and for terms the principal has dropped. Only historical records may still contain them.
- **Cost:** the core files once, the intent's positions once. Minutes at most, so that a release can afford it every time.

## history

- **Description:** reads a document with its history and reports where the division between them does not hold, proposing each move in full. Fit when a document is cleaned, never at a save or a release.
- **Model:** the session's (`inherit`).
- **Reads:** one project, the path the task names (for the engine `projects/forge`), and in it every versioned document with its history and its archive, or the one document the task names.
- **Verifies:** the division between a document and its history, by Versioning & status in `CLAUDE.md` and by the intent's definition (`.claude/skills/forge/states/intent.md`, Threads and files). The way to an item standing in the document is a finding; so is an item that can no longer be understood because what makes it hold stands only in the history. Each finding proposes the move in full: the text that leaves, word for word, and the record it becomes. The form of the log is the `light` check's.
- **Cost:** whole documents with their histories. Minutes rather than seconds. Never composed into a save or a release.

## boundary

- **Description:** reads an intent with its solution design and reports where the division between them does not hold, proposing each move in full. Fit after a round on the intent or before a major, never at a save or a release.
- **Model:** the session's (`inherit`).
- **Reads:** one project, the path the task names (for the engine `projects/forge`): its intent and its solution design whole, or the positions the task names, and of the files a solution item names under `Where:` only what a finding needs. A project without a solution design is a fact, said in one line, and nothing more is read.
- **Verifies:** the division between the intent and the solution design, by the intent's definition (`.claude/skills/forge/states/intent.md`) and the design's (`.claude/skills/forge/states/solution-design.md`). In the intent, a sentence that belongs to the solution is a finding. The other way, a solution item that carries what is wanted or why where no position holds it is a finding, and so is a position that no longer says what is wanted because it stands only in the design. Each finding proposes the move in full: the position's new wording, the text that leaves word for word, where it goes, and the record the intent's history receives (`templates/history.md`). The way to an item, its dates, trials and measurements, is the `history` check's.
- **Cost:** the intent and the design whole, and the files the findings reach into. Minutes rather than seconds. Never composed into a save or a release.

## single-source-of-truth

- **Description:** verifies that every rule, procedure and file shape is written in one place and cited everywhere else: no restatement across `CLAUDE.md`, skills, agents, templates and scripts, no direct operation where a mechanism exists. The honest sweep; expensive by design, fit before a major or after a round on the operating layer, not at every release.
- **Model:** the session's (`inherit`).
- **Reads:** the whole operating layer of the engine: `CLAUDE.md`, every skill under `.claude/skills/` (supporting files included), every agent under `.claude/agents/`, every template under `templates/`, the help headers of `scripts/`. Always the whole, never a changed subset. Given a project instead, it reads that project's recipes, resource indexes, ledger comments and its own `CLAUDE.md`, if any, against the owners in the engine.
- **Verifies:**
  - One owner per rule: every command, agent, contract and template describes only its own job. A procedure, rule set or file shape that another file owns is cited by path, never restated. A restatement is a finding, and the fix is a reference to the owner and the deletion of the copy. Where a shape has no owner, the finding proposes one.
  - Reviewer files carry only their own: every lens, persona and check file names its kind's contract skill and carries only its front-matter and its Lens section.
  - No direct operation where a mechanism exists: no skill or agent performs directly what a script, command or agent exists for (git outside the scripts, a conversion outside `doc2md.py`, a render outside `/render`, a review outside the reviewer agents, a check outside the check agents).
- **Cost:** the whole layer, read and compared pairwise where the subjects overlap. Long by design; the report's first line says how many files it read.

## brd

- **Description:** verifies a BRD's mechanics: every parent item carried, every cited ID existing, every item with a parent, the phasing present, every term defined, no link in an item. Fit after a pass of `/forge brd`.
- **Model:** the session's (`inherit`).
- **Reads:** one project's `30-brd.md` (the path the task names, or the project's BRD when the task names a project) with its parent as the BRD's header declares it: `20-assignment.md` or `10-intent.md`. A BRD made from a source is a work product in `work/`, read when the task names it. A project without a BRD is not a finding. The bookkeeping, the ID scheme in general and the shape against the template belong to `light` and `project`.
- **Verifies,** against `.claude/skills/forge/states/brd.md` (its Aim and its Requirement style) and `templates/brd.md`:
  - Traceability: every in-scope item of the parent is carried by at least one business requirement or use case, unless an out-of-scope, dependency or open-question item names it; every parent cited by an item exists; the appendix table matches the items.
  - Every item has a parent: every requirement, non-functional requirement and use case has one, and where the parent is a source, the place cited is a turn of the right party.
  - The sections that may not be silent: Phasing is present and not empty, and every item stands in a phase or in the `not phased` row; every area of the roster the BRD cites is in the Touched areas table; every role the roster names as signing or reviewing is in the Stakeholders table or named as absent with a reason; no assumption answers what an open question of the same BRD asks; every kept non-functional category has its value or an open question; every open question has its owner and its mark of blocking.
  - Terms and links: every capitalised term of an item is in the Terms table; no item depends on a link; no name of a person stands where the template asks for a role.
  - Skeleton residue: no template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file.
- **Cost:** the BRD and its parent, read once; the roster the BRD cites, read for its list of areas only.

## user-stories

- **Description:** verifies the mechanics of user stories: every parent item served or said not to be, every story with a Reference to an existing item, the fixed parts in their order and none left empty, questions as open-question items with an owner and their mark of blocking, risks with a mitigation or consequences, notes with a link and what lies behind it, no vague word in a criterion. Fit after a pass of `/forge user-stories`.
- **Model:** the session's (`inherit`).
- **Reads:** one project's `35-user-stories.md` (the path the task names, or the project's stories when the task names a project) with its parent as the header declares it: `30-brd.md` or `10-intent.md`. Stories made from a source are a work product in `work/`, read when the task names them. A project without stories is not a finding.
- **Verifies,** against `.claude/skills/forge/states/user-stories.md` (its Aim and its Story style) and `templates/user-stories.md`:
  - Coverage: every in-scope item of the parent is cited in the Reference of at least one story, unless the stories or the parent say why not. Coverage is counted, never judged.
  - Reference: every story has a Reference; every ID it cites exists in the parent (or, for a dependency, in the BRD); a story citing only an intent position has a parent `10-intent.md`.
  - Parts and wording: every story has its parts, their order, labels and wording as the Story style has them. For a vague word or a conditional in a criterion it reports the word and the place, never a value. No two stories carry one ID. Every question is an open-question item with its owner and its mark of blocking.
  - Skeleton residue: no template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file.
- **Cost:** the stories and their parent, read once.

## sad

- **Description:** verifies a SAD's mechanics: every element in its shape with one category, every interface with its provider and users among the building blocks, every cited ID existing, decisions citing only decisions, replacements named both ways, every open question with an owner. Fit after a pass of `/forge sad`.
- **Model:** the session's (`inherit`).
- **Reads:** one project's `50-sad.md` (the path the task names, or the project's SAD when the task names a project) and, for their IDs only, the layers it cites: its parent and everything above it, and the solution design where the project has one. A project without a SAD is not a finding. The bookkeeping and the ID scheme in general belong to `light` and `project`.
- **Verifies,** against `.claude/skills/forge/states/sad.md` (The shape of an element) and `templates/sad.md`:
  - The shape of an element: every building block and interface carries the fields of the definition, in its order and with its words. A missing `Owner:` or `Model:` is a fact, not a finding.
  - The ends of an interface: the `Provider:` and every one of the `Users:` is a building block of the same SAD.
  - Citations: every ID in a `Held by:`, in Decisions, in Open and in the prose exists in the layer it belongs to and is not removed there. `Held by: carried here` is a fact, not a finding.
  - Decisions: every line cites only items of the kinds the definition counts as decisions and bears only on elements of the same SAD.
  - Replacement: an element whose `Effect:` names a replacement is named back by the other.
  - Open: every open question of the SAD is in the shape the definition gives it.
  - Principles: every line of the Principles section is in the shape of `templates/sad.md`, and what it cites exists.
  - Skeleton residue: no template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file.
- **Cost:** the SAD, read once; the layers it cites, searched for the IDs it names.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [The SAD](../about/the-sad.md): the SAD, the target of the `sad` check.
- [Add a check](../extend/add-a-check.md): adding a check.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
