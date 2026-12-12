---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 5ee14f27dab28c2b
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
  - projects/forge/10-intent.md#POS.2150
  - projects/forge/10-intent.md#POS.2160
  - projects/forge/10-intent.md#POS.2220
  - projects/forge/10-intent.md#POS.2230
  - projects/forge/10-intent.md#POS.0610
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
  - .claude/skills/forge/states/sad.md
  - .claude/skills/recipe/genres/sad-impact.md
  - .claude/agents/challenger-architecture-board.md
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
  - templates/sad.md
  - templates/research.md
  - templates/research-plan.md
  - templates/recipe-readme.md#Pinned facts (not rendered)
  - scripts/forge-engine.py
  - scripts/forge-cite.py
  - scripts/forge-status.py
  - scripts/forge-github.py
  - scripts/hook-scripts.py
  - scripts/hook-shell.py
  - scripts/md2video.py
  - tmp/README.md
---

# Glossary

The glossary is the list of the forge's terms, one line each, with
the file that defines each term. It is for the user, the extender and
the evaluator who meet a word of the forge on another page and want
its meaning and its owner. Every line names the defining file by its
path and its section, so that the whole rule can be read there. What
the forge is as a whole is told in prose on
[What the forge is and is not](../about/what-it-is-and-is-not.md).

The principal (the person whose thinking is forged) and Claude (the
machine that works with the principal) are the two roles every other
term assumes. A subagent is an agent of Claude Code that Claude
starts for one job, and the ledger is the state of a project made
from its documents; both have lines below. A walkthrough is the way
a list of decisions is worked, one item per message; its words have
a group of their own below.

## Roles and the forge

