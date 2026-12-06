---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 342f629eaf09ddad
inputs:
  - CLAUDE.md
  - .claude/reference/id-prefixes.md
  - .claude/reference/document-kinds.md
  - .claude/reference/development.md
  - .claude/reference/project-layout.md
  - .claude/reference/repository-layout.md
  - .claude/reference/scripts.md
  - projects/forge/10-intent.md#POS.0120
  - projects/forge/10-intent.md#POS.0220
  - projects/forge/10-intent.md#POS.0230
  - projects/forge/10-intent.md#POS.0250
  - projects/forge/10-intent.md#POS.0300
  - projects/forge/10-intent.md#POS.0590
  - projects/forge/10-intent.md#POS.0790
  - projects/forge/10-intent.md#POS.0950
  - projects/forge/10-intent.md#POS.1090
  - projects/forge/10-intent.md#POS.1100
  - projects/forge/10-intent.md#POS.1190
  - projects/forge/10-intent.md#POS.1450
  - projects/forge/10-intent.md#POS.1520
  - projects/forge/10-intent.md#POS.1530
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/10-intent.md#POS.1550
  - projects/forge/10-intent.md#POS.1560
  - projects/forge/10-intent.md#POS.1590
  - projects/forge/10-intent.md#POS.1600
  - projects/forge/10-intent.md#POS.1610
  - projects/forge/10-intent.md#POS.1680
  - projects/forge/10-intent.md#POS.1740
  - projects/forge/10-intent.md#POS.1770
  - projects/forge/10-intent.md#POS.1800
  - projects/forge/10-intent.md#POS.1830
  - projects/forge/10-intent.md#POS.1860
  - projects/forge/10-intent.md#POS.1870
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/10-intent.md#POS.1890
  - projects/forge/10-intent.md#POS.1900
  - projects/forge/10-intent.md#POS.1910
  - projects/forge/10-intent.md#POS.1920
  - projects/forge/10-intent.md#POS.1930
  - projects/forge/10-intent.md#POS.1940
  - projects/forge/10-intent.md#POS.1960
  - projects/forge/10-intent.md#POS.1970
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/10-intent.md#POS.1490
  - projects/forge/10-intent.md#POS.1990
  - projects/forge/10-intent.md#POS.2010
  - projects/forge/10-intent.md#POS.2040
  - projects/forge/10-intent.md#POS.2050
  - projects/forge/10-intent.md#POS.2060
  - projects/forge/10-intent.md#POS.2070
  - projects/forge/10-intent.md#POS.2090
  - projects/forge/10-intent.md#POS.2100
  - projects/forge/10-intent.md#POS.2110
  - projects/forge/10-intent.md#POS.2120
  - projects/forge/10-intent.md#POS.2130
  - projects/forge/10-intent.md#POS.2140
  - projects/forge/10-intent.md#POS.1200
  - projects/forge/10-intent.md#POS.1040
  - projects/forge/10-intent.md#Elicitation
  - projects/forge/40-solution-design.md#SOL.0500
  - projects/forge/40-solution-design.md#SOL.0620
  - .claude/skills/forge/states/brief.md
  - .claude/skills/forge/states/intent.md
  - .claude/skills/forge/states/assignment.md
  - .claude/skills/forge/states/brd.md
  - .claude/skills/forge/states/user-stories.md
  - .claude/skills/forge/states/solution-design.md
  - .claude/skills/walkthrough/SKILL.md
  - .claude/skills/thread/SKILL.md
  - .claude/skills/ingest/SKILL.md
  - .claude/skills/research/SKILL.md
  - .claude/skills/render/SKILL.md
  - .claude/skills/publish/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/pull/SKILL.md
  - .claude/skills/setup/SKILL.md
  - .claude/skills/work/SKILL.md
  - .claude/skills/migrate/SKILL.md
  - .claude/skills/man/SKILL.md
  - .claude/skills/test/SKILL.md
  - .claude/skills/critic-contract/SKILL.md
  - .claude/skills/challenger-contract/SKILL.md
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/docs-contract/SKILL.md
  - .claude/agents/docs-planner.md
  - .claude/agents/docs-writer.md
  - templates/ledger.md
  - templates/history.md
  - templates/decisions.md
  - templates/project.md
  - templates/thread.md
  - templates/recipe.md
  - templates/brd.md
  - templates/user-stories.md
  - templates/research.md
  - templates/research-plan.md
  - templates/recipe-readme.md#Pinned facts (not rendered)
  - scripts/forge-engine.py
  - scripts/forge-cite.py
  - scripts/forge-status.py
  - scripts/forge-github.py
  - scripts/hook-scripts.py
  - scripts/md2video.py
  - tmp/README.md
---

# Glossary

This glossary is the list of the terms of Forge of Thought, each in
one line, with the file that defines it. It is for every reader: the
user who works with the forge, the extender who adds to it and the
evaluator who wants to understand it. Each line names the defining
file by its path and, where the file has one, its section or the
title of the item. A line states what the owner states and nothing
more. The forge as a whole, in prose, is described on
[What the forge is and is not](../about/what-it-is-and-is-not.md).

The terms are grouped by the matter they belong to, in this order:
the roles, the engine and its projects, the documents and their
kinds, the chain, the IDs and prefixes, the working methods, the
records and versions, the ledger, the sources and research, the
second engine, the renders and recipes, the work product, the
reviewers, git and GitHub, the documentation, and the scripts and
tests. In the column "Defined in", `10-intent.md` stands for
`projects/forge/10-intent.md`, the intent of the forge's own project,
followed by the group of the item and its title where it has one.

