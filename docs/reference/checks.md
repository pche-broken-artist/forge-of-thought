---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 4b59e9f315df3fe9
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

This page lists the checks of the forge, the agents that verify
whether a project or the engine conforms to the conventions. It is
for the user who picks a check to run and for the extender who
reads how a check is cut. A term it uses is explained in the
[Glossary](glossary.md). The principal is the person whose thinking
is forged; the ledger is the file that records a project's state,
made when it is read.

Every check is advisory. It is not a critic of the documents and not
a challenger of the thinking. To run one, see
[Check conformance](../use/check-conformance.md). To add one, see
[Add a check](../extend/add-a-check.md).

## Overview

| Name | What it is for | When it fits | Where it lives |
|---|---|---|---|
| `light` | A project's bookkeeping | A save | `.claude/agents/check-light.md` |
| `project` | A project's structure, IDs, language, immutables, recipes and renders | Beside `light` at a release | `.claude/agents/check-project.md` |
| `engine` | The core against itself and against the forge intent | A release | `.claude/agents/check-engine.md` |
| `history` | The division between a document and its history | When a document is cleaned, never at a save or a release | `.claude/agents/check-history.md` |
| `boundary` | The division between an intent and its solution design | After a round on the intent or before a major, never at a save or a release | `.claude/agents/check-boundary.md` |
| `single-source-of-truth` | That every rule, procedure and file shape is written in one place | Before a major or after a round on the operating layer, not at every release | `.claude/agents/check-single-source-of-truth.md` |
| `brd` | The mechanics of a BRD | After a pass of `/forge brd` | `.claude/agents/check-brd.md` |
| `user-stories` | The mechanics of user stories | After a pass of `/forge user-stories` | `.claude/agents/check-user-stories.md` |

## Which checks a save and a release run

A save runs `light` on every repository in scope, unless `--quick`
leaves it out. A release runs `light` and `project` on a project. On
the engine it runs `engine` on the engine root, and `light` and
`project` on `projects/forge`, the forge's own project. No other
check is run by either.

## light

Model: `opus`.

Description: verifies a project's bookkeeping: front-matter and the
history companions against the templates, the ledger script's own
reports, the index entries, the published companions and the thread
files against the directories and the rules. Fit for a save.

What it reads: one project, the path the task names; for the engine
that is `projects/forge`. It is the check a save can afford:
bookkeeping only, so that what lies in git between releases is
consistent with itself. Everything else about a project belongs to
`project`.

What it verifies:

- Front-matter and history, against Versioning & status in
  `CLAUDE.md`, for every versioned document and its companion: the
  placement of the history and the form of its log as
  `templates/history.md` gives it. A Version History table, in the
  body of a document or in its companion, is a finding. A companion
  written before the log keeps its table untouched and moves as it
  stands to `<file>.history.archive.md`. Whether a text belongs in
  the document or in its history is the `history` check's.
- The ledger's own reports: each line of its Reports section and
  each `unparsed:` line of its header is a finding, with the file it
  names. A project whose ledger header says `shape: before the
  migration` is reported as `templates/project.md` says.
- Records and companions:
  - The published companions and the files of `published/` agree.
    A companion without its file is a finding. A file without a
    companion is the principal's own and never one.
  - Every specification in `work/` has its history companion.
  - A work file that cites an item by ID not named among its
    specification's Inputs is a finding.
  - Every thread file carries the header of `templates/thread.md`,
    and a closed one is unchanged since its closing.
  - A state word that a record or a verdict carries and the
    templates do not know is a finding.
- Dependencies: every path in the Dependencies table exists on disk.
  A missing library is an advisory finding.
- Resource indexes: `sources/00-INDEX.md` and `research/00-INDEX.md`
  exist and agree with their directories, bundles and their inner
  indexes included. A sources entry without its `Date` and `Form`
  fields is an immediate fix. It never judges what the entries say.
- What a save added, against its template: of a file made from a
  template, it reads the newest of what the file holds (the header,
  the newest records of a history, the newest record of
  `decisions.md`). The whole of a file against its template belongs
  to `project`.

