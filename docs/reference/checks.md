---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 2291fc443002d019
inputs:
  - .claude/agents/check-light.md
  - .claude/agents/check-project.md
  - .claude/agents/check-engine.md
  - .claude/agents/check-history.md
  - .claude/agents/check-boundary.md
  - .claude/agents/check-single-source-of-truth.md
  - .claude/agents/check-brd.md
  - .claude/agents/check-user-stories.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
---

# Checks

This page lists the checks of the forge, the reviewers that verify conformance with the conventions, for the user who runs them and the extender who adds one. Each check is an isolated agent that reads files and reports findings. It is neither a critic of the documents nor a challenger of the thinking. How to run one is on [Check conformance](../use/check-conformance.md), how to add one on [Add a check](../extend/add-a-check.md), and the terms of the forge are in the [Glossary](glossary.md).

Every check reads with the tools Read, Glob and Grep and has the same preloaded contract skill, `check-contract`. The `model` field of the front-matter says which model it runs on: `inherit` means the model of the running session (the conversation Claude is in), and `opus` names a model of its own.

Which checks a save and a release run:

- A save runs `light` on every repository in scope, unless `--quick` is given. A save never waits on a finding the principal (the person whose thinking is forged) has not asked to fix.
- A release of a project runs `light` and `project` on it.
- A release of the engine runs `engine` on the engine root, and `light` and `project` on the forge's own project, `projects/forge`.
- The other checks run only when the principal asks for them.

## Overview

| Check | What it is for | When it fits | Model | Where it lives |
|---|---|---|---|---|
| `light` | A project's bookkeeping: front-matter, history companions, the ledger's reports, index entries, published companions, thread files | A save | `opus` | `.claude/agents/check-light.md` |
| `project` | A project's structure, IDs, language, immutables, recipes and renders | A release, beside `light` | `inherit` | `.claude/agents/check-project.md` |
| `engine` | The core (CLAUDE.md, templates, skills, agents, scripts) against itself and against the forge intent | A release of the engine | `inherit` | `.claude/agents/check-engine.md` |
| `history` | The division between a document and its history | When a document is cleaned, never at a save or a release | `inherit` | `.claude/agents/check-history.md` |
| `boundary` | The division between an intent and its solution design | After a round on the intent or before a major, never at a save or a release | `inherit` | `.claude/agents/check-boundary.md` |
| `single-source-of-truth` | That every rule, procedure and file shape is written in one place and cited everywhere else | Before a major or after a round on the operating layer, not at every release | `inherit` | `.claude/agents/check-single-source-of-truth.md` |
| `brd` | The mechanics of a BRD | After a pass of `/forge brd` | `inherit` | `.claude/agents/check-brd.md` |
| `user-stories` | The mechanics of user stories | After a pass of `/forge user-stories` | `inherit` | `.claude/agents/check-user-stories.md` |

## light

Description: verifies a project's bookkeeping: front-matter and the history companions against the templates, the ledger script's own reports, the index entries, the published companions and the thread files against the directories and the rules. Fit for a save.

Model: `opus`.

What it reads: one project, the path its task names; for the engine that is `projects/forge`. It is the check a save can afford: bookkeeping only. Everything else about a project is the `project` check's.

What it verifies:

- Front-matter and history, against Versioning & status in `CLAUDE.md`, for every versioned document and its companion: the placement of the history and the form of its log as `templates/history.md` gives it. A Version History table in the body of a document or in its companion is a finding. A companion written before the log keeps its table untouched and moves as it stands to `<file>.history.archive.md`, immutable from then on. Whether a text belongs in the document or in its history is the `history` check's.
- The ledger's own reports: each line of the Reports section and each `unparsed:` line of the ledger header (`templates/ledger.md`, Reports) is a finding, with the file it names. A project whose ledger header says `shape: before the migration` is reported as `templates/project.md` says.
- Records and companions:
  - A published companion `published/<recipe>.md` and the files of `published/` agree. A companion without its file is a finding. A file without a companion is the principal's own and is never one.
  - Every specification in `work/` has its history companion.
  - A work file that cites an item by ID (DEC, SOL, POS, TBC, THR) not named among its specification's Inputs is a finding.
  - Every thread file carries the header of `templates/thread.md`, and a closed one is unchanged since its closing.
  - A state word that a record or a Verdict carries and the templates do not know is a finding.