## The roles

| Term | What it is | Defined in |
|---|---|---|
| principal | Whoever's thinking is being forged: he supplies ideas, answers and decisions and is the final authority on all content. | `CLAUDE.md`, Roles |
| Claude | The cognitive extension of the principal, which owns structure, order, process discipline and document hygiene and proposes but never decides. | `CLAUDE.md`, Roles |
| Claude Code | The agent for the command line in which the forge runs, whose slash commands, skills, agents and hooks are the forge's mechanisms. | `CLAUDE.md`, What this workspace is |
| recipients | Those an assignment is for: teams, colleagues or the principal's future self. | `CLAUDE.md`, What this workspace is |
| instance | One installation of the forge. | `.claude/skills/docs-contract/SKILL.md`, The voice |
| instance fact | Who the principal is, the language the conversation runs in or the handle he signs records with: a property of the instance, never of the system. | `CLAUDE.md`, What this workspace is |
| instance file | `CLAUDE.local.md` at the engine root, which holds the instance facts, is gitignored and is filled by `/setup`. | `CLAUDE.md`, What this workspace is |
| Author | The principal's short handle, written in the instance file and standing as the author of every record he decides. | `.claude/skills/setup/SKILL.md`, step 1 |
| analyst | The one who finds a BRD, working as the principal of a project of his own with Claude as partner. | `10-intent.md`, Document chain, The BRD |

## The engine and its projects

