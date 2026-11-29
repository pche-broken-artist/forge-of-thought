---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 1d8ce2b8d699dda4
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

This page lists the checks of the forge: the eight reviewers that verify
mechanical conformance with the conventions, for the user who runs one
and the extender who adds one. A check is a subagent (an isolated
Claude run that sees none of the conversation); it is neither a critic
of the documents nor a challenger of the thinking. Its files are
`.claude/agents/check-<name>.md`. How to run one is described in
[Check conformance](../use/check-conformance.md), how to add one in
[Add a check](../extend/add-a-check.md), and the terms of the forge in
the [Glossary](glossary.md).

A save runs `light` on every repository in scope, unless it is given
`--quick`. A release runs `light` and `project` on a project. On the
engine it runs `engine` on the engine root, and `light` and `project`
on the forge's own project. No other check runs at a save or a release.

The model of a check is the one its front-matter names. `inherit` means
the model of the current session.

## Overview

| Check | What it is for | When it fits | Where it lives |
|---|---|---|---|
| `light` | A project's bookkeeping: front-matter, history companions, ledger reports, index entries, published companions, thread files | A save | `.claude/agents/check-light.md` |
| `project` | A project's structure, IDs, language, immutables, recipes and renders | A release, beside `light` | `.claude/agents/check-project.md` |
| `engine` | The core against itself and against the forge intent | A release of the engine | `.claude/agents/check-engine.md` |
| `history` | The division between a document and its history | When a document is cleaned; never at a save or a release | `.claude/agents/check-history.md` |
| `boundary` | The division between an intent and its solution design | After a round on the intent or before a major; never at a save or a release | `.claude/agents/check-boundary.md` |
| `single-source-of-truth` | That every rule, procedure and file shape is written in one place | Before a major or after a round on the operating layer | `.claude/agents/check-single-source-of-truth.md` |
| `brd` | The mechanics of a BRD | After a pass of `/forge brd` | `.claude/agents/check-brd.md` |
| `user-stories` | The mechanics of user stories | After a pass of `/forge user-stories` | `.claude/agents/check-user-stories.md` |

## light

- Model: `opus`
- Description: verifies a project's bookkeeping: front-matter and the
  history companions against the templates, the ledger script's own
  reports, the index entries, the published companions and the thread
  files against the directories and the rules. Fit for a save.
- Reads: one project, the path the task names; for the engine that is
  `projects/forge`.
- Verifies:
  - Front-matter and history, against Versioning & status in
    `CLAUDE.md`, for every versioned document and its companion: the
    placement of the history and the form of its log as
    `templates/history.md` gives it. A Version History table in the
    body or in a companion is a finding, settled by moving the table
    to `<file>.history.archive.md` on the principal's word. Whether a
    text belongs in the document or in its history belongs to the
    `history` check.
  - The ledger's own reports: each line of its Reports section and each
    `unparsed:` line of its header is a finding, with the file it
    names (`templates/ledger.md`). A ledger whose header says `shape:
    before the migration` is reported as `templates/project.md` says.
  - Records and companions: published companions and the files of
    `published/` agree; every specification in `work/` has its history
    companion; a work file that cites an item by ID not named among its
    specification's Inputs is a finding; every thread file carries the
    header of `templates/thread.md`, and a closed one is unchanged since
    its closing; a state word the templates do not know is a finding.
  - Dependencies: every path in the Dependencies table exists on disk.
    A missing library is reported as advisory.
  - Resource indexes: `sources/00-INDEX.md` and `research/00-INDEX.md`
    exist and agree with their directories, in both directions, for
    files and for bundles. A sources entry without its `Date` and
    `Form` fields is an immediate fix. What the entries say is never
    judged.
  - What a save added, against its template: of a file made from a
    template, the newest of what it holds (the header, the newest
    records of a history, the newest record of `decisions.md`). The
    whole of a file against its template belongs to the `project`
    check.
- Cost: the ledger's header and Reports, the front-matter of every
  document, the newest records of the companions and the directory
  listings; seconds, not minutes.

## project

- Model: `inherit`
- Description: verifies a project's structure, IDs, language,
  immutables, recipes and renders against the conventions.
- Reads: one project, the path the task names, or, when the task names
  none, every project under `projects/` except `forge`, each reported
  on its own.
