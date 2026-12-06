---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: c61b50295f9cc778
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

This page lists the eight checks of the forge: what each verifies, what it reads, what it costs and when it fits. A check is an isolated subagent (a helper run by Claude that sees none of the conversation) that verifies conformance with the conventions. It is not a critic of the documents and not a challenger of the thinking. It is written for the principal (the person whose thinking is forged) who runs a check, and for the extender who adds one. Terms of the forge are in the [Glossary](glossary.md).

## The checks at a glance

| Name | What it is for | When it fits | Where it lives |
|---|---|---|---|
| `light` | A project's bookkeeping: front-matter, history companions, the ledger's reports, indexes, published companions, threads | A save | `.claude/agents/check-light.md` |
| `project` | A project's structure, IDs, language, immutables, recipes, renders and the shape of whole files | A release, beside `light` | `.claude/agents/check-project.md` |
| `engine` | The core against itself and against the forge intent | A release of the engine | `.claude/agents/check-engine.md` |
| `history` | The division between a document and its history | When a document is cleaned, never at a save or a release | `.claude/agents/check-history.md` |
| `boundary` | The division between an intent and its solution design | After a round on the intent or before a major, never at a save or a release | `.claude/agents/check-boundary.md` |
| `single-source-of-truth` | That every rule, procedure and file shape is written in one place | Before a major or after a round on the operating layer, not at every release | `.claude/agents/check-single-source-of-truth.md` |
| `brd` | The mechanics of a BRD | After a pass of `/forge brd` | `.claude/agents/check-brd.md` |
| `user-stories` | The mechanics of user stories | After a pass of `/forge user-stories` | `.claude/agents/check-user-stories.md` |

Which checks run on their own:

- A save runs `light` on every repository in scope, unless it is given `--quick`.
- A release runs `light` and `project` on a project. For the engine it runs `engine` on the engine root, and `light` and `project` on `projects/forge`.
- No other check runs inside a save or a release.

Every check except `light` takes the model of the session (`model: inherit` in its front-matter). `light` names its own model, `opus`. Every check has the tools Read, Glob and Grep.

## light

- **Description:** verifies a project's bookkeeping: front-matter and the history companions against the templates, the ledger script's own reports, the index entries, the published companions and the thread files against the directories and the rules. Fit for a save.
- **Model:** `opus`.
- **Reads:** one project, the path the task names; for the engine that is `projects/forge`. It is the check a save can afford: bookkeeping only.
- **Verifies:**
  - Front-matter and history. Every rule of Versioning & status in `CLAUDE.md`, for every versioned document and its companion: the placement of the history and the form of its log as `templates/history.md` gives it. A Version History table in a document or its companion is a finding. Whether a text belongs in the document or in its history is the `history` check's.
  - The ledger's own reports. Each line of the ledger's Reports section and each `unparsed:` line of its header is a finding, with the file it names. A project whose ledger header says `shape: before the migration` is reported as `templates/project.md` says.
  - Records and companions. Published companions agree with the files of `published/`. Every specification in `work/` has its history companion. A work file that cites an item by ID not named among its specification's Inputs is a finding. Every thread file carries the header of `templates/thread.md`, and a closed one is unchanged since its closing. A state word the templates do not know is a finding.
  - Dependencies. Every path in the Dependencies table exists on disk. A missing library is an advisory finding.
  - Resource indexes. `sources/00-INDEX.md` and `research/00-INDEX.md` exist and agree with their directories. A sources entry without its `Date` and `Form` fields is an immediate fix. It never judges what the entries say.
  - What a save added, against its template. Of a file made from a template it reads the newest of what the file holds: the header, the newest records of a history, the newest record of `decisions.md`. The whole file against its template is the `project` check's.
- **Cost:** the ledger's header and Reports, the front-matter of every document, the companions' newest records, the directory listings. Seconds, not minutes.

## project