| Term | What it is | Defined in |
|---|---|---|
| engine (the forge's) | The git repository a user clones: the universal core in the root, the templates, the scripts, `.claude/`, `docs/`, `tests/`, `tmp/` and the root files, and no project. | `projects/forge/40-solution-design.md`, The repositories |
| engine (of a model family) | A model of another family, reached over its own command-line tool and named as a row of the engine table of `scripts/forge-engine.py`, such as `antigravity`. | `scripts/forge-engine.py`, header, ENGINES |
| project | A directory `projects/<slug>/` that is a git repository of its own, which the engine does not know. | `CLAUDE.md`, Repository layout |
| thought project | A project of kind `thought`, which carries the chain. | `.claude/reference/project-layout.md` |
| library | A project of kind `library`: material shared across projects, with no chain. | `.claude/reference/project-layout.md` |
| the forge's own project | `projects/forge`: Forge of Thought run through its own process, a repository of its own beside the engine that no user needs. | `.claude/reference/development.md`, The system's own project |
| `forge` (in the commands of git) | The whole: the engine's repository and the forge's own project beside it where it is cloned, each with its own commit. | `10-intent.md`, Operating environment, The forge's own project is a repository of its own |
| project file | `project.md`, written once at a project's creation, holding `project`, `kind` and `language`. | `templates/project.md` |
| shape before the migration | The shape of a project that has no project file, whose one remedy is `/migrate`. | `templates/project.md` |
| migration | `/migrate`: bringing a project to the shape a release that changed the shape of files reads, a dry run first and the change on the principal's word. | `.claude/skills/migrate/SKILL.md` |
| always-loaded core | `CLAUDE.md`, loaded whole into every conversation and every subagent, which keeps what must hold in every message. | `10-intent.md`, Operating environment, What is always loaded holds what must hold in every message |
| file read on demand | A file that one sentence of `CLAUDE.md` names together with the moment it is to be read, kept out of what is always loaded. | `10-intent.md`, Operating environment, What is always loaded holds what must hold in every message |
| development file | `.claude/reference/development.md`: what holds only while the forge itself is developed, read before a script, a test, a skill, an agent or a template of the engine is changed. | `CLAUDE.md`, The system's own project |
| part of the core | One of the three parts the text of `CLAUDE.md` belongs to: the AI engine, the framework and development. | `10-intent.md`, Operating environment, The parts of the always-loaded text are sorted where they stand |
| part mark | A comment line `<!-- part: <name> -->` in `CLAUDE.md`, standing where the part changes, which sorts the text for an export and is no rule of conduct. | `CLAUDE.md`, the comment at its head |
| working folder | `tmp/` at the engine root: the place of runs on the way to a result, in git as a folder while its contents never are, and no source of truth. | `tmp/README.md` |
| two fixed files of the root | `SECURITY.md` and `CODE_OF_CONDUCT.md`: no render, derived from nothing in the chain, changed on the principal's word alone. | `10-intent.md`, Growth path, The two fixed files of the root |
| public folder | `docs/videos/` or `docs/articles/` of the engine, served by GitHub Pages and left alone by `/document`. | `.claude/reference/development.md`, The files of the public repository |
| player page | `docs/videos/index.html`, written from `templates/html-player.html` by `md2video`, which plays the html-player files of the projects. | `.claude/reference/repository-layout.md` |
| principal's own file | A file in `renders/` or `published/` that no recipe names, derived by hand from the forge's files, which the forge never reads, overwrites or raises. | `10-intent.md`, Document chain, The principal's own files beside the forge's |
| status line | The forge's optional line in Claude Code that says where the work stands and what is unsaved, switched on in a user's own settings only on his word. | `10-intent.md`, Operating environment, The forge offers a status line; nobody is given one |

## The documents and their kinds

| Term | What it is | Defined in |
|---|---|---|
| document | Every file of a project. | `CLAUDE.md`, Document kinds |
| artefact | A document of the chain, composed by the principal with Claude. | `CLAUDE.md`, Document kinds |
| kind | What a document is, who writes it, whether it is versioned and how it behaves; every document has one. | `.claude/reference/document-kinds.md` |
| no kind | The state of a file of `tmp/`, the player page, an article in `docs/articles/` or the principal's own file, none of which the forge reads as a document. | `.claude/reference/document-kinds.md` |
| versioned document | A document that carries a version and keeps its history in a companion: every artefact, recipe and work specification. | `CLAUDE.md`, Versioning & status |
| immutable document | A review, a challenge, a source or a research note, never edited once registered or created. | `CLAUDE.md`, Versioning & status |
| template | A canonical skeleton in `templates/` that a new file is made from. | `CLAUDE.md`, Templates |
| the line that names the template | `<!-- Shape: templates/<name>.md -->`, the one comment a file made from a template keeps. | `CLAUDE.md`, Templates |
| `<type>-definition.md` | The template of the definition of one member of a type the forge can be extended by: an artefact, a critic lens, a challenger persona or a check. | `CLAUDE.md`, Templates |
| hard-wrapped | Prose broken at about 72 columns so that git diffs stay legible, while tables, code blocks and front-matter are never wrapped. | `CLAUDE.md`, Document kinds |

## The chain

| Term | What it is | Defined in |
|---|---|---|
| chain | The versioned documents an idea travels, starting at a brief, with the intent as its trunk. | `CLAUDE.md`, Document chain |
| layer | An artefact below the intent that a project takes as it needs it, none a condition of another. | `CLAUDE.md`, Document chain |
| definition | The state file `.claude/skills/forge/states/<state>.md` of an artefact, worked through `/forge <state>` and paired with the artefact's template. | `CLAUDE.md`, Document chain |
| elicitation | The process by which the principal and Claude find an artefact together and form the knowledge it holds. | `10-intent.md`, Elicitation, What elicitation is |
| the seven blocks | The shape of every definition: Target, Inputs, Aim, Partner, Map, Instruments and Course. | `10-intent.md`, Elicitation, The shape of a definition |
| Map (of a definition) | What must be found for an artefact to be complete, walked as the question whether each area was consciously considered, never a questionnaire. | `10-intent.md`, Elicitation, A Map is a map of what must be found, not a questionnaire |
| Aim | The block of a definition that says what the elicitation achieves and when the artefact is complete. | `10-intent.md`, Elicitation, The shape of a definition |
| horizon | Where an idea stands in time (a proof of concept, the first version, later), carried as judgement in the intent, as boundary in the assignment and as phasing in the BRD. | `10-intent.md`, Elicitation, The horizon lives in all three layers |
| provenance map | The map Claude builds from the intent before it recasts an assignment, so that what is missing is seen. | `10-intent.md`, Elicitation, The definition of the assignment's elicitation |
| brief | `00-brief.md` or `00-brief-<name>.md`: the principal's idea put together, rough on purpose, in free form and with no IDs. | `.claude/skills/forge/states/brief.md`, Target and Aim |
| mining | Taking a brief into the intent, recorded as pending, partial, mined or dropped. | `templates/ledger.md`, Briefs |
| intent | `10-intent.md`: the briefs chiselled into what the principal holds, rewritten for coherence each round. | `.claude/skills/forge/states/intent.md`, Aim |
| position | An item of the intent (POS): what the principal holds and why, with what it comes from and one date. | `10-intent.md`, Document chain (the intent as the working document) |
| fact | An item of the intent (FCT): what is the case, on the word of the principal or of a source. | `10-intent.md`, Structure and style of an assignment (the prefix vocabulary) |
| rejected direction | An item of the intent (REJ): a direction dropped, with the reason. | `.claude/reference/id-prefixes.md` |
| thread | One matter of a project set aside to be taken up later, a file `threads/THR.NNNN.md` of its own, born only on the principal's command. | `.claude/skills/thread/SKILL.md` |
| thread header | The fields `id`, `concerns`, `origin`, `owner`, `priority`, `blocks` and `status`, which are the thread's state. | `templates/thread.md` |
| reality check | The last step of the intent before a lower layer is derived: what of it is feasible and where the wheel already exists. | `.claude/skills/forge/states/intent.md`, Aim and Map |
| Candidate structure for the layer below | The section of the intent where the recipients, the objective and the success criteria are found as soon as the principal sees them. | `.claude/skills/forge/states/intent.md`, Map |
| assignment | `20-assignment.md`: the in-scope substance of the intent carried to the recipients, complete and precise. | `.claude/skills/forge/states/assignment.md`, Aim |
| Requirement style | The rule of an item of the assignment: an obligation in the indicative, in English `shall` or `shall not`, never a priority. | `.claude/skills/forge/states/assignment.md`, Requirement style |
| BRD | `30-brd.md`: the business requirements, the parent broken into rules, behaviour and qualities the stakeholders review and the delivery can estimate. | `.claude/skills/forge/states/brd.md`, Aim |
| parent | The document a layer is broken from, whose item each item of the layer cites. | `.claude/skills/forge/states/brd.md`, Inputs |
| user stories | `35-user-stories.md`: the parent broken into behaviour seen from the outside, approved as a whole and built and tested from. | `.claude/skills/forge/states/user-stories.md`, Aim |
| story | An item US with a heading, a free sentence, its acceptance criteria and only the parts it has, Reference among them. | `10-intent.md`, Document chain, The shape of a story |
| acceptance criterion | One behaviour of a story, in the indicative, written as a bullet. | `10-intent.md`, Document chain, The shape of a story |
| solution design | `40-solution-design.md`: how the things wanted are realised, part by part, with the choices they rest on, kept current. | `.claude/skills/forge/states/solution-design.md`, Aim |
| open question | A TBC item with its owner, wherever a document of the chain or a work specification holds one. | `10-intent.md`, Structure and style of an assignment, An open question is written one way |
| mark of blocking | The one mark by which an open question says it keeps its document from estimation, realisation or delivery. | `10-intent.md`, Structure and style of an assignment, An open question is written one way |

## The IDs and prefixes

| Term | What it is | Defined in |
|---|---|---|
| ID | `PREFIX.NNNN`, a prefix of two or three letters and a number, global and stable and never renumbered but at a clash. | `CLAUDE.md`, ID scheme |
| group | A plain heading that gathers items, with no ID, no metadata and no lifecycle. | `CLAUDE.md`, ID scheme |
| renumbering at a clash | The one exception to stable IDs: of two items with one number the younger takes a new one, with a `changed` record. | `10-intent.md`, Structure and style of an assignment (the ID format) |
| REQ | Requirement, in the assignment. | `.claude/reference/id-prefixes.md` |
| OOS | Out of scope or do-not, in the assignment and the BRD. | `.claude/reference/id-prefixes.md` |
| CON | Constraint: a deliberate boundary not to be challenged, in the assignment. | `.claude/reference/id-prefixes.md` |
| ASM | Assumption, in the assignment, the BRD and a work specification. | `.claude/reference/id-prefixes.md` |
| DEL | Deliverable, which may delegate work, in the assignment. | `.claude/reference/id-prefixes.md` |
| TBC | Open question, to be confirmed, with its owner. | `.claude/reference/id-prefixes.md` |
| SOL | Part of the solution, in the solution design. | `.claude/reference/id-prefixes.md` |
| SCR | Success criterion, optional or delegated. | `.claude/reference/id-prefixes.md` |
| BR | Business requirement: one testable rule of the business, in the BRD. | `.claude/reference/id-prefixes.md` |
| UC | Use case: behaviour agreed as a sequence at user-goal level, in the BRD. | `.claude/reference/id-prefixes.md` |
| DEP | Dependency: what the BRD relies on outside itself. | `.claude/reference/id-prefixes.md` |
| NFR | Non-functional requirement: a quality by category, its value given by the stakeholders or left as a TBC. | `.claude/reference/id-prefixes.md` |
| US | User story, in the user stories. | `.claude/reference/id-prefixes.md` |
| POS | Position the principal currently holds, in the intent. | `.claude/reference/id-prefixes.md` |
| THR | Open thread, one file per thread in the project's `threads/`. | `.claude/reference/id-prefixes.md` |
| REJ | Rejected direction, with the reason it was dropped, in the intent. | `.claude/reference/id-prefixes.md` |
| FCT | Fact, in the intent. | `.claude/reference/id-prefixes.md` |
| FND | Finding of a critic or of a check. | `.claude/reference/id-prefixes.md` |
| CHL | Challenge of a peer review, on substance. | `.claude/reference/id-prefixes.md` |
| DEC | Decision, rejected findings and challenges among them, in `decisions.md`. | `.claude/reference/id-prefixes.md` |

## The working methods

| Term | What it is | Defined in |
|---|---|---|
| working method | A named way a working conversation runs, applied whenever its situation arises and never a command. | `CLAUDE.md`, Working methods |
| prime directive | One of the ten numbered rules that hold for all of Claude's work. | `CLAUDE.md`, Prime directives |
| walkthrough | Working a list of items that need the principal's decision one item per message, in order of weight. | `.claude/skills/walkthrough/SKILL.md` |
| proposition | The one statement an item ends in, worded so that `accept` means yes to exactly what is shown. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| verdict line | The line `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark` that closes every proposition. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| accept | The verdict that agrees and lets the text go in as shown. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| modify | The verdict that opens a discussion on the item, whose solution is put forward again. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| question | The verdict that asks about the open item and changes nothing. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| reject | The verdict that does not agree, changes nothing and records the reason. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| park | The verdict "not now": the item waits and comes back. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| obsolete | The verdict that an item is no longer relevant, with a note why. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| round | One working conversation, whose agreed changes are written once at its end as one version. | `CLAUDE.md`, Prime directives, 9 |
| write | The principal's word that ends a round and has what was carried written. | `CLAUDE.md`, Working methods, One write per round |
| propose, never decide | Claude criticises, challenges and lays out options, and the principal composes. | `CLAUDE.md`, Working methods |
| honest opinion | `??` at the end of the principal's message, or as the whole message, asks for Claude's honest opinion of what he has just written, nothing written or filed. | `CLAUDE.md`, Working methods |
| step by step | Any action that needs the principal's consent arrives as one step with its operation, target and reason, and runs on his word. | `CLAUDE.md`, Working methods |
| elicitation interview | Drawing out by questions what the principal has not yet articulated, one question per message. | `CLAUDE.md`, Working methods |
| in pieces | One longer thought sent as several messages and closed by a word such as "done", each piece acknowledged in one line. | `CLAUDE.md`, Working methods |
| draft early | An early draft used as an elicitation tool, not an output. | `CLAUDE.md`, Working methods |
| reflect back | Restating what was understood before writing, so that the write confirms rather than surprises. | `CLAUDE.md`, Working methods |
| intent-first | Substance changes go into the intent and propagate down the chain from there. | `CLAUDE.md`, Working methods |
| handing over | Composing an artefact from a few sentences of the principal, returned as a proposal with what was assumed and chosen. | `CLAUDE.md`, Working methods |
| found together | Composing an artefact with the principal by elicitation, the other way beside handing over. | `10-intent.md`, Elicitation (how an artefact is composed) |
| recommend, do not push | Every option comes with a recommendation and its reason, stated once. | `CLAUDE.md`, Working methods |
| plain speech | A message opens with the outcome in plain sentences and ends with one simple question. | `CLAUDE.md`, Working methods |
| kind, not count | A rule says what kind of content belongs, never a count or a length. | `CLAUDE.md`, Working methods |

## The records and versions

| Term | What it is | Defined in |
|---|---|---|
| version | The house scheme: `0.x` drafts, an integer approved, `x.1` and on changes since the approval. | `CLAUDE.md`, Versioning & status |
| status | `draft`, `approved` or `superseded` in a header, agreeing with the number of the version. | `CLAUDE.md`, Versioning & status |
| major | An integer version of the intent, which for the forge's intent closes a set of features the principal names and passes more than a minor before its tag. | `10-intent.md`, Versioning and state (the versioning convention) |
| history | The append-only companion `<file>.history.md` beside a versioned document, which holds its records. | `CLAUDE.md`, Versioning & status |
| record | One line of a history: date, version, author, subject, kind, reason, and `Action` and `Was` where it has them. | `templates/history.md` |
| kinds of a record | `created`, `changed`, `closed`, `removed` and `approved`. | `templates/history.md` |
| `Was` | The last field of a record: the wording that ceased to hold. | `templates/history.md` |
| `Action` | The field of a record that says what the user must do. | `templates/history.md` |
| record of state | A record that carries the current version without raising it: a mining, a settled finding or challenge, the state of a work product. | `templates/history.md` |
| history archive | `<file>.history.archive.md`: a history table from before the log, immutable. | `.claude/reference/project-layout.md` |
| decisions | `decisions.md`: the principal's decisions with their reasons, one DEC each, append-only. | `templates/decisions.md` |
| Verdict line | The line of a decision that rules on a finding or a challenge: rejected, parked until something, or obsolete. | `templates/decisions.md` |

## The ledger

| Term | What it is | Defined in |
|---|---|---|
| ledger | `ledger.md`: the single source of truth for state, made at read time from the documents by `scripts/forge-ledger.py` and never in git. | `CLAUDE.md`, Ledger |
| ledger archive | `ledger.archive.md`: the hand-kept ledger as it stood at the migration, immutable. | `.claude/reference/project-layout.md` |
| state words | open, resolved, accepted, rejected, parked, obsolete and reopened, as the ledger reads them for a finding or a challenge. | `templates/ledger.md`, Findings and Challenges |
| Waiting on principal | The section of the ledger listing what waits on the principal: the open threads, the TBCs a document is not finished with, the open findings and challenges. | `templates/ledger.md` |
| Reports (of the ledger) | The section that names what the merged files cannot say, such as an ID defined twice. | `templates/ledger.md` |
| state render | `renders/state.md`: the ledger as a tracked render, made by `/release` on main. | `.claude/reference/project-layout.md` |
| state of a document | What its body does not say, kept in records, in a field of an index entry, in a published companion or in a decision's Verdict. | `CLAUDE.md`, Ledger |

## The sources and research

| Term | What it is | Defined in |
|---|---|---|
| source | An external input in `sources/`, immutable from its registration, in one form. | `CLAUDE.md`, Document chain |
| registration | Storing and indexing a source by `/ingest`, which is not intake: the principal directs every use of it. | `.claude/skills/ingest/SKILL.md` |
| extract | `sources/<slug>.md`, the Markdown made from a binary or a web page by `scripts/doc2md.py`, which is then the source. | `.claude/skills/ingest/SKILL.md`, step 3 |
| one form | A source is either text or a functional binary, never both by default. | `10-intent.md`, Growth path, A source has one form |
| bundle | `sources/<slug>/`: a set of related files that is one source with one entry and an index of its own. | `.claude/skills/ingest/SKILL.md`, step 1 |
| growing bundle | A bundle of one origin that keeps arriving, each file immutable from its own registration. | `.claude/skills/ingest/SKILL.md`, step 1 |
| Role | What a source is for, asked of the principal before its entry is written, marked *(inferred)* where he lets Claude infer it. | `.claude/skills/ingest/SKILL.md`, step 4 |
| resource index | `00-INDEX.md` of `sources/` or `research/`: a light catalogue that tracks nothing. | `CLAUDE.md`, Document chain |
| research | A durable answer to one question, immutable, made by `/research` from a plan the principal confirms first. | `.claude/skills/research/SKILL.md` |
| quick research | One card answered on the model Claude runs on alone, filed as one note. | `10-intent.md`, Research, A research is planned before it is searched |
| deep research | A plan of several cards, one isolated agent per card, filed as a bundle with a synthesis. | `10-intent.md`, Research, A research is planned before it is searched |
| plan | The purpose, perspectives, assumptions, what is left out and the cards of a research, shown and confirmed before anything is searched. | `templates/research-plan.md`, Plan |
| card | One question answered by one kind of evidence from one kind of source. | `.claude/skills/research/SKILL.md`, step 2 |
| research bundle | `research/YYYY-MM-DD-<topic>/`, with `00-plan.md` at its head and one note per card per engine. | `.claude/skills/research/SKILL.md`, Target |
| note | One card answered by one engine, in the shape of `templates/research.md`. | `templates/research.md` |
| synthesis | Claude's account from the notes alone: completeness card by card, the engines side by side, its own view last and apart. | `.claude/skills/research/SKILL.md`, step 7 |
| citation check | Every address a note cites opened by `scripts/forge-cite.py` before the note is filed and classed as ok, dead, unverifiable or mismatch. | `scripts/forge-cite.py`, header |
| independence | How far the notes of two engines on one card share sources and sentences, measured by `forge-cite.py --independence`. | `scripts/forge-cite.py`, header, INDEPENDENCE |
| isolation is not independence | Agreement between reviewers of one model family is consistency, never validation. | `10-intent.md`, Review (isolation and independence) |

## The second engine

| Term | What it is | Defined in |
|---|---|---|
| second engine | An engine of another model family beside the model Claude runs on, asked for by name with `--engine`, which reads the draft plan and takes every card. | `10-intent.md`, Research, Two model families on one plan |
| link to another engine | The one way the forge reaches another family: the engine's own command-line tool, with the login made by the user and no key or account kept by the forge. | `10-intent.md`, Research, The link to another engine |
| engine table | The table in `scripts/forge-engine.py`, one row per engine, a new engine being a row. | `scripts/forge-engine.py`, header, ENGINES |
| packet | `packet.md` in a folder under `tmp/research/<run>/`: the whole context of one agent's run. | `scripts/forge-engine.py`, header, step 2 |
| envelope | The engine's JSON answer of a run, saved beside the packet as `envelope.json`. | `scripts/forge-engine.py`, header, step 4 |
| profile | The settings of the engine's own for one run, which deny it the engine root but `tmp/`, kept in the run folder as its record. | `scripts/forge-engine.py`, header, step 2a |

## The renders, recipes and their files

| Term | What it is | Defined in |
|---|---|---|
| render | An audience-specific output generated from the chain, never edited by hand and never part of the chain. | `CLAUDE.md`, Document chain, Renders |
| recipe | `recipes/<recipe>.md`: the inputs, audience, instructions and output template of a render in one versioned file. | `CLAUDE.md`, Document chain, Renders |
| provenance | The front-matter a render opens with: the project, the recipe with its version, the date and the inputs with their versions. | `.claude/skills/render/SKILL.md`, step 5 |
| stale (render) | A render whose cited version differs from the current one of that file, or whose cited file is gone. | `.claude/skills/render/SKILL.md`, step 5 |
| translation | A render in a further language a recipe declares in `languages:`, translated from the primary render scene for scene. | `10-intent.md`, Document chain, A recipe may render in several languages |
| Format section | `## Format` of a recipe, naming the file a render is converted to, never copied into the render. | `templates/recipe.md`, Format |
| plain file | The file `/render` makes beside a render where the recipe names a format: deterministic, cheap, repeated freely. | `CLAUDE.md`, Document chain, Renders |
| published file | The designed file `/publish` makes from a render through a model, only on the principal's command. | `.claude/skills/publish/SKILL.md` |
| published companion | `published/<recipe>.md`: the provenance of a published file, from which the ledger computes its state. | `.claude/skills/publish/SKILL.md`, step 6 |
| `output:` | The field of a recipe that sends a render to a path other than `renders/<recipe>.md`. | `templates/recipe.md` |
| screenplay | A render of the genre `screenplay`: a terminal conversation in scenes with captions, made into a video or into the events of the player page. | `10-intent.md`, Document chain, A screenplay and its player |
| html-player | The format of a screenplay that writes its timed events as a script for the player page. | `scripts/md2video.py`, header |
| pinned fact | A fact of a project that no file owns yet, kept in the readme recipe for the documentation's planner and never rendered. | `templates/recipe-readme.md`, Pinned facts (not rendered) |

## The work product

| Term | What it is | Defined in |
|---|---|---|
| work product | An output of the project made with work of its own, neither artefact nor render, as two files in `work/`. | `10-intent.md`, Document chain, A work product |
| specification | `work/<name>.spec.md`: the way and the why of a work product, versioned and approvable. | `.claude/skills/work/SKILL.md` |
| `## Making` | The section of a specification that says how the file is made from it and in what language. | `.claude/skills/work/SKILL.md` |
| by hand | The state of a work product's file that the principal has worked by hand and does not want remade. | `.claude/skills/work/SKILL.md`, step 5 |

## The reviewers

| Term | What it is | Defined in |
|---|---|---|
| isolated subagent | An agent of the forge that sees nothing of the conversation, reads every input from disk in its own run and lets no instance fact into what it returns. | `CLAUDE.md`, Isolated reviewers |
| reviewer | An isolated subagent that reads documents, invoked by hand and settled by walkthrough. | `CLAUDE.md`, Isolated reviewers |
| critic | The reviewer of the quality of the documents, never the substance, run by `/critique`. | `.claude/skills/critic-contract/SKILL.md`, Subject |
| lens | One critic's angle, an agent file `critic-<lens>` with its own Lens section. | `.claude/skills/critic-contract/SKILL.md` |
| challenger | The reviewer of the substance of the thinking, never the quality of a document, run by `/challenge`. | `.claude/skills/challenger-contract/SKILL.md`, Subject |
| persona | One challenger, an agent file `challenger-<persona>` with its own register and Lens section. | `.claude/skills/challenger-contract/SKILL.md` |
| check | The reviewer of mechanical conformance with the conventions, run by `/check`. | `.claude/skills/check-contract/SKILL.md`, Subject |
| contract | The skill preloaded into every agent of one kind of reviewer, owning its conduct, subject, way of working and output. | `CLAUDE.md`, Isolated reviewers |
| Lens section | The one part of an agent file that is its own, a specialisation of its contract that never replaces it. | `CLAUDE.md`, Isolated reviewers |
| finding | A result of a critic or a check, FND, filed in a report in `reviews/`. | `.claude/reference/id-prefixes.md` |
| challenge | A result of a challenger, CHL, filed in a report in `challenges/`. | `.claude/reference/id-prefixes.md` |
| report | One dated, immutable run of a reviewer, named by its date, time and a hash. | `.claude/reference/project-layout.md` |
| severity | high, medium or low for a finding, and dealbreaker, major or minor for a challenge. | `.claude/skills/critic-contract/SKILL.md` and `.claude/skills/challenger-contract/SKILL.md` |
| Delta summary | The opening of a critique report: new findings, verified resolved, still open and newly obsolete. | `.claude/skills/critic-contract/SKILL.md`, Output |
| Known as | The line of a check's finding that names a finding already filed, still open or reopened. | `.claude/skills/check-contract/SKILL.md`, Output |
| immediate fix | A check's fix of pure bookkeeping that can be offered at once. | `.claude/skills/check-contract/SKILL.md`, How to work |
| regression first | A critic re-tests the findings of its lens marked resolved since its last run before it reports new ones. | `.claude/skills/critic-contract/SKILL.md`, How to work |

## Git and GitHub

| Term | What it is | Defined in |
|---|---|---|
| main | The released line of a repository, on which a release, a publication, a documentation run and a migration run. | `CLAUDE.md`, Persistence (git) |
| branch | Voluntary and left to git, made or switched through `forge-branch`. | `CLAUDE.md`, Persistence (git) |
| origin | The remote of a repository, against which its state is read. | `10-intent.md`, Operating environment (the forge looks at the remote and offers) |
| states against the origin | up to date, behind, ahead, diverged, no upstream, unreachable and no origin, each with one offer. | `.claude/skills/pull/SKILL.md`, step 1 |
| no upstream | The origin was reached and has no such branch: a branch never pushed. | `scripts/forge-status.py`, header |
| unreachable | The origin could not be reached, said with git's own reason. | `scripts/forge-status.py`, header |
| to main | The line under a branch other than main that says how far it is ahead of and behind the origin's main. | `scripts/forge-status.py`, header |
| door to a write of git | The scripts in `scripts/`, held by the hook `scripts/hook-git.py`, which denies every other write of git and leaves reading open. | `CLAUDE.md`, Persistence (git) |
| git through the Bash tool alone | Git runs in the Bash tool only, and the hook refuses git in the PowerShell tool. | `.claude/reference/development.md`, GitHub |
| what runs without asking | A script that lies in the engine's `scripts/` as the last commit has it runs without a prompt, and any other is put to the principal first. | `scripts/hook-scripts.py`, header |
| guarded command | A command that changes files the moment it runs, and so starts only on the principal's word. | `10-intent.md`, Operating environment (the principal's word enforced where it can be) |
| save | `/save`: the light check, then commit and push on the branch checked out, then how the runs on the remote ended. | `.claude/skills/save/SKILL.md` |
| quick save | `/save --quick`, which leaves out the light check and nothing else. | `.claude/skills/save/SKILL.md` |
| release | `/release`: from main, the tests for the engine, the checks with walkthrough, the documentation, the README and release notes, then the save with the tag. | `.claude/skills/release/SKILL.md` |
| `--auto` (release) | The release run through, asking at the start and stopping once before the save and only at a serious thing besides. | `.claude/skills/release/SKILL.md` |
| tag of a release | `v<intent version>` at every release, a major told by the zero after the dot. | `10-intent.md`, Operating environment (save and release are two commands) |
| snapshot | A tag of any other name, set on request with `--tag`. | `10-intent.md`, Operating environment (save and release are two commands) |
| subject and body | The two parts of a commit message: one clause in the imperative, then what changed and why below a blank line. | `10-intent.md`, Operating environment, A commit message is a subject and a body |
| release on GitHub | The release made on the release's tag at every release of the engine, its body a summary and the sections of the release notes since the last release. | `.claude/reference/development.md`, GitHub |
| announcement | The post of a release of the engine in the Discussions, category Announcements. | `.claude/reference/development.md`, GitHub |
| pull | `/pull`: look at the remote and pull a repository only where it is clean and behind. | `.claude/skills/pull/SKILL.md` |
| Action required | The lines of the release notes that say what a user must do after a pull of the engine. | `.claude/skills/pull/SKILL.md`, step 3 |
| step of a conflict | Settling a rebase or a merge left in conflict: both sides laid out as a walkthrough, the principal deciding, git's finishing commands run on his yes. | `.claude/skills/save/SKILL.md`, The step of a conflict |
| ways of merging | Text, derived and immutable: the three ways the forge tells git for the files of a project. | `10-intent.md`, Operating environment (every file has one of three ways of merging) |
| merge driver `ours` | The way a derived file is taken at a merge, registered once per machine by `/setup` through `scripts/forge-config.py --register`. | `.claude/skills/setup/SKILL.md`, step 1 |
| global guard | The git setting that makes a commit on a host with no identity fail aloud instead of taking a default. | `.claude/skills/setup/SKILL.md`, step 1 |
| integrator | The maintainer, typically the principal, who merges the work of contributors. | `10-intent.md`, Operating environment (one integrator and N contributors) |
| contributor | Whoever works on a branch of a project and saves it for the integrator to merge. | `10-intent.md`, Operating environment (one integrator and N contributors) |
| what waits on GitHub | The open pull requests, the open issues and the unanswered discussions of a repository, said by the map and `/pull`. | `10-intent.md`, Operating environment, The map says what waits on the remote |
| what GitHub ran | How the runs on a pushed commit or on the origin's head ended, read after every push and said as the `ci:` line. | `10-intent.md`, Operating environment, What GitHub runs on a commit is read, never assumed |
| taking up an issue | `/github <number>`: one issue or discussion read, and on the principal's word registered as a source, opened as a thread and answered. | `10-intent.md`, Operating environment, What a visitor wrote on GitHub is taken up |