- Verifies:
  - Kind: `project.md` declares `kind: thought | library` and
    `language`; `.gitattributes` exists; a thought project has
    `threads/`. A library needs no chain. `logo.png` is optional and
    its absence is never a finding.
  - Structure: the files and folders of the repository layout in
    `CLAUDE.md` exist; a layer below the intent that the project does
    not have is not missing. Every render with provenance front-matter
    traces to a recipe; every file of `published/` that a companion
    claims traces to a recipe with a `## Format` section. Any other
    file in `renders/` or `published/` is the principal's own. The
    README and release-notes recipes exist.
  - ID hygiene: the ID scheme in `CLAUDE.md` and the prefixes of
    `.claude/reference/id-prefixes.md`, in every document that carries
    IDs.
  - Language: prime directive 6 of `CLAUDE.md`, for every artefact and
    record; a brief is exempt, a render follows the languages its recipe
    declares, a work file follows its specification.
  - Immutables: the immutable documents of `CLAUDE.md`, Versioning &
    status, are not edited after creation. The `00-INDEX.md` catalogues
    are exempt.
  - Recipes and renders: shape and freshness, never content. Every
    declared input exists and an `output:` path points inside the
    repository. The staleness of a render is never a finding.
  - Shape: a file made from a template is read whole against it (the
    header, the fixed parts in their order, the words the template
    gives). Optional parts and sections left out because empty are not
    findings. A closed thread, an archive, a research and a source are
    not read for their shape.
- Cost: the project's files, read once; the conventions read from their
  owners.

## engine

- Model: `inherit`
- Description: verifies the core (`CLAUDE.md`, templates, skills,
  agents, scripts) against itself and against the forge intent: every
  position honoured, nothing withdrawn still advertised, every decision
  reflected.
- Reads: the engine root the task names (`CLAUDE.md`,
  `.claude/reference/`, `templates/`, `.claude/skills/`,
  `.claude/agents/`, `scripts/`) and the forge intent with its threads
  and decisions. Whether a rule is stated in more than one place
  belongs to the `single-source-of-truth` check.
- Verifies:
  - Core internal consistency: the table of commands against the skills
    on disk; the agents described against `.claude/agents/`; every
    skill an agent names in its front-matter exists; the scripts on
    disk against the layout of the engine, in both directions; the
    README against `CLAUDE.md` and the table of commands (consistency,
    never currency); the templates against the conventions.
  - Core against the forge intent: every position is honoured by the
    core; nothing withdrawn or rejected is still advertised; decisions
    referenced from the intent exist and every decision record is
    reflected where it applies.
  - Rename and removal sweep: old names recorded in decisions and terms
    the principal dropped appear only in historical records.
- Cost: the core files once and the intent's positions once; minutes at
  most.

## history

- Model: `inherit`
- Description: reads a document with its history and reports where the
  division between them does not hold, proposing each move in full. Fit
  when a document is cleaned, never at a save or a release.
- Reads: one project, the path the task names, and in it every
  versioned document with its history and its archive, or the one
  document the task names.
- Verifies: the division between a document and its history, by
  Versioning & status in `CLAUDE.md` and by the intent's definition
  (`.claude/skills/forge/states/intent.md`, Threads and files). The way
  to an item, as Versioning & status lists it, standing in the document
  is a finding. The other way, an item that can no longer be understood
  because what makes it hold stands only in the history, is a finding.
  Each finding proposes the move in full: the text that leaves, word
  for word, and the record it becomes. The form of the log belongs to
  the `light` check.
- Cost: whole documents with their histories; minutes rather than
  seconds.

## boundary

- Model: `inherit`
- Description: reads an intent with its solution design and reports
  where the division between them does not hold, proposing each move in
  full. Fit after a round on the intent or before a major, never at a
  save or a release.
- Reads: one project, the path the task names: its intent and its
  solution design whole, or the positions the task names, and of the
  files a design item names under `Where:` only what a finding needs. A
  project without a solution design is stated in one line and nothing
  more is read.
- Verifies: the division between the intent and the solution design, by
  the test the forge intent gives, by the intent's definition
  (`.claude/skills/forge/states/intent.md`) and by the design's
  (`.claude/skills/forge/states/solution-design.md`). A sentence in the
  intent that the test gives to the design is a finding. The other way,
  a design item that carries what is wanted or why where no position
  holds it is a finding, and so is a position that no longer says what
  is wanted because it stands only in the design. Each finding proposes
  the move in full: the position's new wording, the text that leaves
  word for word, where it goes, and the record the intent's history
  receives. The way to an item (dates, trials, measurements) belongs to
  the `history` check.
- Cost: the intent and the design whole, and the files the findings
  reach into; minutes rather than seconds.

## single-source-of-truth

- Model: `inherit`
- Description: verifies that every rule, procedure and file shape is
  written in one place and cited everywhere else: no restatement across
  `CLAUDE.md`, skills, agents, templates and scripts, no direct
  operation where a mechanism exists. The honest sweep; expensive by
  design. Fit before a major or after a round on the operating layer,
  not at every release.