Most of what it finds is pure bookkeeping and is marked "immediate
fix".

Cost: the ledger's header and Reports, the front-matter of every
document, the companions' newest records and the directory listings.
Seconds, not minutes.

## project

Model: `inherit` (the session's).

Description: verifies a project's structure, IDs, language,
immutables, recipes and renders against the conventions.

What it reads: one project, the path the task names, or, when the
task names none, every project under `projects/` except `forge`,
each reported on its own. The bookkeeping of a project belongs to
`light`, but for the shape of a whole file against its template.
Run beside `light` at a release, it verifies everything else.

What it verifies:

- Kind: `project.md` declares `kind: thought | library` and
  `language`. `.gitattributes` exists. `threads/` exists in a
  thought project. A library needs no chain and its documents may be
  overwritten by their owner. `logo.png` is optional and its absence
  is never a finding.
- Structure: the files and folders of
  `.claude/reference/project-layout.md` exist. A layer below the
  intent that the project does not have is never a finding.
  `recipes/` and `renders/` are paired: every render with provenance
  front-matter traces to a recipe, and every file in `published/`
  that a companion claims traces to a recipe with a `## Format`
  section. Any other file in `renders/` or `published/` is the
  principal's own. An older recipe still carrying `## Build
  instructions` is a finding fixed at its next iteration. The README
  and release-notes recipes exist. A brief whose mining record says
  `mined` is cited somewhere in the intent.
- ID hygiene: every rule of the ID scheme in `CLAUDE.md` and the
  prefixes of `.claude/reference/id-prefixes.md`, in every document
  that carries IDs.
- Language: prime directive 6 of `CLAUDE.md`, for every artefact and
  record. A brief is exempt. A render is in the languages its recipe
  declares. The file of a work product is in the language its
  specification says.
- Immutables: the immutable documents are never edited after
  creation. Signs of after-the-fact editing that the ledger or the
  history companions reveal are flagged. The `00-INDEX.md`
  catalogues are exempt.
- Recipes and renders, shape and freshness, never content: a genre
  skeleton extends `templates/recipe.md` and never replaces it, every
  declared input exists, and the `output:` path points inside the
  repository. The staleness of a render is never a finding.
- Shape: a file made from a template is read whole against it (the
  header, the fixed parts and fields in their order, the words the
  template gives). A part the template gives as optional is never a
  finding. A closed thread, an archive, a research and a source are
  not read for their shape.

Cost: the project's files, read once; the conventions read from
their owners.

## engine

Model: `inherit` (the session's).

Description: verifies the core (`CLAUDE.md`, templates, skills,
agents, scripts) against itself and against the forge intent: every
position honoured, nothing withdrawn still advertised, every
decision reflected.

What it reads: the engine at the root the task names (`CLAUDE.md`,
`.claude/reference/`, `templates/`, `.claude/skills/`,
`.claude/agents/`, `scripts/`) and the forge intent,
`projects/forge/10-intent.md`, with its threads and
`projects/forge/decisions.md`. The forge project's own conformance
belongs to `project` and `light`, run beside it at a release.
Whether a rule is stated in more than one place belongs to
`single-source-of-truth`.

What it verifies:

- Core internal consistency:
  - The table of commands (`.claude/reference/commands.md`) agrees
    with the skills in `.claude/skills/*/SKILL.md`, the reviewers'
    contracts excepted. Described agents agree with
    `.claude/agents/`. Every skill an agent names in its
    front-matter exists as `.claude/skills/<name>/SKILL.md`.
  - Scripts on disk agree with the index of the scripts
    (`.claude/reference/scripts.md`): every file in `scripts/` has
    its row or stands among the modules, and nothing named there is
    missing on disk.
  - The README agrees with `CLAUDE.md` and the table of commands: the
    same chain, conventions and command set. It never checks that
    the README is current.
  - `templates/` agree with the conventions of `CLAUDE.md`:
    front-matter fields, the history companion, prefixes, numbering
    and statuses.
- Core against the forge intent: every position is honoured by the
  core documents. Nothing withdrawn or rejected is still advertised
  in the core. Decisions referenced from the intent exist in
  `decisions.md`, and every decision record is reflected in the
  intent where it applies.
- Rename and removal sweep: the old names recorded in decisions and
  the terms the principal has dropped are searched for. Only
  historical records may still contain them.

Cost: the core files once and the intent's positions once. Minutes at
most, so that a release can afford it every time.

## history

Model: `inherit` (the session's).

Description: reads a document with its history and reports where the
division between them does not hold, proposing each move in full.
Fit when a document is cleaned, never at a save or a release.

What it reads: one project, the path the task names (for the engine
`projects/forge`), and in it every versioned document with its
history and its archive, or the one document the task names.

What it verifies: the division between a document and its history,
by Versioning & status in `CLAUDE.md` and by the intent's
definition (`.claude/skills/forge/states/intent.md`, Threads and
files).

- In the document, the way to an item is a finding. The way to an
  item is the finding, never the detail of its design.
- The other way, an item that can no longer be understood because
  what makes it hold stands only in the history is a finding.
- Each finding proposes the move in full: the text that leaves, word
  for word, and the record it becomes.

The form of the log belongs to `light`.

Cost: whole documents with their histories. Minutes rather than
seconds.

## boundary

Model: `inherit` (the session's).

Description: reads an intent with its solution design and reports
where the division between them does not hold, proposing each move
in full. Fit after a round on the intent or before a major, never at
a save or a release.

What it reads: one project, the path the task names (for the engine
`projects/forge`): its intent and its solution design whole, or the
positions the task names. Of the files a solution item names under
`Where:` it reads only what a finding needs. A project without a
solution design is said in one line, and nothing more is read.

What it verifies: the division between the intent and the solution
design, by the intent's definition
(`.claude/skills/forge/states/intent.md`) and the design's
(`.claude/skills/forge/states/solution-design.md`).

- In the intent, a sentence that belongs to the solution is a
  finding.
- The other way, a solution item that carries what is wanted or why
  where no position holds it is a finding. So is a position that no
  longer says what is wanted because it stands only in the design.
- Each finding proposes the move in full: the position's new
  wording, the text that leaves word for word, where it goes, and
  the record the intent's history receives (`templates/history.md`).
  A move that is a cut alone, its text already standing where it
  belongs, says so in its headline.

The way to an item, its dates, trials and measurements, belongs to
`history`.

Cost: the intent and the design whole, and the files the findings
reach into. Minutes rather than seconds.

## single-source-of-truth

Model: `inherit` (the session's).

Description: verifies that every rule, procedure and file shape is
written in one place and cited everywhere else: no restatement across
`CLAUDE.md`, skills, agents, templates and scripts, no direct
operation where a mechanism exists. The honest sweep, expensive by
design.

What it reads: the whole operating layer of the engine (`CLAUDE.md`,
every skill under `.claude/skills/` with its supporting files, every
agent under `.claude/agents/`, every template under `templates/`,
the help headers of `scripts/`), always the whole, never a changed
subset. Given a project instead, it reads that project's recipes,
resource indexes, ledger comments and its own `CLAUDE.md`, if any,
against the owners in the engine.

What it verifies:

- One owner per rule. Every command, agent, contract and template
  describes only its own job. A procedure, rule set or file shape
  that another file owns is cited by path, never restated. A
  restatement is a finding, and the fix is a reference to the owner
  and the deletion of the copy. Where a shape has no owner, the
  finding proposes one.
- Reviewer files carry only their own. Every lens, persona and check
  file names its kind's contract skill and carries only its
  front-matter and its Lens section.
- No direct operation where a mechanism exists: no skill or agent
  performs directly what a script, command or agent exists for (git
  outside the scripts in `scripts/`, a conversion outside
  `doc2md.py`, a render outside `/render`, a review outside the
  reviewer agents, a check outside the check agents).

Cost: the whole layer, read and compared pairwise where the subjects
overlap. Long by design; the first line of its report says how many
files it read.

## brd

Model: `inherit` (the session's).

Description: verifies a BRD's mechanics: every parent item carried,
every cited ID existing, every item with a parent, the phasing
present, every term defined, no link in an item. Fit after a pass of
`/forge brd`.

What it reads: one project's `30-brd.md`, the path the task names or
the project's BRD, with its parent as the BRD's header declares it
(`20-assignment.md` or `10-intent.md`). A BRD made from a source is
a work product in `work/`, read when the task names it, its parent
the source by path. A project without a BRD is not a finding. The
bookkeeping of the file belongs to `light`; the ID scheme in general
and the shape of the file against its template belong to `project`.
The rules it verifies against are `.claude/skills/forge/states/brd.md`
(its Aim and its Requirement style) and `templates/brd.md`.

What it verifies:

- Traceability: every in-scope item of the parent is carried by at
  least one BR or UC, unless an OOS, a DEP or a TBC of the BRD names
  it. Every parent cited by an item exists in the parent. The
  appendix table matches the items. Where the parent is a source,
  the path is verified and the place is read as a fact.
- Every item has a parent: every BR, NFR and UC has one. Where the
  parent is a source, the place it cites is a turn of the right
  party.
- The sections that may not be silent: Phasing is present and not
  empty, every item it carries exists, and every BR and UC stands in
  a phase or in the `not phased` row. Every area of the roster the
  BRD cites is in the Touched areas table, as found or not
  applicable with a reason. Every role the roster names as signing or
  reviewing is in the Stakeholders table or named as absent with a
  reason. No assumption answers what a TBC of the same BRD asks,
  every NFR category kept has its value or its TBC, and every TBC has
  its owner and its mark of blocking.
- Terms and links: every capitalised term of an item is in the Terms
  table, no item depends on a link, and no name of a person stands
  where the template asks for a role.
- Skeleton residue: no template comment but the line that names the
  template, no `…`, no `<placeholder>`, no `NNNN` left in the file.
  `owner: unassigned` is not residue.

Cost: the BRD and its parent, read once; the roster the BRD cites,
read for its list of areas only.

## user-stories

Model: `inherit` (the session's).

Description: verifies the mechanics of user stories: every parent
item served or said not to be, every story with a Reference to an
existing item, the fixed parts in their order and none left empty,
questions as TBC items with an owner and their mark of blocking,
risks with a mitigation or consequences, notes with a link and what
lies behind it, no vague word in a criterion. Fit after a pass of
`/forge user-stories`.

What it reads: one project's `35-user-stories.md`, the path the task
names or the project's stories, with its parent as the header
declares it (`30-brd.md` or `10-intent.md`). Stories made from a
source are a work product in `work/`, read when the task names
them, their parent the source by path. A project without stories is
not a finding. The bookkeeping of the file belongs to `light`; the ID
scheme in general and the shape of the file against its template
belong to `project`. The rules it verifies against are
`.claude/skills/forge/states/user-stories.md` (its Aim and its Story
style) and `templates/user-stories.md`.

What it verifies:

- Coverage: every in-scope item of the parent is cited in the
  Reference of at least one story. A parent item served by none is a
  finding unless the stories or the parent say why. Coverage is
  counted, never judged.
- Reference: every story has a Reference, and every ID it cites
  exists in the parent (or, for a DEP, in the BRD). A story citing
  only a POS has a parent `10-intent.md`. Where the parent is a
  source, the path is verified and the place is read as a fact.
- Parts and wording: every story has its parts, their order, their
  labels and their wording as the Story style has them. For a vague
  word or a conditional in a criterion it reports the word and the
  place, never a value. No two stories carry one ID. Every question
  is a TBC item with its owner and its mark of blocking.
- Skeleton residue: no template comment but the line that names the
  template, no `…`, no `<placeholder>`, no `NNNN` left in the file.

Cost: the stories and their parent, read once.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [Add a check](../extend/add-a-check.md): adding a check.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