- **Description:** verifies a project's structure, IDs, language, immutables, recipes and renders against the conventions.
- **Model:** `inherit`.
- **Reads:** one project, the path the task names, or, when the task names none, every project under `projects/` except `forge`, each reported on its own. The bookkeeping of a project is the `light` check's. The `project` check verifies everything else and runs beside `light` at a release.
- **Verifies:**
  - Kind. `project.md` declares `kind: thought | library` and `language`. `.gitattributes` exists. `threads/` exists in a thought project. A library needs no chain.
  - Structure. The files and folders of `.claude/reference/project-layout.md` exist. A layer below the intent that the project does not have is never a finding. Renders that carry provenance front-matter trace to a recipe. A file in `published/` that a companion claims traces to a recipe with a `## Format` section. Any other file in `renders/` or `published/` is the principal's own and never a finding. The README and release-notes recipes exist.
  - ID hygiene. Every rule of the ID scheme in `CLAUDE.md`, and the prefixes as `.claude/reference/id-prefixes.md` has them, in every document that carries IDs.
  - Language. Prime directive 6 of `CLAUDE.md`, for every artefact and record. A brief is exempt. A render is in the languages its recipe declares. A work product is in the language its specification says.
  - Immutables. The immutable documents of Versioning & status are not edited after creation. The `00-INDEX.md` catalogues are exempt.
  - Recipes and renders. Shape and freshness, never content: a genre skeleton extends `templates/recipe.md`, every declared input exists on disk, and a declared `output:` points inside the repository. The staleness of a render is never a finding.
  - Shape. A file made from a template names it in one line, `<!-- Shape: templates/<name>.md -->`. Every such file is read whole against that template: the header, the fixed parts and fields in their order, the words the template gives. Optional parts, a section left out because it was empty, a comment left from the skeleton, and closed threads, archives, researches and sources are never a finding of the shape.
- **Cost:** the project's files, read once; the conventions read from their owners.

## engine

- **Description:** verifies the core (`CLAUDE.md`, templates, skills, agents, scripts) against itself and against the forge intent: every position honoured, nothing withdrawn still advertised, every decision reflected.
- **Model:** `inherit`.
- **Reads:** the engine at the root the task names: `CLAUDE.md`, `.claude/reference/`, `templates/`, `.claude/skills/`, `.claude/agents/`, `scripts/`. It also reads the forge intent, `projects/forge/10-intent.md`, its threads in `projects/forge/threads/` and `projects/forge/decisions.md`. The forge project's own conformance is the `project` and `light` checks'. Whether a rule is stated in more than one place is the `single-source-of-truth` check's.
- **Verifies:**
  - Core internal consistency. The table of commands (`.claude/reference/commands.md`) agrees with the skills in `.claude/skills/*/SKILL.md`. Described agents agree with `.claude/agents/`. Every skill an agent names in its front-matter exists. Scripts on disk agree with the index of the scripts (`.claude/reference/scripts.md`). The README agrees with `CLAUDE.md` and the table of commands, never on currency. The templates agree with the conventions of Versioning & status and the ID scheme.
  - Core against the forge intent. Every position is honoured by the core documents. Nothing withdrawn or rejected is still advertised in the core. Decisions referenced from the intent exist in `decisions.md`, and every decision record is reflected in the intent where it applies.
  - Rename and removal sweep. The old names recorded in decision records, and terms the principal has dropped, appear only in historical records.
- **Cost:** the core files once, the intent's positions once. Minutes at most, so that a release can afford it every time.

## history

- **Description:** reads a document with its history and reports where the division between them does not hold, proposing each move in full. Fit when a document is cleaned, never at a save or a release.
- **Model:** `inherit`.
- **Reads:** one project, the path the task names (for the engine `projects/forge`), and in it every versioned document with its history and its archive, or the one document the task names.
- **Verifies:** the division between a document and its history, by Versioning & status in `CLAUDE.md` and the intent's definition (`.claude/skills/forge/states/intent.md`). The way to an item in the document is a finding. The other way, an item that can no longer be understood because what makes it hold stands only in the history, is a finding. Each finding proposes the move in full: the text that leaves, word for word, and the record it becomes. The form of the log is the `light` check's.
- **Cost:** whole documents with their histories. Minutes rather than seconds.

## boundary

- **Description:** reads an intent with its solution design and reports where the division between them does not hold, proposing each move in full. Fit after a round on the intent or before a major, never at a save or a release.
- **Model:** `inherit`.
- **Reads:** one project, the path the task names (for the engine `projects/forge`): its intent and its solution design whole, or the positions the task names, and of the files a design item names under `Where:` only what a finding needs. A project without a solution design is a fact, said in one line.
- **Verifies:** the division between the intent and the solution design, by the intent's definition (`.claude/skills/forge/states/intent.md`) and the design's (`.claude/skills/forge/states/solution-design.md`). A sentence in the intent that belongs to the solution is a finding. The other way, a design item that carries what is wanted or why where no position holds it is a finding, and so is a position that no longer says what is wanted because it stands only in the design. Each finding proposes the move in full: the position's new wording, the text that leaves word for word, where it goes, and the record the intent's history receives (`templates/history.md`). The way to an item, its dates, trials and measurements, is the `history` check's.
- **Cost:** the intent and the design whole, and the files the findings reach into. Minutes rather than seconds.

## single-source-of-truth