- Reads: the whole operating layer of the engine (`CLAUDE.md`, every
  skill with its supporting files, every agent, every template, the help
  headers of `scripts/`), always the whole, never a changed subset.
  Named a project instead, it reads that project's recipes, resource
  indexes, ledger comments and its own `CLAUDE.md`, if any, against the
  owners in the engine.
- Verifies:
  - One owner per rule: a command, agent, contract or template
    describes only its own job; a procedure, rule set or file shape that
    another file owns is cited by path, never restated. Where a shape
    has no owner, the finding proposes one.
  - Reviewer files carry only their own: every lens, persona and check
    file names its kind's contract skill and carries only its
    front-matter and its Lens section.
  - No direct operation where a mechanism exists: git outside the
    scripts, a conversion outside `doc2md.py`, a render outside
    `/render`, a review outside the reviewer agents, a check outside the
    check agents.
- Cost: the whole layer, read and compared pairwise where the subjects
  overlap; long by design. The first line of its report says how many
  files it read.

## brd

- Model: `inherit`
- Description: verifies a BRD's mechanics: every parent item carried,
  every cited ID existing, every item with a parent, the phasing
  present, every term defined, no link in an item. Fit after a pass of
  `/forge brd`.
- Reads: one project's `30-brd.md` (the path the task names, or the
  project's BRD) with its parent as the BRD's header declares it
  (`20-assignment.md` or `10-intent.md`); a BRD made from a source is a
  work product in `work/`, its parent the source by path. A project
  without a BRD is not a finding. The bookkeeping of the file belongs
  to `light`, the ID scheme and the shape against the template to
  `project`.
- Verifies against `.claude/skills/forge/states/brd.md` (Aim,
  Requirement style) and `templates/brd.md`:
  - Traceability: every in-scope parent item is carried by a BR or a UC
    unless an OOS, a DEP or a TBC names it; every parent an item cites
    exists; the appendix table matches the items.
  - Every item has a parent: every BR, NFR and UC; where the parent is
    a source, the place cited is a turn of the right party.
  - Sections that may not be silent: Phasing is present and not empty,
    every BR and UC stands in a phase or in the `not phased` row; every
    area of the cited roster is in the Touched areas table; every role
    the roster names as signing or reviewing is in the Stakeholders
    table or named as absent with a reason; no ASM answers what a TBC
    of the same BRD asks; every NFR category kept has its value or its
    TBC; every TBC has its owner and its mark of blocking.
  - Terms and links: every capitalised term of an item is in the Terms
    table; no item depends on a link; no name of a person stands where
    the template asks for a role.
  - Skeleton residue: no template comment but the line that names the
    template, no `…`, no `<placeholder>`, no `NNNN`; `owner: unassigned`
    is not residue.
- Cost: the BRD and its parent, read once; the roster the BRD cites,
  read for its list of areas only.

## user-stories

- Model: `inherit`
- Description: verifies the mechanics of user stories: every parent item
  served or said not to be, every story with a Reference to an existing
  item, the fixed parts in their order and none left empty, questions as
  TBC items with an owner and their mark of blocking, risks with a
  mitigation or consequences, notes with a link and what lies behind it,
  no vague word in a criterion. Fit after a pass of
  `/forge user-stories`.
- Reads: one project's `35-user-stories.md` (the path the task names, or
  the project's stories) with its parent as the header declares it
  (`30-brd.md` or `10-intent.md`); stories made from a source are a work
  product in `work/`, their parent the source by path. A project without
  stories is not a finding. The bookkeeping of the file belongs to
  `light`, the ID scheme and the shape against the template to
  `project`.
- Verifies against `.claude/skills/forge/states/user-stories.md` (Aim,
  Story style) and `templates/user-stories.md`:
  - Coverage: every in-scope parent item is cited in the Reference of at
    least one story, unless the stories or the parent say why not.
    Coverage is counted, never judged.
  - Reference: every story has one; every ID it cites exists in the
    parent (or, for a DEP, in the BRD); a story citing only a POS has a
    parent `10-intent.md`.
  - Parts and wording: every story has its parts, their order, their
    labels and their wording as the Story style has them; a vague word
    or a conditional in a criterion is reported with the word and the
    place, never a value; no two stories carry one ID; every question is
    a TBC item with its owner and its mark of blocking.
  - Skeleton residue: no template comment but the line that names the
    template, no `…`, no `<placeholder>`, no `NNNN`.
- Cost: the stories and their parent, read once.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [Add a check](../extend/add-a-check.md): adding a check.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