- Dependencies: every path in the Dependencies table exists on disk. A missing library is the advisory finding "library `<name>` not cloned alongside: `/import-project <its remote>`".
- Resource indexes: `sources/00-INDEX.md` and `research/00-INDEX.md` exist and agree with their directories. A file or bundle without an entry, an entry without a file, a bundle entry whose inner `00-INDEX.md` is missing, a file inside a bundle without an entry in the bundle's index and an entry there without a file are findings. A sources entry without its `Date` and `Form` fields (`templates/index.md`) is an immediate fix. A binary without an extract and an extract without its original are normal, and a binary listed in `sources/.gitignore` is not an unregistered file. It never judges what the entries say.
- What a save added, against its template: of a file made from a template, it reads the newest of what the file holds (the header, the newest records of a history, the newest record of `decisions.md`). The whole of a file against its template is the `project` check's.

Most of what it finds is pure bookkeeping, marked "immediate fix".

Cost: the ledger's header and Reports, the front-matter of every document, the companions' newest records and the directory listings. Seconds, not minutes.

## project

Description: verifies a project's structure, IDs, language, immutables, recipes and renders against the conventions.

Model: `inherit`.

What it reads: one project, the path its task names, or, when the task names none, every project under `projects/` except `forge`, each reported on its own. The bookkeeping of a project is the `light` check's, but for the shape of a whole file against its template. Run beside `light` at a release, it verifies everything else.

What it verifies:

0. Kind: the project file `project.md` declares `kind: thought | library` and `language` (`templates/project.md`). `.gitattributes` exists (`templates/gitattributes`). `threads/` exists in a thought project. A library needs no chain: its structure reduces to the library's file set (`.claude/reference/project-layout.md`) and ID hygiene does not apply. Its documents may be overwritten by their owner, which is not an immutability breach. `logo.png` is optional and its absence is never a finding.
1. Structure: the files and folders of `.claude/reference/project-layout.md` exist. A layer below the intent that the project does not have is not missing. `recipes/` and `renders/` are paired: every render with provenance front-matter traces to a recipe, every file in `published/` that a companion claims traces to a recipe with a `## Format` section, and a `.pptx` or `.docx` in `renders/` named after a render beside it traces to that render. Any other file in `renders/` or `published/` is the principal's own and never a finding. An older recipe still carrying `## Build instructions` is a finding fixed at its next iteration. The README and release-notes recipes of the project layout exist. A brief whose mining record says `mined` is cited somewhere in the intent.
2. ID hygiene: the ID scheme in `CLAUDE.md` and the prefixes of `.claude/reference/id-prefixes.md`, in every document that carries IDs.
3. Language: `CLAUDE.md`, prime directive 6, for every artefact and record. A brief is exempt. A render is in the languages its recipe declares (`templates/recipe.md`, `languages:`). The file of a work product is in the language its specification's `## Making` says (`.claude/skills/work/SKILL.md`).
4. Immutables: the immutable documents of `CLAUDE.md`, Versioning & status, are never edited after creation. It flags signs of after-the-fact editing that the ledger or the history companions reveal. The `00-INDEX.md` catalogues are exempt.
5. Recipes and renders, shape and freshness, never content: a genre skeleton `templates/recipe-<genre>.md` extends `templates/recipe.md`; every declared input exists on disk; the `output:` path, where declared, points inside the repository. The staleness of a render is never a finding.
6. Shape: a file made from a template is read whole against that template, the artefacts of the chain included: the header, the fixed parts and fields in their order, the words the template gives. A part the template gives as optional is never a finding. A closed thread, an archive, a research and a source are immutable and are not read for their shape.

Cost: the project's files read once, and the conventions read from their owners.

## engine

Description: verifies the core (CLAUDE.md, templates, skills, agents, scripts) against itself and against the forge intent: every position honoured, nothing withdrawn still advertised, every decision reflected.

Model: `inherit`.

What it reads: the engine, the root its task names (`CLAUDE.md`, `.claude/reference/`, `templates/`, `.claude/skills/`, `.claude/agents/`, `scripts/`), and the forge intent: `projects/forge/10-intent.md` with its threads, and `projects/forge/decisions.md`. The forge project's own conformance is the `project` and `light` checks' business. Whether a rule is stated in more than one place is the `single-source-of-truth` check's.

What it verifies:

1. Core internal consistency:
   - The table of commands (`.claude/reference/commands.md`) matches the skills in `.claude/skills/*/SKILL.md` (the reviewers' contracts excepted). Described agents match `.claude/agents/`. Every skill an agent names in its front-matter exists as `.claude/skills/<name>/SKILL.md`.
   - Scripts on disk match the index of the scripts (`.claude/reference/scripts.md`): every file in `scripts/` has its row there or stands among the modules, and nothing named there is missing on disk.
   - The README agrees with `CLAUDE.md` and the table of commands: same chain, same conventions, same command set, no contradictions. It never checks currency.
   - The `templates/` agree with the conventions of `CLAUDE.md`, Versioning & status and ID scheme, and with `.claude/reference/id-prefixes.md`: front-matter fields, the history companion, prefixes, numbering, statuses.
2. Core and forge intent: every position is honoured by the core documents; nothing withdrawn or rejected is still advertised in the core. Decisions referenced from the intent exist in `decisions.md`, and every decision record is reflected in the intent where it applies.
3. Rename and removal sweep: it searches for the old names recorded in decision records and for terms the principal has explicitly dropped. Only historical records (history companions, decisions, rejected items, reviews, challenges, research) may still contain them.

Cost: the core files once and the intent's positions once. Minutes at most, so that a release can afford it every time.

## history

Description: reads a document with its history and reports where the division between them does not hold, proposing each move in full. Fit when a document is cleaned, never at a save or a release.

Model: `inherit`.

What it reads: one project, the path its task names (for the engine `projects/forge`), and in it every versioned document with its history and its archive, or the one document its task names.

What it verifies: the division between a document and its history, by `CLAUDE.md`, Versioning & status, and the intent's definition (`.claude/skills/forge/states/intent.md`, Threads and files).

- In the document, the way to an item, as Versioning & status lists it, is a finding. The way to an item is the finding, never the detail of its design.
- The other way, an item that can no longer be understood because what makes it hold stands only in the history is a finding.
- Each finding proposes the move in full: the text that leaves, word for word, and the record it becomes.

The form of the log is the `light` check's.

Cost: whole documents with their histories. Minutes rather than seconds. Never composed into a save or a release.

## boundary

Description: reads an intent with its solution design and reports where the division between them does not hold, proposing each move in full. Fit after a round on the intent or before a major, never at a save or a release.

Model: `inherit`.

What it reads: one project, the path its task names (for the engine `projects/forge`): its intent and its solution design whole, or the positions its task names, and of the files a solution item names under `Where:` only what a finding needs. A project without a solution design is a fact, said in one line, and nothing more is read.

What it verifies: the division between the intent and the solution design, by the test the forge intent gives for it, by the intent's definition (`.claude/skills/forge/states/intent.md`, what an item says and where what realises it is named) and by the design's (`.claude/skills/forge/states/solution-design.md`, what a solution item carries).

- In the intent, a sentence that the test gives to the solution is a finding.
- The other way, a solution item that carries what is wanted or why where no position holds it is a finding, and so is a position that no longer says what is wanted because it stands only in the design.
- Each finding proposes the move in full: the position's new wording; the text that leaves, word for word; where it goes (the solution item named with the sentence it gains, or the place in the design where it already stands); and the record the intent's history receives (`templates/history.md`). A move that is a cut alone, its text already standing where it belongs, says so in its headline.

The way to an item, its dates, trials and measurements, is the `history` check's.

Cost: the intent and the design whole, and the files the findings reach into. Minutes rather than seconds. Never composed into a save or a release.

## single-source-of-truth

Description: verifies that every rule, procedure and file shape is written in one place and cited everywhere else: no restatement across `CLAUDE.md`, skills, agents, templates and scripts, no direct operation where a mechanism exists. The honest sweep; expensive by design: fit before a major or after a round on the operating layer, not at every release.

Model: `inherit`.

What it reads: the whole operating layer of the engine, always the whole and never a changed subset: `CLAUDE.md`, every skill under `.claude/skills/` (supporting files included), every agent under `.claude/agents/`, every template under `templates/` and the help headers of `scripts/`. Named a project instead, it reads that project's recipes, resource indexes, ledger comments and its own `CLAUDE.md`, if any, against the owners in the engine.

What it verifies: that one mechanism lives in one place.

- One owner per rule: every command, agent, contract and template describes only its own job. A procedure, rule set or file shape that another file owns is cited by path, never restated. A restatement, the same steps, rules or shape in two places in whatever wording, is a finding; the fix is a reference to the owner and the deletion of the copy. Where a shape has no owner at all, the finding proposes one.
- Reviewer files carry only their own: every lens, persona and check file (`.claude/agents/critic-*.md`, `challenger-*.md`, `check-*.md`) names its kind's contract skill and carries only its front-matter and its Lens section.
- No direct operation where a mechanism exists: no skill or agent performs directly what a script, command or agent exists for. Git outside the scripts in `scripts/`, a conversion outside `doc2md.py`, a render outside `/render`, a review outside the reviewer agents and a check outside the check agents are findings.

Cost: the whole layer, read and compared pairwise where the subjects overlap. Long by design. The first line of its report says how many files it read.

## brd

Description: verifies a BRD's mechanics: every parent item carried, every cited ID existing, every item with a parent, the phasing present, every term defined, no link in an item. Fit after a pass of `/forge brd`.

Model: `inherit`.

What it reads: one project's `30-brd.md`, the path its task names or the project's BRD when the task names a project, with its parent as the BRD's header declares it (`parent:` of `templates/brd.md`): `20-assignment.md` or `10-intent.md`. A BRD made from a source is a work product in `work/`, read when the task names it, its parent the source by path. A project without a BRD is not a finding. The bookkeeping of the file is the `light` check's. The ID scheme in general and the shape of the file against its template are the `project` check's.

What it verifies, against `.claude/skills/forge/states/brd.md` (Aim and Requirement style) and `templates/brd.md`:

1. Traceability: every in-scope item of the parent is carried by at least one BR or UC, unless an OOS, a DEP or a TBC of the BRD names it. Every parent cited by an item exists in the parent. The appendix table matches the items. Where the parent is a source, the citation is a path and a place; the path is verified and the place is read as a fact.
2. Every item has a parent: every BR, NFR and UC has its parent, and where the parent is a source the place it cites is a turn of the right party.
3. The sections that may not be silent:
   - Phasing is present and not empty, every item it carries exists, and every BR and UC stands in a phase or in the `not phased` row.
   - Every area of the roster the BRD cites is in the Touched areas table by the roster's own name, as found or not applicable with a reason.
   - Every role the roster names as signing or reviewing is in the Stakeholders table or named as absent with a reason.
   - No ASM answers what a TBC of the same BRD asks, every NFR category kept has its value or its TBC, and every TBC has its owner and its mark of blocking.
4. Terms and links: every capitalised term of an item is in the Terms table, no item depends on a link, and no name of a person stands where the template asks for a role.
5. Skeleton residue: no template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file. `owner: unassigned` is not residue.

Cost: the BRD and its parent read once, and the roster the BRD cites read for its list of areas only.

## user-stories

Description: verifies the mechanics of user stories: every parent item served or said not to be, every story with a Reference to an existing item, the fixed parts in their order and none left empty, questions as TBC items with an owner and their mark of blocking, risks with a mitigation or consequences, notes with a link and what lies behind it, no vague word in a criterion. Fit after a pass of `/forge user-stories`.

Model: `inherit`.

What it reads: one project's `35-user-stories.md`, the path its task names or the project's stories when the task names a project, with its parent as the header declares it (`parent:` of `templates/user-stories.md`): `30-brd.md` or `10-intent.md`. Stories made from a source are a work product in `work/`, read when the task names them, their parent the source by path. A project without stories is not a finding. The bookkeeping of the file is the `light` check's. The ID scheme in general and the shape of the file against its template are the `project` check's.

What it verifies, against `.claude/skills/forge/states/user-stories.md` (Aim and Story style) and `templates/user-stories.md`:

1. Coverage: every in-scope item of the parent (a BR, an NFR, a UC of the BRD; an in-scope POS of the intent) is cited in the Reference of at least one story. A parent item served by none is a finding unless the stories or the parent say why. Coverage is counted, never judged.
2. Reference: every story has a Reference, and every ID it cites exists in the parent (or, for a DEP, in the BRD). A story citing only a POS has a parent `10-intent.md`. Where the parent is a source, the citation is a path and a place.
3. Parts and wording: every story has its parts, their order, their labels and their wording as the Story style has them. For a vague word or a conditional in a criterion it reports the word and the place, never a value. No two stories carry one ID. Every question is a TBC item with its owner and its mark of blocking; a question written without an ID is a finding.
4. Skeleton residue: no template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file.

Cost: the stories and their parent, read once.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [Add a check](../extend/add-a-check.md): adding a check.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