## The documentation

| Term | What it is | Defined in |
|---|---|---|
| documentation | The pages of a project in `docs/`, one topic each, with an index, generated and never composed by hand. | `10-intent.md`, Growth path (the documentation of a project) |
| page | A page of the documentation or its index, never a source of truth, overwritten by the documentation run. | `.claude/reference/document-kinds.md` |
| documentation map | `docs-map.md` beside the owning project's ledger: one entry per page with everything a writer needs, never shown to the reader. | `.claude/agents/docs-planner.md`, The map |
| the readers | The user, the extender and the evaluator, in this order of weight, each with a path through the pages. | `.claude/agents/docs-planner.md`, The readers |
| the five sections | Start, Use, About, Extend and Reference, by the reader's journey. | `.claude/agents/docs-planner.md`, The outline |
| how-to | A page that carries what the person does and sees, never the reasons. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| explanation | A page that carries what a thing is, how it works and why, never a procedure or a listing. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| reference | A page that states facts in the structure of what it mirrors and never explains. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| mirrored | A page that restates what its inputs say, in the reader's words. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| derived | A page put together from evidence in several files, by the reasoning its entry gives. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| planner | The agent `docs-planner`, which reads the target on disk and writes the documentation map. | `.claude/agents/docs-planner.md` |
| writer | The agent `docs-writer`, which makes one page from its entry and the inputs the entry names. | `.claude/agents/docs-writer.md` |
| `inputs-hash` | The value a page carries in its front-matter, given to its writer with the task. | `.claude/agents/docs-writer.md` |
| Unowned | The section of the map listing every fact a page needs that no file supports. | `.claude/agents/docs-planner.md`, The map |
| the reason is not recorded | What a page says where it would want a reason the inputs do not give, reported as a finding of the run. | `.claude/skills/docs-contract/SKILL.md`, What must never reach a page or the map |
| report of the documentation run | `reviews/YYYY-MM-DD-check-documentation.md`: what a run could not place, filed as a check's report. | `.claude/skills/document/SKILL.md`, step 7 |