| Term | Meaning | Defined in |
|---|---|---|
| principal | Whoever's thinking is being forged, who supplies ideas, answers and decisions and has the final word on all content. | `CLAUDE.md`, Roles |
| Claude | The principal's cognitive extension, which owns structure, order, process discipline and document hygiene and proposes but never decides. | `CLAUDE.md`, Roles |
| recipients | Those an assignment is for, such as teams, colleagues or the principal's own future self. | `CLAUDE.md`, What this workspace is |
| Forge of Thought | A workshop where an idea travels a chain of versioned documents from the idea put together onward, under isolated adversarial review. | `CLAUDE.md`, What this workspace is |
| Claude Code | The agent for the command line that the forge runs in, whose slash commands, skills, agents and hooks are the forge's mechanisms. | `CLAUDE.md`, What this workspace is |
| engine (the forge's) | The git repository a user clones, holding the universal core in its root and no project. | `projects/forge/40-solution-design.md`, Persistence |
| engine (another) | A model of another family, reached through its own command-line tool and named by a row of the engine table. | `projects/forge/10-intent.md`, Research; `scripts/forge-engine.py`, header |
| engine table | The table of engines in the header of `scripts/forge-engine.py`, one row per engine, `antigravity` the one row today. | `scripts/forge-engine.py`, ENGINES |
| instance | One installation of the forge. | `.claude/skills/docs-contract/SKILL.md`, The voice |
| instance fact | Who the principal is, the language of the conversation and the handle the principal signs records with, kept out of the engine. | `CLAUDE.md`, What this workspace is |
| instance file | `CLAUDE.local.md` at the engine root, gitignored, made from `templates/CLAUDE.local.md` and filled by `/setup`. | `CLAUDE.md`, What this workspace is |
| handle | The principal's short name that stands as the author of every record the principal decides. | `.claude/skills/setup/SKILL.md`, step 1 |
| operating layer | `CLAUDE.md`, the skills, the agents, the templates and the scripts. | `.claude/skills/docs-contract/SKILL.md`, What must never reach a page or the map |
| skill | A file under `.claude/skills/` that holds a command, a contract or the walkthrough method. | `.claude/reference/repository-layout.md`, `.claude/` |
| agent | A file under `.claude/agents/` that defines a reviewer, the documentation's planner or writer, the renderer or the researcher. | `.claude/reference/repository-layout.md`, `.claude/` |
| hook | A script Claude Code runs before a tool call or at every prompt, configured in `.claude/settings.json`. | `.claude/reference/scripts.md` |
| prime directives | The ten numbered rules of `CLAUDE.md` that hold in every message. | `CLAUDE.md`, Prime directives |

## The core and its sorting

| Term | Meaning | Defined in |
|---|---|---|
| universal core | `CLAUDE.md`, the file Claude reads in every conversation. | `.claude/reference/repository-layout.md` |
| always-loaded core | What `CLAUDE.md` holds, loaded with every conversation and every subagent, kept to what must hold in every message. | `projects/forge/10-intent.md`, Operating environment |
| file read on demand | A file holding a block needed only at one moment, named by one sentence of `CLAUDE.md` together with that moment. | `projects/forge/10-intent.md`, Operating environment |
| part of the core | One of the three parts every text of `CLAUDE.md` belongs to: AI engine, framework or development. | `projects/forge/10-intent.md`, Operating environment |
| mark of a part | A comment `part: <name>` that is not loaded and stands in `CLAUDE.md` only where the part changes. | `CLAUDE.md`, opening comment |
| development file | `.claude/reference/development.md`, what holds only while the forge itself is developed. | `.claude/reference/development.md` |
| the forge's own project | `projects/forge`, Forge of Thought run through its own process, a repository of its own beside the engine. | `.claude/reference/development.md`, The system's own project |
| `forge` in a git command | The name of the whole: the engine and the forge's own project beside it. | `projects/forge/10-intent.md`, Operating environment |

## Documents and their kinds

| Term | Meaning | Defined in |
|---|---|---|
| document | Every file of a project. | `CLAUDE.md`, Document kinds |
| artefact | A document of the chain, composed by the principal. | `CLAUDE.md`, Document kinds |
| kind | What a document is, who writes it, whether it is versioned and how it behaves. | `.claude/reference/document-kinds.md` |
| history (kind) | What changed in a versioned document and why, append-only. | `.claude/reference/document-kinds.md` |
| decisions (kind) | The principal's decisions with their reasons, append-only. | `.claude/reference/document-kinds.md` |
| review, challenge (kind) | One dated run of a reviewer, immutable. | `.claude/reference/document-kinds.md` |
| ledger (kind) | The single source of truth for state, made at read time and never in git. | `.claude/reference/document-kinds.md` |
| project (kind) | The project file, written once. | `.claude/reference/document-kinds.md` |
| thread (kind) | One matter of a project set aside to be taken up later, rewritten while open and immutable once closed. | `.claude/reference/document-kinds.md` |
| index (kind) | The catalogue of a resource directory. | `.claude/reference/document-kinds.md` |
| map (kind) | The documentation map, one entry per page. | `.claude/reference/document-kinds.md` |
| recipe (kind) | How a render is made, versioned and iterated. | `.claude/reference/document-kinds.md` |
| render (kind) | An output for an audience, generated and never a source of truth. | `.claude/reference/document-kinds.md` |
| page (kind) | A page of the documentation or its index, generated and never a source of truth. | `.claude/reference/document-kinds.md` |
| work (kind) | An output made with work of its own, the file holding the content and the specification beside it the way and the why. | `.claude/reference/document-kinds.md` |
| source (kind) | External input as it arrived, immutable. | `.claude/reference/document-kinds.md` |
| research (kind) | A durable answer to one question, immutable. | `.claude/reference/document-kinds.md` |
| file without a kind | A file of `tmp/`, the player page, an article in `docs/articles/` or the principal's own file, none read as a document. | `.claude/reference/document-kinds.md` |
| hard-wrapped | Prose broken at about 72 columns so that git diffs stay legible, tables, code blocks and front-matter never. | `CLAUDE.md`, Document kinds |
| template | A canonical skeleton in `templates/` that a new file is made from. | `CLAUDE.md`, Templates |
| `<type>-definition.md` | The template of the definition of one member of a type the forge can be extended by. | `CLAUDE.md`, Templates |
| line that names a template | The one comment `<!-- Shape: templates/<name>.md -->` a file made from a template keeps. | `CLAUDE.md`, Templates |

## The chain and its artefacts

| Term | Meaning | Defined in |
|---|---|---|
| chain | The numbered documents a thought travels, from a brief through the intent to the layers a project takes. | `CLAUDE.md`, Document chain |
| layer | An artefact of the chain below the intent, taken only where the project needs it. | `CLAUDE.md`, Document chain |
| definition | The state file `.claude/skills/forge/states/<state>.md` of an artefact, worked through `/forge <state>` and paired with its template. | `CLAUDE.md`, Document chain |
| the seven blocks | Target, Inputs, Aim, Partner, Map, Instruments and Course, the shape every definition keeps. | `projects/forge/10-intent.md`, Elicitation |
| Aim | The block of a definition that says what the elicitation achieves and when the artefact is complete. | `projects/forge/10-intent.md`, Elicitation |
| Map (of a definition) | What must be found for an artefact to be complete, walked as the question whether each area was consciously considered. | `projects/forge/10-intent.md`, Elicitation |
| elicitation | The process by which the principal and Claude find an artefact together and form the knowledge it holds. | `projects/forge/10-intent.md`, Elicitation |
| brief | `00-brief.md` or `00-brief-<name>.md`, the principal's idea put together, rough on purpose. | `.claude/skills/forge/states/brief.md`, Target and Aim |
| mining | The intent's taking of a brief, recorded as pending, partial, mined or dropped. | `.claude/skills/forge/states/intent.md`, Course; `templates/history.md` |
| intent | `10-intent.md`, the briefs chiselled into what the principal holds, the trunk of every chain. | `.claude/skills/forge/states/intent.md`, Aim |
| position | An item of the intent that says what the principal holds and why. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| fact | What is the case, stated by the principal on his word or by a source cited to its file. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| thread | One matter of a project set aside to be taken up later, one file in `threads/`, born on the principal's command only. | `.claude/skills/thread/SKILL.md`; `projects/forge/10-intent.md`, Document chain |
| thread header | The fields `id`, `concerns`, `origin`, `owner`, `priority`, `blocks` and `status` of a thread file. | `templates/thread.md` |
| horizon | Where an idea is placed: a proof of concept, the first version, a later one, or good but far away. | `.claude/skills/forge/states/intent.md`, Aim |
| reality check | The joint test of feasibility that ends a round of the intent before a lower layer is derived. | `.claude/skills/forge/states/intent.md`, Partner |
| assignment | `20-assignment.md`, the intent's in-scope substance carried complete and precise to the recipients. | `.claude/skills/forge/states/assignment.md`, Aim |
| joint pass | The way an assignment is found: questions up front, a recast with a provenance map, a walkthrough by group. | `.claude/skills/forge/states/assignment.md`, Course |
| provenance map | The tool of a pass that maps each group of items to the positions they came from. | `.claude/skills/forge/states/assignment.md`, Course |
| Requirement style | The rules of wording of an assignment item, an obligation in the indicative with `shall` or `shall not` in English. | `.claude/skills/forge/states/assignment.md`, Requirement style |
| Terms section | The section of an assignment that defines every capitalised term of its items. | `.claude/skills/forge/states/assignment.md`, Requirement style |
| BRD | `30-brd.md`, the parent broken into rules, behaviour and qualities that stakeholders review and the delivery can estimate. | `.claude/skills/forge/states/brd.md`, Aim |
| roster | The instance's list of the areas of the enterprise a BRD must consider, a library document. | `.claude/skills/forge/states/brd.md`, Inputs |
| user stories | `35-user-stories.md`, the parent broken into behaviour seen from the outside, with acceptance criteria. | `.claude/skills/forge/states/user-stories.md`, Aim |
| Story style | The rules of a story: one function, a free sentence, criteria in the indicative and the fixed labels `Edge cases`, `Risks`, `Note`, `Questions` and `Reference`. | `.claude/skills/forge/states/user-stories.md`, Story style |
| solution design | `40-solution-design.md`, how the things wanted are realised, part by part, with the choices they rest on. | `.claude/skills/forge/states/solution-design.md`, Aim |
| coverage map | The tool of a pass that lists the items above with no part and the parts that realise no item. | `.claude/skills/forge/states/solution-design.md`, Course |
| SAD | `50-sad.md`, what one solution is built from and what the change does to the architecture as it stands. | `.claude/skills/forge/states/sad.md`, Aim |
| open question | A TBC item with its owner, wherever a document of the chain or a work specification holds a question. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| blocking mark | `blocker: yes` or `blocker: no` on a TBC, where the layer's definition names what an open question can keep the document from. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| `owner: unassigned` | A valid open state of a TBC whose owner the parent does not name. | `.claude/skills/forge/states/brd.md`, Course |

## The words of the SAD

What the SAD is and why it is kept as it is, is told on
[The SAD](../about/the-sad.md).

| Term | Meaning | Defined in |
|---|---|---|
| building block | An element of the architecture the solution is built from, with its category in the change. | `.claude/reference/id-prefixes.md`; `.claude/skills/forge/states/sad.md`, The shape of an element |
| interface | An element of its own between building blocks, naming its provider, its users and what crosses it, with its own category. | `projects/forge/10-intent.md`, Document chain; `templates/sad.md`, Interfaces |
| category | An element's role in the change at hand, one of `new`, `used`, `changed` or `eliminated`. | `projects/forge/10-intent.md`, Document chain |
| `new` | Added by this change. | `projects/forge/10-intent.md`, Document chain |
| `used` | Kept as it is. | `projects/forge/10-intent.md`, Document chain |
| `changed` | Altered by this change. | `projects/forge/10-intent.md`, Document chain |
| `eliminated` | Taken out by this change. | `projects/forge/10-intent.md`, Document chain |
| effect | The field `Effect:` that says what the change does to an element, or `none` for a used one. | `.claude/skills/forge/states/sad.md`, The shape of an element |
| held by | The field `Held by:` that names by ID the items of the layers above that hold an element. | `.claude/skills/forge/states/sad.md`, The shape of an element |
| carried here | The value of `Held by:` where no layer above holds the element, which then carries the detail itself. | `.claude/skills/forge/states/sad.md`, The shape of an element |
| impact view | The render of every building block and interface with its category and its effect, made by a recipe of the genre `sad-impact`. | `.claude/skills/recipe/genres/sad-impact.md` |
| `sad-impact` | The genre of recipe that renders the impact of a SAD for the architects who judge it and the one who approves it. | `.claude/skills/recipe/genres/sad-impact.md` |
| `architecture-board` | The challenger persona that challenges a SAD as the board that approves it would, and approves nothing. | `.claude/agents/challenger-architecture-board.md` |

## Prefixes and IDs

| Term | Meaning | Defined in |
|---|---|---|
| ID | `PREFIX.NNNN`, a prefix of two or three letters and a number, global and stable, never renumbered. | `CLAUDE.md`, ID scheme |
| renumbering at a clash | The one exception to stable IDs, where of two items with one number the younger takes a new number with a record. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| group | A plain heading that gathers items, with no ID, no metadata and no lifecycle. | `CLAUDE.md`, ID scheme |
| REQ | Requirement, in the assignment. | `.claude/reference/id-prefixes.md` |
| OOS | Out of scope, in the assignment and the BRD. | `.claude/reference/id-prefixes.md` |
| CON | Constraint, a deliberate boundary not to be challenged, in the assignment. | `.claude/reference/id-prefixes.md` |
| ASM | Assumption, in the assignment, the BRD and a work specification. | `.claude/reference/id-prefixes.md` |
| DEL | Deliverable, which may delegate work, in the assignment. | `.claude/reference/id-prefixes.md` |
| TBC | Open question with its owner, in the assignment, the BRD, the user stories, the solution design, the SAD and a work specification. | `.claude/reference/id-prefixes.md` |
| SOL | Part of the solution, in the solution design. | `.claude/reference/id-prefixes.md` |
| SCR | Success criterion, optional or delegated, in the assignment and the BRD. | `.claude/reference/id-prefixes.md` |
| BR | Business requirement, one testable rule of the business, in the BRD. | `.claude/reference/id-prefixes.md` |
| UC | Use case, behaviour agreed as a sequence at user-goal level, in the BRD. | `.claude/reference/id-prefixes.md` |
| DEP | Dependency, what the BRD relies on outside itself. | `.claude/reference/id-prefixes.md` |
| NFR | Non-functional requirement, a quality by category, in the BRD. | `.claude/reference/id-prefixes.md` |
| US | User story, behaviour seen from outside with its acceptance criteria. | `.claude/reference/id-prefixes.md` |
| BB | Building block, in the SAD. | `.claude/reference/id-prefixes.md` |
| INT | Interface, in the SAD. | `.claude/reference/id-prefixes.md` |
| POS | Position the principal currently holds, in the intent. | `.claude/reference/id-prefixes.md` |
| THR | Open thread, one file per thread in the project's `threads/`. | `.claude/reference/id-prefixes.md` |
| REJ | Rejected direction with the reason it was dropped, in the intent. | `.claude/reference/id-prefixes.md` |
| FCT | Fact, in the intent. | `.claude/reference/id-prefixes.md` |
| FND | Finding of a critic or of a check, in the ledger and the reviews. | `.claude/reference/id-prefixes.md` |
| CHL | Challenge of a challenger, in the ledger and the challenges. | `.claude/reference/id-prefixes.md` |
| DEC | Decision, rejected findings and challenges included, in `decisions.md`. | `.claude/reference/id-prefixes.md` |

## Working methods

| Term | Meaning | Defined in |
|---|---|---|
| working method | A named way a working conversation runs, which applies whenever its situation arises and is no command. | `CLAUDE.md`, Working methods |
| walkthrough | A list of items needing the principal's decision, worked one item per message in order of weight. | `CLAUDE.md`, Working methods; `.claude/skills/walkthrough/SKILL.md` |
| verdict line | `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`, the line every proposition closes with. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| `accept` | Agreed, the text goes in as shown. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| `modify` | A discussion opens on the item and the solution found is put forward to be accepted. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| `question` | The principal asks about the open item, and nothing changes. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| `reject` | Not agreed, nothing changes and the reason is recorded. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| `park` | Not now, the item waits and comes back. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| `obsolete` | No longer relevant, with a note why. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| round | One working conversation, whose agreed results are carried in the conversation and written once at its end. | `CLAUDE.md`, Working methods |
| `write` | The principal's word that ends a round and has everything agreed written as one round. | `CLAUDE.md`, Working methods; `.claude/skills/walkthrough/SKILL.md`, From verdicts to the write |
| nowhere yet | What is said of anything agreed that lives only in the conversation. | `CLAUDE.md`, Prime directives |
| propose, never decide | Claude criticises, challenges, inspires and lays out options, and the principal composes. | `CLAUDE.md`, Working methods |
| honest opinion | `??` alone at the end of the principal's message asks for Claude's honest opinion in three points at most, nothing written. | `CLAUDE.md`, Working methods; `projects/forge/10-intent.md`, Working methods |
| step by step | Every action that needs the principal's consent arrives as one step with its operation, target and reason, and runs on his word. | `CLAUDE.md`, Working methods |
| elicitation interview | Drawing out by questions, one per message, what the principal has not yet articulated. | `CLAUDE.md`, Working methods |
| in pieces | One longer thought sent as several messages and closed by a word such as "done". | `CLAUDE.md`, Working methods |
| draft early | An early draft used as a tool of elicitation, not as an output. | `CLAUDE.md`, Working methods |
| reflect back | Restating what was understood before writing, so that the write confirms. | `CLAUDE.md`, Working methods |
| one write per round | What is agreed is written once at the end of the round, on the principal's word. | `CLAUDE.md`, Working methods |
| intent-first | Substance changes go into the intent first and propagate down the chain from there. | `CLAUDE.md`, Working methods |
| handing over | The principal hands an artefact over with a few sentences, and Claude returns a proposal with what it assumed and chose. | `CLAUDE.md`, Working methods |
| recommend, do not push | Every option comes with one recommendation and its reason, stated once. | `CLAUDE.md`, Working methods |
| plain speech | A message opens with the outcome in plain sentences and ends with one simple question. | `CLAUDE.md`, Working methods |
| kind, not count | A rule says what kind of content belongs, never a count or a length. | `CLAUDE.md`, Working methods |

## Versions and records

| Term | Meaning | Defined in |
|---|---|---|
| house scheme | Versions where integers are signed off: 0.x drafts, 1.0 approved, 1.x changes after approval, 2.0 the next approval. | `CLAUDE.md`, Versioning & status |
| status | `draft`, `approved` or `superseded`, which must agree with the version number. | `CLAUDE.md`, Versioning & status |
| major | A version with a zero after the dot, which for the forge's own intent closes a set of features the principal names. | `projects/forge/10-intent.md`, Versioning and state |
| versioned document | Every artefact, every recipe and every work specification. | `CLAUDE.md`, Versioning & status |
| history companion | `<file>.history.md` beside a versioned document, its append-only record. | `CLAUDE.md`, Versioning & status |
| record | One line of a history: date, version, author, subject, kind and reason. | `templates/history.md` |
| record kinds | `created`, `changed`, `closed`, `removed` and `approved`. | `templates/history.md` |
| `Was` | The last field of a record, holding the wording that ceased to hold. | `templates/history.md` |
| `Action` | The field of a record that says what the user must do. | `templates/history.md` |
| record of state | A record that carries the current version without raising it, such as the mining of a brief or the state of a work product. | `templates/history.md` |
| state of a document | What the body of a document does not say, kept in records, never in a header field. | `projects/forge/10-intent.md`, Versioning and state |
| decision | One record of `decisions.md`, numbered DEC, with the decision and its reason. | `templates/decisions.md` |
| Verdict line | The line of a decision that rules on a finding or a challenge: `<ID> rejected`, `parked until <what>` or `obsolete`. | `templates/decisions.md` |
| history archive | `<file>.history.archive.md`, a history written before the log, kept immutable. | `.claude/reference/project-layout.md` |
| immutable | Never edited after registration or creation, as reviews, challenges, sources and research are. | `CLAUDE.md`, Versioning & status |

## The ledger and its words

| Term | Meaning | Defined in |
|---|---|---|
| ledger | `ledger.md`, the single source of truth for state, made at read time by `python scripts/forge-ledger.py <slug>` and never in git. | `CLAUDE.md`, Ledger; `projects/forge/10-intent.md`, Versioning and state |
| made at read time | Built from the documents whenever it is read, so that nobody writes a row. | `projects/forge/10-intent.md`, Versioning and state |
| ledger archive | `ledger.archive.md`, the hand-kept ledger as it stood at the migration, immutable. | `.claude/reference/project-layout.md` |
| Mined | The column of a brief: `pending`, `partial`, `mined` or `dropped`. | `templates/ledger.md`, Briefs |
| state of a work product | `current`, `stale` or `by hand`, read from the specification's history. | `templates/ledger.md`, Work |
| state of a finding | `open`, then `resolved`, `rejected`, `parked` or `obsolete`, or open again when reopened. | `templates/ledger.md`, Findings |
| state of a challenge | `open`, then `accepted`, `rejected`, `parked` or `obsolete`. | `templates/ledger.md`, Challenges |
| Waiting on principal | The section of the ledger that lists the open threads, the TBCs a document is not finished with, and the open findings and challenges. | `templates/ledger.md`, Waiting on principal |
| Reports | The section of the ledger for what the merged files cannot say, such as an ID defined twice. | `templates/ledger.md`, Reports |
| state render | `renders/state.md`, the ledger as a tracked render written by `/release` on `main`. | `.claude/reference/project-layout.md` |

## Sources and research

| Term | Meaning | Defined in |
|---|---|---|
| source | External input in `sources/`, immutable from its registration. | `CLAUDE.md`, Document chain |
| registration | Storing and cataloguing a source, which does not mean it enters the intent. | `CLAUDE.md`, Document chain |
| bundle | A set of related files, `sources/<slug>/`, one source with one entry and an index of its own. | `.claude/skills/ingest/SKILL.md`, step 1 |
| growing bundle | A bundle of one origin that keeps arriving, each file immutable from its own registration. | `.claude/skills/ingest/SKILL.md`, step 1 |
| extract | The Markdown made from a binary or a web page by `scripts/doc2md.py`, which then is the source. | `.claude/skills/ingest/SKILL.md`, step 3 |
| one form | A source is either text or a functional binary, never both by default. | `projects/forge/10-intent.md`, Growth path |
| role | What a source is for, the principal's word asked before the entry is written. | `projects/forge/10-intent.md`, Growth path; `.claude/skills/ingest/SKILL.md`, step 4 |
| *(inferred)* | The mark of a role Claude inferred on the principal's word. | `.claude/skills/ingest/SKILL.md`, step 4 |
| personal matter | A named private person, an identifying detail or health, which stops `/ingest` before anything is stored. | `.claude/skills/ingest/SKILL.md`, step 0 |
| resource index | `00-INDEX.md` of `sources/` or `research/`, a light catalogue that tracks nothing. | `CLAUDE.md`, Document chain |
| research note | One card answered by one engine, in the shape of `templates/research.md`, immutable. | `templates/research.md` |
| research bundle | `research/YYYY-MM-DD-<topic>/`, the plan and the synthesis at its head and one note per card per engine. | `.claude/skills/research/SKILL.md`, Target |
| plan | The purpose, perspectives, assumptions, what is left out, the cards and the agents, confirmed by the principal before anything is searched. | `templates/research-plan.md`, Plan |
| card | One question answered by one kind of evidence from one kind of source. | `.claude/skills/research/SKILL.md`, step 2 |
| perspective | A standpoint from which the topic is looked at, with the cards that serve it. | `templates/research-plan.md`, Perspectives |
| disconfirming query | One search written to find the opposite of what is expected. | `templates/research-plan.md`, Cards |
| stop rule | The condition that ends the search of a card. | `templates/research-plan.md`, Cards |
| premortem | Claude's one answer to what a finished research missed, marked as its own. | `templates/research-plan.md`, Assumptions |
| `--quick` | One card on one model, filed as one note, the card still shown before the search. | `.claude/skills/research/SKILL.md` |
| `--deep` | The whole plan of several cards with one isolated agent per card and a synthesis. | `.claude/skills/research/SKILL.md` |
| synthesis | Claude's account made from the notes alone, the answers side by side and its own view last and apart. | `templates/research-plan.md`, Synthesis |
| Unexpected | The section of a note for leads that did not answer the question but seem to matter. | `templates/research.md`, Unexpected |
| Deviations | The section of a bundle that records every difference between the confirmed plan and the run. | `templates/research-plan.md`, Deviations from the plan |
| citation check | Every web address a note cites opened by `scripts/forge-cite.py` before the note is filed. | `projects/forge/10-intent.md`, Research; `scripts/forge-cite.py`, header |
| `dead`, `unverifiable`, `mismatch` | A page gone, a page that refused or did not answer, and a paper identifier that names another paper. | `scripts/forge-cite.py`, WHAT IT DOES |
| independence | How far the notes of two engines on one card share sources and sentences, measured by `forge-cite.py --independence`. | `scripts/forge-cite.py`, INDEPENDENCE |

## The second engine

| Term | Meaning | Defined in |
|---|---|---|
| second engine | A model of another family that reads the draft plan and takes every card beside Claude, asked for by `--engine <name>`. | `projects/forge/10-intent.md`, Research |
| link to another engine | The one way the forge reaches another model family, over that engine's own command-line tool and the user's own login. | `projects/forge/10-intent.md`, Research |
| packet | `packet.md` in a run folder, the whole context of one agent of a research run. | `.claude/skills/research/SKILL.md`, step 5 |
| envelope | The answer of another engine's run as its tool returns it, saved beside the packet as `envelope.json`. | `scripts/forge-engine.py`, WHAT IT DOES |
| profile | The settings of a run of another engine, made by the script for that run and denying what it may not read or do. | `scripts/forge-engine.py`, WHAT IT DOES |
| run folder | `tmp/research/<run>/`, the packets, envelopes and profiles of one research, kept for inspection. | `.claude/skills/research/SKILL.md`, step 3 |
| read-only verified | A run of another engine that changed anything in its folder is refused and nothing is filed. | `scripts/forge-engine.py`, WHAT IT DOES |

## Renders, recipes and their files

| Term | Meaning | Defined in |
|---|---|---|
| render | An output for an audience generated from the chain, never edited by hand and no part of the chain. | `CLAUDE.md`, Document chain |
| recipe | `recipes/<recipe>.md`, the inputs, audience, instructions and template of a render in one versioned file. | `CLAUDE.md`, Document chain; `templates/recipe.md` |
| genre | A kind of recipe with a skeleton of its own, composed through `/recipe`. | `.claude/skills/recipe/genres/sad-impact.md` |
| renderer | The isolated subagent that writes a render from its recipe and inputs only. | `.claude/skills/render/SKILL.md`, step 3 |
| provenance | The front-matter of a render naming the project, the recipe with its version, the date and every input with its version. | `.claude/skills/render/SKILL.md`, step 5 |
| stale | A render whose cited version of an input differs from the current one, or whose cited file no longer exists. | `.claude/skills/render/SKILL.md`, step 5 |
| `languages:` | The field of a recipe that names its output languages, the first primary and the rest its translations. | `templates/recipe.md`; `projects/forge/10-intent.md`, Document chain |
| translation | A render in a further language, made from the primary render scene for scene and line for line. | `.claude/skills/render/SKILL.md`, step 3 |
| `output:` | The field of a recipe that names where its output lands instead of `renders/<recipe>.md`. | `templates/recipe.md` |
| Format | The section of a recipe that names the file made beside the render: `pptx`, `docx`, `video`, `html-player` or `png`. | `templates/recipe.md`, Format |
| plain file | The file made from a render by `/render` without a model, cheap and repeated freely. | `CLAUDE.md`, Document chain; `.claude/skills/render/SKILL.md`, step 7 |
| designed file | The file `/publish` makes from a render through a model, only on the principal's command. | `CLAUDE.md`, Document chain |
| published file | A designed file in `published/`, binary and never merged. | `.claude/skills/publish/SKILL.md` |
| published companion | `published/<recipe>.md`, the provenance of a published file. | `.claude/skills/publish/SKILL.md`, step 6 |
| screenplay | A render of the genre `screenplay`, a terminal conversation in scenes with a caption of two parts each. | `projects/forge/10-intent.md`, Document chain |
| player page | `docs/videos/index.html`, the page that plays the `html-player` files of the folder. | `scripts/md2video.py`, WHAT IT DOES |
| public folders | `docs/videos/` and `docs/articles/` of the engine, where a project sends a file by `output:`, left alone by `/document`. | `projects/forge/10-intent.md`, Growth path |
| article | A file a recipe or a work specification sends into `docs/articles/`, listed in the documentation's index. | `projects/forge/10-intent.md`, Growth path |
| the principal's own files | A file in `renders/` or `published/` the principal derived by hand, which the forge never reads or overwrites. | `projects/forge/10-intent.md`, Document chain |
| pinned fact | A fact of a project no file owns yet, kept in the readme recipe for the documentation and not printed in the README. | `templates/recipe-readme.md`, Pinned facts (not rendered) |

## The work product

| Term | Meaning | Defined in |
|---|---|---|
| work product | An output that is neither an artefact nor a render, made with work of its own and handed over as a result of the project. | `projects/forge/10-intent.md`, Document chain |
| specification | `work/<name>.spec.md`, the way and the why of a work product, versioned with its history. | `.claude/skills/work/SKILL.md` |
| `## Making` | The section of a specification that says how the file is made and in what language. | `.claude/skills/work/SKILL.md` |
| `by hand` | The state of a work file the principal has worked by hand and does not want remade. | `.claude/skills/work/SKILL.md`, step 5 |

## Reviewers and their words

| Term | Meaning | Defined in |
|---|---|---|
| isolated subagent | A subagent that sees nothing of the conversation, reads every input from disk and lets no instance fact into what it returns. | `CLAUDE.md`, Isolated reviewers |
| reviewer | An isolated subagent that is a critic, a challenger or a check. | `CLAUDE.md`, Isolated reviewers |
| critic | The reviewer that reads the quality of the documents, never the substance, through its lenses. | `CLAUDE.md`, Isolated reviewers; `.claude/skills/critic-contract/SKILL.md` |
| lens | One agent file of the critic, `critic-<lens>`. | `.claude/skills/critic-contract/SKILL.md` |
| challenger | The reviewer that reads the substance of the thinking, never the quality of a document, through its personas. | `.claude/skills/challenger-contract/SKILL.md` |
| persona | One agent file of the challenger, `challenger-<persona>`. | `.claude/skills/challenger-contract/SKILL.md` |
| check | The reviewer that reads mechanical conformance with the conventions, one concern each. | `.claude/skills/check-contract/SKILL.md` |
| contract | The skill that owns the shared behaviour of one kind of reviewer, preloaded into every agent of that kind. | `CLAUDE.md`, Isolated reviewers |
| Lens section | The one section of an agent file of its own, a specialisation of its contract, never a replacement. | `CLAUDE.md`, Isolated reviewers |
| finding | A result of a critic or a check, numbered FND. | `.claude/reference/id-prefixes.md` |
| challenge | A result of a challenger, numbered CHL. | `.claude/reference/id-prefixes.md` |
| report | The immutable dated file of one reviewer run, filed in `reviews/` or `challenges/`. | `.claude/reference/project-layout.md` |
| severity | `high`, `medium` or `low` for a finding, and `dealbreaker`, `major` or `minor` for a challenge. | `.claude/skills/critic-contract/SKILL.md`; `.claude/skills/challenger-contract/SKILL.md` |
| Delta summary | The opening of a critic's report: new findings, those verified resolved, still open and newly obsolete. | `.claude/skills/critic-contract/SKILL.md`, Output |
| Known as | The line of a check's finding that gives the ID of a finding already filed. | `.claude/skills/check-contract/SKILL.md`, Output |
| immediate fix | A finding of pure bookkeeping that the check marks so the fix can be offered at once. | `.claude/skills/check-contract/SKILL.md`, How to work |
| epistemic status | `consensus`, `active debate`, `emerging practice` or `my judgement`, the ground a challenge stands on. | `.claude/skills/challenger-contract/SKILL.md`, Output |
| isolation is not independence | Reviewers of one model family share its blind spots, so their agreement is never validation. | `projects/forge/10-intent.md`, Review |

## Projects and libraries

| Term | Meaning | Defined in |
|---|---|---|
| project | A directory `projects/<slug>/` that is a git repository of its own and holds a chain. | `.claude/reference/project-layout.md` |
| slug | The name of a project on disk, lowercase and hyphenated, where a display name may differ. | `projects/forge/10-intent.md`, Naming; `templates/project.md` |
| project file | `project.md`, written once at a project's birth, with its `project`, `kind` and `language`. | `projects/forge/10-intent.md`, Document chain; `templates/project.md` |
| `thought` | The kind of a project that has a chain. | `templates/project.md` |
| library | `projects/lib-<name>/`, a project of kind `library` with material shared across projects and no chain. | `.claude/reference/project-layout.md` |
| project's language | The `language` of the project file, in which the artefacts and the documentation are written. | `CLAUDE.md`, Prime directives |
| migration | `/migrate`, which brings a project to the shape a release that changed the shape of files reads, on one clone and on `main`. | `.claude/skills/migrate/SKILL.md`; `projects/forge/10-intent.md`, Operating environment |
| shape before the migration | A project without a project file, into which nothing writes until `/migrate` has run. | `templates/project.md` |
| project outside git | A project that is no repository, a property and not a defect. | `projects/forge/10-intent.md`, Operating environment |

## Git and GitHub

| Term | Meaning | Defined in |
|---|---|---|
| `main` | The released line of a repository, on which release, publish, documentation and migration run. | `CLAUDE.md`, Persistence (git) |
| origin | The remote a repository was cloned from and pushes to. | `.claude/skills/pull/SKILL.md` |
| door to a write of git | The scripts of `scripts/`, the only way Claude writes git, while reading git stays open. | `CLAUDE.md`, Persistence (git) |
| `hook-git.py` | The hook that holds the wall between reading git and writing it and keeps git to the Bash tool. | `.claude/reference/scripts.md` |
| git through the Bash tool alone | Claude runs git in one shell on every system, and git in PowerShell is refused with the way to go instead. | `.claude/reference/development.md`, GitHub; `projects/forge/10-intent.md`, Operating environment |
| no attribution | A commit carries no trailer added by Claude Code, its message the one the principal confirmed. | `projects/forge/10-intent.md`, Operating environment |
| step of a conflict | A conflict left standing and settled by walkthrough, the finishing commands of git run on the principal's yes. | `.claude/skills/save/SKILL.md`, The step of a conflict |
| ways of merging | Text for what people write, derived for what is made again, and immutable and unique for what never changes. | `projects/forge/10-intent.md`, Operating environment |
| merge driver `ours` | The driver that keeps this side of a derived file at a merge, registered once per machine through `/setup`. | `.claude/skills/setup/SKILL.md`, step 1 |
| global guard | A setting of git that makes a commit on a host with no identity fail aloud instead of taking a default. | `.claude/skills/setup/SKILL.md`, step 1 |
| identity per host | The name and e-mail git uses for one host, kept in the user's own git configuration and never set by the forge. | `projects/forge/10-intent.md`, Operating environment |
| states against the origin | `up to date`, `behind`, `ahead`, `diverged`, `no upstream`, `unreachable` and `no origin`, each with one offer. | `projects/forge/10-intent.md`, Operating environment; `.claude/skills/pull/SKILL.md` |
| what waits on GitHub | The open pull requests, the open issues and the unanswered discussions of a repository's origin, read and never acted on. | `projects/forge/10-intent.md`, Operating environment; `scripts/forge-status.py`, header |
| what GitHub ran | How the runs on a pushed commit or the origin's head ended, passing, failing or running, said after every push and in the map. | `projects/forge/10-intent.md`, Operating environment |
| red run | A failing run on GitHub, said again at every map and push until it is green and fixed only in a round of its own. | `projects/forge/10-intent.md`, Operating environment |
| taking up an issue | `/github <number>`, which reads one issue, discussion or pull request and, on the principal's word, registers it, opens a thread and posts one reply. | `projects/forge/10-intent.md`, Operating environment |
| integrator | A maintainer, typically the principal, who merges the branches of contributors with git. | `projects/forge/10-intent.md`, Operating environment |
| contributor | Someone who works on a branch and saves it, and never writes into the integrator's clone. | `projects/forge/10-intent.md`, Operating environment |
| subject and body | The two parts of a commit message: one imperative clause for the one thing the commit does, then what changed and why. | `projects/forge/10-intent.md`, Operating environment |
| save | `/save`, the light check, then commit and push on the branch checked out, then how the runs on the remote ended. | `.claude/skills/save/SKILL.md` |
| release | `/release` of one repository from `main`, with its checks, documentation, README and release notes and the commit `release <intent version>`. | `.claude/skills/release/SKILL.md` |
| tag of a release | `v<intent version>` at every release, a major told by its zero after the dot. | `.claude/skills/release/SKILL.md`, step 6; `projects/forge/10-intent.md`, Operating environment |
| snapshot | A tag of any other name, set on the principal's word. | `projects/forge/10-intent.md`, Operating environment |
| release on GitHub | The release of the engine made on its tag after the push, its body a summary for the people who use the forge and the new sections of the release notes. | `.claude/skills/release/SKILL.md`, step 7; `scripts/forge-github.py`, header |
| announcement | The discussion that announces a release of the engine on GitHub. | `scripts/forge-github.py`, header |
| `--auto` | The release run through, asking at the start and stopping once before the save and at anything serious. | `.claude/skills/release/SKILL.md` |
| Action required | The lines of the release notes that say what a user must do, shown after a pull of the engine. | `.claude/skills/pull/SKILL.md`, step 3 |

## Running the forge

| Term | Meaning | Defined in |
|---|---|---|
| guarded command | A command that writes the moment it runs, started only on the principal's word and never on Claude's judgement. | `projects/forge/10-intent.md`, Operating environment |
| what may run without asking | A script of the engine's `scripts/` as the last commit has it, while a new, changed or outside script is put to the principal. | `projects/forge/10-intent.md`, Operating environment; `scripts/hook-scripts.py`, header |
| the shell kept to the scripts | A shell runs a script of the forge or reads git, and never reads, searches or writes a file, held by `scripts/hook-shell.py`. | `CLAUDE.md`, Prime directives; `scripts/hook-shell.py`, header |
| status line | The forge's optional line in Claude Code that says where a conversation is and what is unsaved, switched on only on the user's word. | `projects/forge/10-intent.md`, Growth path |
| manual | `/man`, alias `/manual`, which reads the forge's own definitions and answers a need with the way the forge has for it. | `.claude/skills/man/SKILL.md`; `projects/forge/10-intent.md`, Operating environment |
| working folder | `tmp/` at the engine's root, in git while its contents never are, read by no check, ledger or history. | `tmp/README.md`; `projects/forge/10-intent.md`, Operating environment |

## The documentation

| Term | Meaning | Defined in |
|---|---|---|
| documentation | Pages of one topic each in `docs/` with an index, generated from the project's documents and never composed by hand. | `CLAUDE.md`, Document chain; `projects/forge/10-intent.md`, Growth path |
| documentation map | `docs-map.md` beside the owning project's ledger, one entry per page, never shown to the reader. | `CLAUDE.md`, Document chain |
| readers | The user, the extender and the evaluator, in that order of weight. | `.claude/agents/docs-planner.md`, The readers |
| the five sections | Start, Use, About, Extend and Reference, filled only where the project has material. | `projects/forge/10-intent.md`, Growth path |
| how-to | A page of what the person does, step by step, and what is seen, never the reasons. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| explanation | A page of what a thing is, how it works and why, never a procedure. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| reference | A page of facts in the structure of what it mirrors, never explaining. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| mirrored | A page that restates what its inputs say. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| derived | A page put together from evidence in several files by the reasoning its entry gives. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| documentation run | `/document`, in which the planner writes the map, scripts compute what is stale, writers make those pages and scripts derive the index and check the pages. | `.claude/skills/document/SKILL.md` |
| planner | The agent `docs-planner`, which reads the target and writes the map and no page. | `.claude/agents/docs-planner.md` |
| writer | The agent `docs-writer`, which makes one page from its entry and inputs and sees no other page. | `.claude/agents/docs-writer.md` |
| `inputs-hash` | The value a page carries in its front-matter that tells whether its inputs changed. | `.claude/agents/docs-writer.md` |
| Unowned | The section of the map for every fact a page needs and no file supports. | `.claude/agents/docs-planner.md`, The map |
| the reason is not recorded | What a page says where it would want a reason the inputs do not give. | `.claude/skills/docs-contract/SKILL.md`, What must never reach a page or the map |
| home page | The one page whose kind and topic a rule is, every other page saying one sentence and linking. | `projects/forge/10-intent.md`, Growth path |

## Scripts, tests and the root

| Term | Meaning | Defined in |
|---|---|---|
| script | A file of `scripts/`, run as `python scripts/<name>.py`. | `.claude/reference/scripts.md` |
| header of a script | Its help in its module docstring: `<name>.py - <what it is for>`, then `SYNOPSIS`, `WHAT IT DOES` opening with `Writes:`, `WHAT IT NEEDS` and `EXAMPLES`. | `projects/forge/40-solution-design.md`, Across the parts |
| index of the scripts | `.claude/reference/scripts.md`, the first sentence of every header, made by `forge-scripts.py` and never by hand. | `.claude/reference/scripts.md` |
| module | A file beside the scripts that several of them import and nobody runs. | `.claude/reference/scripts.md` |
| tests | The engine's tests in `tests/`, run by `/test`, which a user never runs. | `projects/forge/10-intent.md`, Operating environment; `.claude/skills/test/SKILL.md` |
| fixture | `tests/fixture`, a synthetic project of the current shape that every test copies and none changes. | `projects/forge/10-intent.md`, Operating environment |
| CI | The tests run at every push and pull request of the engine, on Linux and Windows. | `projects/forge/10-intent.md`, Operating environment; `.claude/reference/development.md`, Portability |
| `SECURITY.md` | The security policy, one of the two fixed files of the root, the principal's own text and no render. | `projects/forge/10-intent.md`, Growth path |
| `CODE_OF_CONDUCT.md` | The code of conduct, the other fixed file of the root, the Contributor Covenant 3.0 word for word. | `projects/forge/10-intent.md`, Growth path |

## See also

- [What the forge is and is not](../about/what-it-is-and-is-not.md):
  the forge in prose.
- [The SAD](../about/the-sad.md): the SAD, whose words the glossary
  gives in one line each.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