- **Description:** verifies that every rule, procedure and file shape is written in one place and cited everywhere else: no restatement across `CLAUDE.md`, skills, agents, templates and scripts, no direct operation where a mechanism exists. The honest sweep; expensive by design.
- **Model:** `inherit`.
- **Reads:** the whole operating layer of the engine: `CLAUDE.md`, every skill under `.claude/skills/` with its supporting files, every agent under `.claude/agents/`, every template under `templates/`, the help headers of `scripts/`. Always the whole, never a changed subset. Given a project instead, it reads that project's recipes, resource indexes, ledger comments and its own `CLAUDE.md`, if any, against the owners in the engine.
- **Verifies:**
  - One owner per rule. Every command, agent, contract and template describes only its own job. A procedure, rule set or file shape that another file owns is cited by path, never restated. A restatement is a finding, and the fix is a reference to the owner and the deletion of the copy.
  - Reviewer files carry only their own. Every lens, persona and check file names its kind's contract skill and carries only its front-matter and its Lens section.
  - No direct operation where a mechanism exists. No skill or agent performs directly what a script, command or agent exists for: git outside the scripts, a conversion outside `doc2md.py`, a render outside `/render`, a review outside the reviewer agents, a check outside the check agents.
- **Cost:** the whole layer, read and compared pairwise where the subjects overlap. Long by design. It says in the first line of its report how many files it read.

## brd

- **Description:** verifies a BRD's mechanics: every parent item carried, every cited ID existing, every item with a parent, the phasing present, every term defined, no link in an item. Fit after a pass of `/forge brd`.
- **Model:** `inherit`.
- **Reads:** one project's `30-brd.md`, the path the task names or the project's BRD when the task names a project, with its parent as the BRD's header declares it (`20-assignment.md` or `10-intent.md`). A BRD made from a source is a work product in `work/`, read when the task names it. A project without a BRD is not a finding. The bookkeeping of the file is the `light` check's, the ID scheme in general and the shape against the template the `project` check's. The rules it verifies against are `.claude/skills/forge/states/brd.md` and `templates/brd.md`.
- **Verifies:**
  - Traceability. Every in-scope item of the parent is carried by at least one BR or UC. Every parent cited by an item exists. The appendix table matches the items.
  - Every item has a parent. Every BR, NFR and UC has one, and where the parent is a source the place it cites is a turn of the right party.
  - The sections that may not be silent. Phasing is present and not empty, and every BR and UC stands in a phase or in the `not phased` row. Every area of the cited roster is in the Touched areas table. Every role the roster names as signing or reviewing is in the Stakeholders table or named as absent with a reason. No ASM answers what a TBC of the same BRD asks. Every NFR category kept has its value or its TBC. Every TBC has its owner and its mark of blocking.
  - Terms and links. Every capitalised term of an item is in the Terms table. No item depends on a link. No name of a person stands where the template asks for a role.
  - Skeleton residue. No template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file.
- **Cost:** the BRD and its parent, read once; the roster the BRD cites, read for its list of areas only.

## user-stories

- **Description:** verifies the mechanics of user stories: every parent item served or said not to be, every story with a Reference to an existing item, the fixed parts in their order and none left empty, questions as TBC items with an owner and their mark of blocking, risks with a mitigation or consequences, notes with a link and what lies behind it, no vague word in a criterion. Fit after a pass of `/forge user-stories`.
- **Model:** `inherit`.
- **Reads:** one project's `35-user-stories.md`, the path the task names or the project's stories when the task names a project, with its parent as the header declares it (`30-brd.md` or `10-intent.md`). Stories made from a source are a work product in `work/`, read when the task names them. A project without stories is not a finding. The bookkeeping of the file is the `light` check's, the ID scheme in general and the shape against the template the `project` check's. The rules it verifies against are `.claude/skills/forge/states/user-stories.md` and `templates/user-stories.md`.
- **Verifies:**
  - Coverage. Every in-scope item of the parent is cited in the Reference of at least one story, unless the stories or the parent say why not. Coverage is counted, never judged.
  - Reference. Every story has a Reference. Every ID it cites exists in the parent (or, for a DEP, in the BRD). A story citing only a POS has a parent `10-intent.md`.
  - Parts and wording. Every story has its parts, their order, labels and wording as the Story style of `.claude/skills/forge/states/user-stories.md` has them. For a vague word or a conditional in a criterion it reports the word and the place, never a value. No two stories carry one ID. Every question is a TBC item with its owner and its mark of blocking.
  - Skeleton residue. No template comment but the line that names the template, no `…`, no `<placeholder>`, no `NNNN` left in the file.
- **Cost:** the stories and their parent, read once.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [Add a check](../extend/add-a-check.md): adding a check.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