## The scripts and the tests

| Term | What it is | Defined in |
|---|---|---|
| script | A Python program in `scripts/`, run as `python scripts/<name>.py` and written to run unchanged beyond Windows. | `.claude/reference/development.md`, Portability |
| header | The help of a script in its module docstring: `<name>.py - <what it is for>`, then SYNOPSIS, WHAT IT DOES opening with `Writes:`, WHAT IT NEEDS and EXAMPLES. | `projects/forge/40-solution-design.md`, The scripts and their platform |
| index of the scripts | `.claude/reference/scripts.md`: each script with the first sentence of its header, made by `forge-scripts.py --write` and never edited by hand. | `.claude/reference/scripts.md` |
| module | A file the scripts share, imported and never run. | `.claude/reference/scripts.md` |
| hook | One of the three scripts Claude Code runs around Claude's actions: of the walkthrough, of git and of the scripts. | `.claude/reference/repository-layout.md` |
| test | A check of a script kept in `tests/` beside the scripts, run by `/test` and changed with its script. | `10-intent.md`, Operating environment, The scripts have tests |
| fixture | `tests/fixture`: a synthetic thought project of the current shape that every test works on a copy of. | `10-intent.md`, Operating environment, The fixture is synthetic |
| CI | The tests run at every push and pull request of the engine, on Linux and Windows, reading nothing of the machine. | `10-intent.md`, Operating environment, The tests run in CI and read nothing of the machine |
| manual | `/man`: the forge explained from its own definitions, read at the call, with `--deep` for how the thing works in general. | `.claude/skills/man/SKILL.md` |

## See also

- [What the forge is and is not](../about/what-it-is-and-is-not.md):
  the forge in prose.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
