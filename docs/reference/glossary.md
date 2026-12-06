---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: fdbbf09e62ceb4a6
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
  - scripts/md2video.py
  - tmp/README.md
---

# Glossary

The glossary is the list of the forge's terms, each in one line, with
the file and section that define it. It is for the user, the extender
and the evaluator, whenever a page uses a word without explaining it.
Each line says what the term means; the file named beside it holds the
rule in full. The forge as a whole is described in prose on
[What the forge is and is not](../about/what-it-is-and-is-not.md).

Terms are grouped by the area they belong to. A path in the third
column is a file of the engine or of the forge's own project, followed
by the section where the term is defined. The forge's own project is
the repository `projects/forge`, cloned beside the engine.

## The roles and the instance

| Term | Meaning | Defined in |
|---|---|---|
| principal | The person whose thinking is being forged, who supplies ideas, answers and decisions and has the final authority on all content. | `CLAUDE.md`, Roles |
| Claude | The principal's cognitive extension, which owns structure, order, process discipline and document hygiene, and proposes but never decides. | `CLAUDE.md`, Roles |
| recipients | Those who receive an assignment: teams, colleagues or the principal's future self. | `CLAUDE.md`, What this workspace is |
| Claude Code | The agent for the command line the forge runs in, whose slash commands, skills, agents and hooks are the forge's mechanisms. | `CLAUDE.md`, What this workspace is |
| command | An entry point typed with a leading slash, such as `/save`, whose full behaviour is said by its skill. | `CLAUDE.md`, Commands |
| skill | The file `.claude/skills/<command>/SKILL.md` that says in full what a command does, or a shared contract or method that is not a command. | `CLAUDE.md`, Commands; `.claude/reference/repository-layout.md` |
| agent | One file under `.claude/agents/`: a reviewer, or the documentation's planner or writer. | `.claude/reference/repository-layout.md` |
| subagent | An agent Claude launches for one job, which sees nothing of the conversation and reads every input from disk. | `CLAUDE.md`, Isolated reviewers |
| hook | A script Claude Code runs at a fixed moment; the engine has two, the wall between reading and writing git and the repeat of the walkthrough rule at every prompt. | `CLAUDE.md`, Persistence (git); `.claude/reference/scripts.md` |
| instance | One installation of the forge on one machine, with its own instance file. | `projects/forge/10-intent.md`, Operating environment |
| instance fact | A fact of one instance (who the principal is, the conversation language, the handle he signs with) that lives only in the instance file and never in the engine or in a page. | `CLAUDE.md`, What this workspace is; `projects/forge/10-intent.md`, Operating environment |
| instance file | `CLAUDE.local.md` at the engine root: gitignored, made from its template and filled by `/setup`. | `CLAUDE.md`, What this workspace is |
| handle | The short name the principal signs records with, which the instance file gives as Author. | `CLAUDE.md`, Versioning & status |

## The always-loaded core and its parts

| Term | Meaning | Defined in |
|---|---|---|
| universal core | `CLAUDE.md` at the engine root, the instructions Claude follows in every project. | `.claude/reference/repository-layout.md` |
| always-loaded core | What `CLAUDE.md` holds, loaded into every conversation and every subagent, and kept to what must hold in every message. | `projects/forge/10-intent.md`, Operating environment |
| file read on demand | A file under `.claude/reference/` that one sentence of `CLAUDE.md` names together with the moment it is read. | `projects/forge/10-intent.md`, Operating environment; `CLAUDE.md`, Repository layout |
| development file | `.claude/reference/development.md`, what holds only while the forge itself is developed: the portability of the scripts, the files of the public repository and the forge's own project. | `CLAUDE.md`, The system's own project; `.claude/reference/development.md` |
| part of the core | One of three parts every text of `CLAUDE.md` belongs to: AI engine (the general mechanics), framework (what makes this forge Forge of Thought) or development. | `projects/forge/10-intent.md`, Operating environment; `CLAUDE.md` (the comment at its head) |
| mark of a part | A comment line `part: <name>` in `CLAUDE.md` that stands only where the part changes, sorts the text for an export and is no rule of conduct. | `CLAUDE.md` (the comment at its head) |

## Documents and their kinds

| Term | Meaning | Defined in |
|---|---|---|
| document | Every file of a project. | `CLAUDE.md`, Document kinds |
| artefact | A document of the chain, composed by the principal with Claude and versioned. | `CLAUDE.md`, Document kinds; `.claude/reference/document-kinds.md` |
| document kind | What a document is, who writes it, whether it is versioned and how it behaves; every document has exactly one. | `.claude/reference/document-kinds.md` |
| history (kind) | The record of what changed in a versioned document and why, append-only. | `.claude/reference/document-kinds.md` |
| decisions (kind) | The principal's decisions with their reasons, append-only. | `.claude/reference/document-kinds.md` |
| review, challenge (kind) | One dated run of a reviewer, immutable. | `.claude/reference/document-kinds.md` |
| ledger (kind) | The single source of truth for state, made by a script at read time and never in git. | `.claude/reference/document-kinds.md` |
| project (kind) | The project file: slug, kind and language, written once. | `.claude/reference/document-kinds.md` |
| thread (kind) | One matter of a project set aside to be taken up later, rewritten while open and immutable once closed. | `.claude/reference/document-kinds.md` |
| index (kind) | The catalogue of a resource directory, freely rewritten. | `.claude/reference/document-kinds.md` |
| map (kind) | The documentation map: one entry per page, with everything the page is made from. | `.claude/reference/document-kinds.md` |
| recipe (kind) | How a render is made, iterated and versioned. | `.claude/reference/document-kinds.md` |
| render (kind) | An output for an audience, generated and never a source of truth. | `.claude/reference/document-kinds.md` |
| page (kind) | A page of the documentation or its index, generated and never a source of truth. | `.claude/reference/document-kinds.md` |
| work (kind) | An output of the project made with work of its own: the file holds the content, the specification beside it the way and the why. | `.claude/reference/document-kinds.md` |
| source (kind) | External input as it arrived, immutable. | `.claude/reference/document-kinds.md` |
| research (kind) | A durable answer to one question, immutable; a research of several questions is a bundle. | `.claude/reference/document-kinds.md` |
| file with no kind | A file of `tmp/`, the player page, an article in `docs/articles/` or the principal's own file, none of which the forge reads as a document. | `.claude/reference/document-kinds.md` |
| hard-wrapping | Prose in every document is wrapped at about 72 columns so that git diffs stay legible; tables, code blocks and front-matter are not. | `CLAUDE.md`, Document kinds |
| immutable | Never edited after registration or creation; corrections happen downstream. | `CLAUDE.md`, Versioning & status |
| append-only | Written only at the end, a record never rewritten. | `.claude/reference/document-kinds.md`; `templates/history.md` |

## The chain and its artefacts

| Term | Meaning | Defined in |
|---|---|---|
| chain | The versioned documents an idea travels, from a brief through the intent to the layers a project takes. | `CLAUDE.md`, What this workspace is; Document chain |
| trunk | The brief and the intent, which every project has. | `CLAUDE.md`, Document chain; `.claude/reference/project-layout.md` |
| layer | An artefact below the intent that a project takes when it needs it; a layer it does not have is not missing. | `CLAUDE.md`, Document chain |
| numbering in tens | Files of the chain are numbered `00-`, `10-`, `20-` so that a layer can be added without renaming anything. | `CLAUDE.md`, Document chain |
| definition | The state file `.claude/skills/forge/states/<state>.md` of an artefact, worked through `/forge <state>`, which says what the artefact is, how it is found and its rules. | `CLAUDE.md`, Document chain |
| template | A canonical skeleton in `templates/` that says what comes out. | `CLAUDE.md`, Templates |
| `<type>-definition.md` | The skeleton of the definition of one member of a type the forge can be extended by: an artefact, a critic lens, a challenger persona or a check. | `CLAUDE.md`, Templates |
| Shape line | The one comment `<!-- Shape: templates/<name>.md -->` a file keeps from its skeleton. | `CLAUDE.md`, Templates |
| brief | `00-brief.md`: the principal's idea put together, rough on purpose, in free form with no IDs. | `.claude/skills/forge/states/brief.md`, Target and Aim |
| later brief | `00-brief-<name>.md`: a later whole of thinking, born under the same rules as the first brief. | `.claude/skills/forge/states/brief.md`, Target |
| mining | The intent taking up a brief; its state is pending, partial, mined or dropped. | `.claude/skills/forge/states/brief.md`, Aim; `templates/ledger.md` (Briefs) |
| intent | `10-intent.md`: the briefs chiselled into what the principal holds, rewritten for coherence each round. | `.claude/skills/forge/states/intent.md`, Aim; `projects/forge/10-intent.md`, Document chain |
| position | What the principal holds and why, with what it comes from, dated once. | `projects/forge/10-intent.md`, Document chain; Structure and style of an assignment |
| fact | What is the case, on the principal's word or a source's, never a stance. | `.claude/reference/id-prefixes.md`; `projects/forge/10-intent.md`, Structure and style of an assignment |
| rejected direction | What was dropped, with the reason it was dropped. | `.claude/reference/id-prefixes.md`; `.claude/skills/forge/states/intent.md`, Aim |
| thread | One matter of a project set aside to be taken up later, one file `threads/THR.NNNN.md`, born only on the principal's command. | `.claude/skills/thread/SKILL.md`; `templates/thread.md`; `projects/forge/10-intent.md`, Document chain |
| thread header | The fields `id`, `concerns`, `origin`, `owner`, `priority`, `blocks` and `status`, which are the thread's state. | `templates/thread.md`; `projects/forge/10-intent.md`, Document chain |
| horizon | Where the principal places an idea: a proof of concept, the first version, a later one, or good but far away. | `.claude/skills/forge/states/intent.md`, Aim |
| reality check | The final check of what is feasible and where the wheel already exists, before a lower layer is derived. | `.claude/skills/forge/states/intent.md`, Aim and Course |
| Candidate structure for the layer below | The section of the intent where the recipients, the objective and the success criteria land as soon as the principal sees them. | `.claude/skills/forge/states/intent.md`, Map |
| assignment | `20-assignment.md`: the intent's in-scope substance carried to the recipients, complete and precise, so that they can act without the principal in the room. | `.claude/skills/forge/states/assignment.md`, Aim |
| joint pass | How an assignment is found: questions up front, the recast, then the walkthrough by group. | `.claude/skills/forge/states/assignment.md`, Course |
| recast | Claude's whole draft of an assignment from the intent, written with its provenance map. | `.claude/skills/forge/states/assignment.md`, Course |
| provenance map | A tool of the joint pass, not part of the assignment, that shows each group, its items and the positions they came from. | `.claude/skills/forge/states/assignment.md`, Course |
| walkthrough by group | The walkthrough of an assignment, one item of it being one group of items. | `.claude/skills/forge/states/assignment.md`, Course |
| Requirement style | The rules an item of an assignment is written by: an obligation in the indicative, one idea, written once, no priority. | `.claude/skills/forge/states/assignment.md`, Requirement style; `projects/forge/10-intent.md`, Structure and style of an assignment |
| shall | The verb of obligation of an English requirement, used strictly; softer verbs and MoSCoW wording are not used. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| Terms section | The section of an assignment that defines its terms, written capitalised in item text. | `.claude/skills/forge/states/assignment.md`, Requirement style |
| BRD | `30-brd.md`: the business requirements, the parent broken into rules, behaviour and qualities that the stakeholders review and the delivery can estimate. | `.claude/skills/forge/states/brd.md`, Aim; `templates/brd.md`; `projects/forge/10-intent.md`, Document chain |
| parent | The one layer above that an artefact's items trace to, named by the principal. | `.claude/skills/forge/states/brd.md`, Inputs; `templates/brd.md` |
| roster (of a BRD) | The areas of the enterprise a BRD must consider and which are mandatory, a library document of the instance. | `.claude/skills/forge/states/brd.md`, Inputs |
| phasing | What each version delivers and in what order, stated in a BRD even as "all in the first version". | `.claude/skills/forge/states/brd.md`, Aim |
| user stories | `35-user-stories.md`: the parent broken into behaviour seen from outside, with acceptance criteria. | `.claude/skills/forge/states/user-stories.md`, Aim; `projects/forge/10-intent.md`, Document chain |
| story | A heading `US.NNNN — <name>`, a free sentence, acceptance criteria and only the parts it has. | `templates/user-stories.md`; `projects/forge/10-intent.md`, Document chain |
| acceptance criterion | A bullet of a story in the indicative, one behaviour each, that can be tested. | `projects/forge/10-intent.md`, Document chain |
| Reference (of a story) | The one part every story has: the item of the parent it serves. | `projects/forge/10-intent.md`, Document chain |
| solution design | `40-solution-design.md`: how the things wanted are realised, part by part, with the choices they rest on. | `.claude/skills/forge/states/solution-design.md`, Aim |
| item | An entry of an artefact with a stable ID. | `CLAUDE.md`, Prime directives |

## IDs and prefixes

| Term | Meaning | Defined in |
|---|---|---|
| ID | `PREFIX.NNNN`: a prefix of two or three letters and a number of four digits, a fifth only beyond 9999. | `CLAUDE.md`, ID scheme |
| stable ID | An ID that is global and never renumbered, but for the younger of two items with one number. | `CLAUDE.md`, ID scheme; `projects/forge/10-intent.md`, Structure and style of an assignment |
| group | A plain heading that gathers items, with no ID, no metadata and no lifecycle, at most two levels deep. | `CLAUDE.md`, ID scheme |
| numbering | Items in tens, each new group at the next hundred, overflow at the next free number. | `CLAUDE.md`, ID scheme |
| REQ | A requirement, in the assignment. | `.claude/reference/id-prefixes.md` |
| OOS | Out of scope or a do-not, in the assignment and the BRD. | `.claude/reference/id-prefixes.md` |
| CON | A constraint, a deliberate boundary not to be challenged, in the assignment. | `.claude/reference/id-prefixes.md` |
| ASM | An assumption, in the assignment, the BRD and a work specification. | `.claude/reference/id-prefixes.md` |
| DEL | A deliverable, which may delegate work to the recipients, in the assignment. | `.claude/reference/id-prefixes.md` |
| TBC | An open question with its owner, in the assignment, the BRD, the user stories, the solution design and a work specification. | `.claude/reference/id-prefixes.md` |
| SCR | A success criterion, optional or delegated, in the assignment and the BRD. | `.claude/reference/id-prefixes.md` |
| BR | A business requirement: one testable rule of the business, citing its parent, in the BRD. | `.claude/reference/id-prefixes.md` |
| UC | A use case: behaviour agreed as a sequence at user-goal level, in the BRD. | `.claude/reference/id-prefixes.md` |
| DEP | A dependency on what the BRD relies on outside itself. | `.claude/reference/id-prefixes.md` |
| NFR | A non-functional requirement: a quality by category, its value the stakeholders' or a TBC, in the BRD. | `.claude/reference/id-prefixes.md` |
| US | A user story with its acceptance criteria, in the user stories. | `.claude/reference/id-prefixes.md` |
| SOL | A part of the solution, in the solution design. | `.claude/reference/id-prefixes.md` |
| POS | A position the principal currently holds, in the intent. | `.claude/reference/id-prefixes.md` |
| THR | A thread, one file in the project's `threads/`. | `.claude/reference/id-prefixes.md` |
| REJ | A rejected direction with its reason, in the intent. | `.claude/reference/id-prefixes.md` |
| FCT | A fact, in the intent. | `.claude/reference/id-prefixes.md` |
| FND | A finding of a critic or of a check. | `.claude/reference/id-prefixes.md` |
| CHL | A challenge of the substance. | `.claude/reference/id-prefixes.md` |
| DEC | A decision of the principal, rejected findings and challenges included. | `.claude/reference/id-prefixes.md` |
| open question | A TBC item with its owner, written one way in every layer. | `projects/forge/10-intent.md`, Structure and style of an assignment |
| blocker mark | `blocker: yes` or `no` on a TBC, saying whether the question keeps the document from what its definition names. | `projects/forge/10-intent.md`, Structure and style of an assignment; `templates/user-stories.md` |

## Elicitation

| Term | Meaning | Defined in |
|---|---|---|
| elicitation | The process by which the principal and Claude find an artefact together and form the knowledge it holds. | `projects/forge/10-intent.md`, Elicitation |
| seven blocks | The shape of every definition: Target, Inputs, Aim, Partner, Map, Instruments and Course. | `projects/forge/10-intent.md`, Elicitation |
| Target | The block naming the artefact's file and its template. | `projects/forge/10-intent.md`, Elicitation |
| Aim | The block saying what the elicitation achieves and when the artefact is complete, the one place where completion is stated. | `projects/forge/10-intent.md`, Elicitation |
| Partner | The block saying what Claude does and does not do, and who steers the finding and the decisions. | `projects/forge/10-intent.md`, Elicitation |
| Map (of a definition) | What must be found for the artefact to be complete, walked as the question whether each area has been consciously considered, never a questionnaire. | `projects/forge/10-intent.md`, Elicitation |
| Instruments | The block citing the mechanisms of the forge an artefact uses in a way of its own. | `projects/forge/10-intent.md`, Elicitation |
| Course | The block giving the ways in, the order and what is offered when the Aim is reached. | `projects/forge/10-intent.md`, Elicitation |
| handing over | The principal hands an artefact over with a few sentences, and Claude composes it alone and returns a proposal with its assumptions and choices listed. | `CLAUDE.md`, Working methods; `projects/forge/10-intent.md`, Elicitation |

## The working methods and their words

| Term | Meaning | Defined in |
|---|---|---|
| working method | A named way a working conversation runs, applied whenever its situation arises; none is a command. | `CLAUDE.md`, Working methods |
| walkthrough | A list of items needing the principal's decision, worked one item per message in order of weight. | `CLAUDE.md`, Working methods; `.claude/skills/walkthrough/SKILL.md` |
| proposition | The one statement an item ends in, worded so that accept has exactly one meaning. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| verdict line | `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`, closing every proposition and every step that needs the principal's word. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| accept | Agreed: the text goes in as shown. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| modify | A discussion opens on the item and the solution found is put forward to be accepted. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| question | The principal asks about the open item; nothing changes and the item is closed again with the verdict line. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| reject | Not agreed: nothing changes and the reason is recorded as a decision. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| park | Not now: the item waits and comes back. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| obsolete | No longer relevant, with a note why; typed in full, with no letter. | `.claude/skills/walkthrough/SKILL.md`, The verdict |
| round | One working conversation, whose agreed results are carried in the conversation and written once at its end. | `CLAUDE.md`, Prime directives; Working methods |
| write | The principal's word that closes a round and has everything agreed written as one version. | `CLAUDE.md`, Working methods; `.claude/skills/walkthrough/SKILL.md`, From verdicts to the write |
| nowhere yet | What is carried only in the conversation and not in a file. | `CLAUDE.md`, Prime directives |
| propose, never decide | Claude criticises, challenges and lays out options, and the principal composes. | `CLAUDE.md`, Working methods |
| honest opinion | `??` alone at the end of the principal's message, or as the whole message, asks for Claude's view in three points at most, nothing written or filed. | `CLAUDE.md`, Working methods; `projects/forge/10-intent.md`, Working methods |
| step by step | Every action needing the principal's consent arrives as one step with its operation, target and reason, and runs on his word. | `CLAUDE.md`, Working methods |
| elicitation interview | Drawing out by questions what the principal has not yet said, one question per message. | `CLAUDE.md`, Working methods; `.claude/skills/walkthrough/SKILL.md` |
| in pieces | One longer thought sent as several messages and closed with a word such as "done", each piece answered with at most one line. | `CLAUDE.md`, Working methods |
| draft early | An early draft used as a tool to sharpen the principal's reaction, not as an output. | `CLAUDE.md`, Working methods |
| reflect back | Restating what was understood before writing, so that the write confirms. | `CLAUDE.md`, Working methods |
| one write per round | What is agreed is written once at the round's end, on the word `write`. | `CLAUDE.md`, Working methods |
| intent-first | A change of substance goes into the intent first and propagates down the chain; only wording is fixed downstream directly. | `CLAUDE.md`, Working methods |
| recommend, do not push | Every option comes with a recommendation stated once, and a declined one is not argued again without new facts. | `CLAUDE.md`, Working methods |
| plain speech | A message opens with the outcome in plain sentences and ends with one simple question. | `CLAUDE.md`, Working methods |
| kind, not count | A rule says what kind of content belongs, never a count or a length. | `CLAUDE.md`, Working methods |

## Versioning and records

| Term | Meaning | Defined in |
|---|---|---|
| version | `0.1, 0.2` for drafts, `1.0` approved, `1.1` changes after approval, `2.0` the next approved version. | `CLAUDE.md`, Versioning & status |
| status | `draft`, `approved` or `superseded`, which must agree with the number. | `CLAUDE.md`, Versioning & status |
| major | An integer version; for the forge intent, one that closes a set of features the principal names and passes every check, both critic lenses and one challenge before its tag. | `projects/forge/10-intent.md`, Versioning and state |
| history companion | `<file>.history.md` beside every versioned document, holding its records. | `CLAUDE.md`, Versioning & status; `templates/history.md` |
| record | One line of a history: date, version, author, subject, kind, reason, and where it has them `Action` and `Was`. | `templates/history.md` |
| record kinds | `created`, `changed`, `closed`, `removed` and `approved`. | `templates/history.md` |
| Was | The wording that ceased to hold, always last in a record. | `templates/history.md` |
| Action | What the user must do after a change, carried by a record and read off the release notes after a pull. | `templates/history.md`; `.claude/skills/pull/SKILL.md` |
| record of state | A record that carries the current version without raising it: the mining of a brief, a settled finding or challenge, a work product's state. | `templates/history.md`; `projects/forge/10-intent.md`, Versioning and state |
| decision | One record of `decisions.md`, numbered DEC, never edited and superseded only by a newer one. | `templates/decisions.md` |
| Verdict line | `<ID> rejected`, `parked until <what>` or `obsolete` in a decision that rules on a finding or a challenge. | `templates/decisions.md` |
| history archive | `<file>.history.archive.md`: a history table from before the log, immutable. | `.claude/reference/project-layout.md` |

## The ledger and its words

| Term | Meaning | Defined in |
|---|---|---|
| ledger | `ledger.md`, the single source of truth for state, made at read time by `scripts/forge-ledger.py` from the documents and never in git. | `CLAUDE.md`, Ledger; `projects/forge/10-intent.md`, Versioning and state |
| made at read time | Built from the documents whenever it is read, so that no one writes a row. | `projects/forge/10-intent.md`, Versioning and state |
| ledger archive | `ledger.archive.md`: the hand-kept ledger as it stood at the migration, immutable. | `.claude/reference/project-layout.md`; `templates/ledger.md` |
| Briefs, Documents, Renders, Published, Work, Sources, Dependencies, Research, Findings, Challenges | The tables of the ledger, each read from the records or fields its comment names. | `templates/ledger.md` |
| Waiting on principal | The ledger's list of what waits on the principal: open threads, unowned or blocking TBCs, open findings and challenges, and the parked ones. | `templates/ledger.md` |
| Reports | The ledger's section for what the merged files cannot say, such as an ID defined twice. | `templates/ledger.md` |
| unparsed | A file the ledger script could not read, named in a line of its header. | `templates/ledger.md` |
| open, resolved, reopened, rejected, parked, obsolete | The states of a finding; a challenge is accepted where a finding is resolved. | `templates/ledger.md` |

## Sources and research

| Term | Meaning | Defined in |
|---|---|---|
| source | An external input in `sources/`, immutable from its registration. | `CLAUDE.md`, Document chain |
| registration | Entering a source into the resource index, which does not mean its content enters the chain. | `CLAUDE.md`, Document chain |
| extract | The Markdown made from a binary or a web page by `scripts/doc2md.py`, which then is the source. | `CLAUDE.md`, Document chain; `projects/forge/10-intent.md`, Growth path |
| one form | A source is either text or a functional binary, never both by default. | `projects/forge/10-intent.md`, Growth path |
| Role | The free-text field of an index entry saying what a source is for, asked before the entry is written. | `CLAUDE.md`, Document chain; `projects/forge/10-intent.md`, Growth path |
| bundle (of sources) | A set of related files `sources/<slug>/`, one source with one entry and an index of its own. | `CLAUDE.md`, Document chain; `.claude/skills/ingest/SKILL.md` |
| growing bundle | A bundle of one origin that grows by further files, each immutable from its own registration. | `.claude/skills/ingest/SKILL.md` |
| resource index | `00-INDEX.md` of every `sources/` and `research/`, a light catalogue that tracks nothing. | `CLAUDE.md`, Document chain |
| research note | One card answered by one engine, immutable from its filing. | `templates/research.md` |
| research bundle | `research/YYYY-MM-DD-<topic>/`: the plan and the synthesis at its head and one note per card per engine. | `.claude/skills/research/SKILL.md`, Target; `templates/research-plan.md` |
| plan | The purpose, perspectives, assumptions, what is left out, the cards and the agents, confirmed by the principal before anything is searched. | `templates/research-plan.md`; `projects/forge/10-intent.md`, Research |
| card | One question answered by one kind of evidence from one kind of source. | `.claude/skills/research/SKILL.md`, Course |
| perspective | A standpoint from which the topic is looked at, with the cards that serve it. | `templates/research-plan.md` |
| premortem | The question "the research is done and missed the most interesting thing: what was it?", answered once by Claude in the plan. | `templates/research-plan.md` |
| disconfirming query | One search written to find the opposite of what is expected. | `templates/research-plan.md` |
| stop rule | When searching a card ends: nothing new from a differently worded query and a primary source for every perspective. | `templates/research-plan.md` |
| synthesis | Claude's account from the notes alone: completeness card by card, the answers side by side, the unexpected, what was not found and its own view last. | `templates/research-plan.md`; `projects/forge/10-intent.md`, Research |
| Deviations | The section of a bundle that records every difference between the plan and the run. | `templates/research-plan.md` |
| Unexpected | Leads a note found that did not answer the question but seem to matter. | `templates/research.md` |
| quick | One card filed as one note, the card still shown before the search. | `.claude/skills/research/SKILL.md`; `projects/forge/10-intent.md`, Research |
| deep | A plan of several cards, one isolated agent per card, a bundle with a synthesis. | `.claude/skills/research/SKILL.md`; `projects/forge/10-intent.md`, Research |
| packet | `packet.md` in a folder under `tmp/research/`, the whole context of one agent's run. | `.claude/skills/research/SKILL.md`, Course; `scripts/forge-engine.py`, header |
| citation check | Every web address a note cites is opened by `scripts/forge-cite.py` before the note is filed. | `scripts/forge-cite.py`, header; `projects/forge/10-intent.md`, Research |
| dead, unverifiable, mismatch | A cited page that is gone, one that refused or did not answer, and a paper identifier that names another paper. | `scripts/forge-cite.py`, header |
| independence | How far the notes of two engines on one card share sources and sentences, measured before filing. | `scripts/forge-cite.py`, header; `projects/forge/10-intent.md`, Research |

## The second engine

| Term | Meaning | Defined in |
|---|---|---|
| engine (of the forge) | The repository a user clones: the universal core at the root and no project. | `projects/forge/40-solution-design.md`, Persistence |
| engine (of a model family) | A model of another family reached through its own command-line tool, a row of the engine table. | `projects/forge/10-intent.md`, Research; `scripts/forge-engine.py`, header |
| second engine | An engine named with `--engine <name>` beside the model Claude runs on, which reviews the draft plan and answers every card. | `projects/forge/10-intent.md`, Research; `.claude/skills/research/SKILL.md` |
| engine table | The rows of `scripts/forge-engine.py`, one per engine, `antigravity` the row there today. | `scripts/forge-engine.py`, header |
| profile | The engine's own settings for one run, denying what it may not read or do, kept in the run folder as its record. | `scripts/forge-engine.py`, header |
| envelope | The engine's JSON answer of a run, saved beside the packet. | `scripts/forge-engine.py`, header |
| read-only verified | A run that changed anything in its packet folder is refused and nothing is filed. | `scripts/forge-engine.py`, header |

## Renders, recipes and their files

| Term | Meaning | Defined in |
|---|---|---|
| render | An output for an audience generated from the chain, never edited by hand and never a source of truth. | `CLAUDE.md`, Document chain |
| recipe | `recipes/<recipe>.md`: the inputs, audience, instructions and output template of a render in one versioned file. | `CLAUDE.md`, Document chain; `templates/recipe.md` |
| genre | A kind of recipe with a shape of its own, such as `screenplay`. | `projects/forge/10-intent.md`, Document chain |
| provenance | The front-matter of a render naming the recipe and every input with its version. | `.claude/skills/render/SKILL.md`, step 5 |
| stale (render) | A render whose cited versions differ from the current ones, or one of whose cited files no longer exists. | `.claude/skills/render/SKILL.md`, step 5 |
| languages | The recipe field naming its output languages, the first primary and the rest translations. | `templates/recipe.md`; `projects/forge/10-intent.md`, Document chain |
| translation | A render in a further language, made scene for scene and line for line from the primary render. | `.claude/skills/render/SKILL.md`; `projects/forge/10-intent.md`, Document chain |
| `output:` | The recipe field that sends the render to a path other than `renders/<recipe>.md`. | `templates/recipe.md` |
| Format | The optional recipe section naming the file made from the render; without it the render ends at the Markdown. | `templates/recipe.md` |
| plain file | The file made from a render by `/render` through a script: deterministic, cheap and repeated freely. | `CLAUDE.md`, Document chain; `projects/forge/10-intent.md`, Operating environment |
| designed file | The file made from a render by `/publish` through a model, only on the principal's command, into `published/`. | `CLAUDE.md`, Document chain; `projects/forge/10-intent.md`, Operating environment |
| published companion | `published/<recipe>.md`: the provenance of a designed file, read by the ledger's Published table. | `.claude/skills/publish/SKILL.md`, step 6 |
| state render | `renders/state.md`: the ledger as a render, written by `/release` on `main`. | `.claude/reference/project-layout.md` |
| principal's own file | Any other file in `renders/` or `published/`, made by hand from the forge's, which the forge never reads, overwrites or raises. | `projects/forge/10-intent.md`, Document chain |
| pinned fact | A fact of a project that no file owns yet, kept in the readme recipe's section, read by the documentation and not printed by the README. | `templates/recipe-readme.md`, Pinned facts (not rendered) |
| README, RELEASE-NOTES.md, CONTRIBUTING.md | The renders at the engine root: for humans, the log of releases and for a visitor who wants to say, ask or change something. | `.claude/reference/repository-layout.md` |

## The work product

| Term | Meaning | Defined in |
|---|---|---|
| work product | An output that is neither an artefact nor a render, made with work of its own, two files in `work/`. | `projects/forge/10-intent.md`, Document chain; `.claude/skills/work/SKILL.md` |
| specification | `work/<name>.spec.md`: the way and the why of a work product, versioned with its history. | `projects/forge/10-intent.md`, Document chain; `.claude/skills/work/SKILL.md` |
| file (of a work product) | `work/<name>.<ext>`: the content, made again from the specification whenever it changes. | `.claude/skills/work/SKILL.md` |
| Making | The section of a specification saying how the file is made and in what language. | `.claude/skills/work/SKILL.md`; `projects/forge/10-intent.md`, Document chain |
| current, stale, by hand | The states of a work product's file, read from its specification's history. | `.claude/skills/work/SKILL.md`; `templates/history.md` |

## The screenplay and the public folders

| Term | Meaning | Defined in |
|---|---|---|
| screenplay | A render of the genre `screenplay`: a terminal conversation in scenes, each with a caption of what happens now and why. | `projects/forge/10-intent.md`, Document chain; `scripts/md2video.py`, header |
| video, html-player | The two formats of a screenplay's plain file: a painted video, or the timed events its player plays in the browser. | `scripts/md2video.py`, header |
| player page | `docs/videos/index.html`, the page that plays the html-player files, written anew by the script and never by hand. | `scripts/md2video.py`, header; `projects/forge/10-intent.md`, Growth path |
| pace | The three reading rates in words a second, set in the recipe's Format section. | `scripts/md2video.py`, header |
| public folders | `docs/videos/` and `docs/articles/` of the engine, served publicly and left alone by `/document`. | `.claude/reference/development.md`; `projects/forge/10-intent.md`, Growth path |
| article | A file a work specification sends into `docs/articles/` by its `output:`, listed in the documentation's index. | `projects/forge/10-intent.md`, Growth path |

## The reviewers and their words

| Term | Meaning | Defined in |
|---|---|---|
| isolated subagent | A reviewer, renderer, documentation agent or research agent that sees nothing of the conversation and lets no instance fact into what it returns. | `CLAUDE.md`, Isolated reviewers |
| reviewer | The critic, a challenger or a check, invoked by hand and settled by walkthrough. | `CLAUDE.md`, Isolated reviewers |
| critic | The reviewer of the quality of the documents, never the substance, run by `/critique`. | `CLAUDE.md`, Isolated reviewers; `.claude/skills/critic-contract/SKILL.md` |
| lens | One critic agent `critic-<lens>`, its Lens section its own. | `CLAUDE.md`, Isolated reviewers; `.claude/skills/critic-contract/SKILL.md` |
| challenger | The reviewer of the substance of the thinking, never the quality of a document, run by `/challenge`. | `CLAUDE.md`, Isolated reviewers; `.claude/skills/challenger-contract/SKILL.md` |
| persona | One challenger agent `challenger-<persona>` with its register. | `.claude/skills/challenger-contract/SKILL.md` |
| check | The reviewer of mechanical conformance with the conventions, never quality or substance, run by `/check`. | `CLAUDE.md`, Isolated reviewers; `.claude/skills/check-contract/SKILL.md` |
| light check | The check `/save` runs on every repository in scope before it commits. | `.claude/skills/save/SKILL.md` |
| contract | The skill that owns what every member of a kind of reviewer shares: conduct, isolation, subject, way of working and the shape of the output. | `CLAUDE.md`, Isolated reviewers |
| Lens section | The one section of a reviewer's agent file that is its own, narrowing or tightening its contract and never replacing it. | `CLAUDE.md`, Isolated reviewers |
| finding | A result of a critic or a check, with a severity and a category. | `.claude/reference/id-prefixes.md`; `.claude/skills/critic-contract/SKILL.md` |
| challenge | A result of a challenger about the substance. | `.claude/reference/id-prefixes.md` |
| severity | high, medium or low. | `.claude/skills/critic-contract/SKILL.md` |
| regression first | A critic re-tests each finding of its lens marked resolved since its last run and reports it as verified or reopened. | `.claude/skills/critic-contract/SKILL.md` |
| report | One dated, immutable file of a reviewer's run in `reviews/` or `challenges/`, given a unique name. | `.claude/reference/project-layout.md`; `CLAUDE.md`, Isolated reviewers |
| isolation is not independence | The author and the reviewers share one model family, so agreement between them is consistency and never validation. | `projects/forge/10-intent.md`, Review |

## Projects, libraries and the forge's own project

| Term | Meaning | Defined in |
|---|---|---|
| project | A directory `projects/<slug>/` that is a git repository of its own, which the engine does not know. | `CLAUDE.md`, Repository layout; `.claude/reference/project-layout.md` |
| slug | The short name of a project: its directory under `projects/` and the `project` field of its project file. | `.claude/reference/project-layout.md`; `templates/project.md` |
| thought project | A project of kind `thought`, which holds a chain. | `.claude/reference/project-layout.md`; `templates/project.md` |
| library | A project of kind `library`: material shared across projects, no chain, its README the catalogue. | `.claude/reference/project-layout.md` |
| project file | `project.md`: `project`, `kind` and `language`, written once at the creation of a project. | `templates/project.md`; `projects/forge/10-intent.md`, Document chain |
| language (of a project) | The language of the project's artefacts and documentation, English when absent. | `CLAUDE.md`, Prime directives; `templates/project.md` |
| the forge's own project | `projects/forge`: Forge of Thought run through its own process, a repository of its own beside the engine, needed by no user. | `.claude/reference/development.md`; `projects/forge/10-intent.md`, Operating environment |
| `forge` (in a git command) | The whole: the engine's repository and the forge's own project beside it, each its own commit. | `projects/forge/10-intent.md`, Operating environment |
| engine root | The top directory of the engine, file by file. | `.claude/reference/repository-layout.md` |

## Git and GitHub

| Term | Meaning | Defined in |
|---|---|---|
| `main` | The released line of every repository. | `CLAUDE.md`, Persistence (git) |
| branch | A voluntary line of work, created and switched by `forge-branch` and left to git. | `CLAUDE.md`, Persistence (git); `.claude/reference/scripts.md` |
| the door to git | The scripts in `scripts/` are the only way to write to git, and reading git directly is open. | `CLAUDE.md`, Persistence (git) |
| save | `/save`: the light check, then a commit and push on the branch checked out, then how the runs on the remote ended. | `.claude/skills/save/SKILL.md`; `projects/forge/10-intent.md`, Operating environment |
| release | `/release`: the tests, the checks, the documentation, README and release notes, then the save, on `main` only. | `.claude/skills/release/SKILL.md`; `projects/forge/10-intent.md`, Operating environment |
| tag | A named point in git; the one fixed name is `v<major>` at an approved major. | `projects/forge/10-intent.md`, Operating environment |
| commit message | A subject saying the one thing the commit does, in the imperative, and a body below it with the rest of the round. | `projects/forge/10-intent.md`, Operating environment; `.claude/skills/save/SKILL.md` |
| origin | The remote a repository pushes to and pulls from. | `CLAUDE.md`, Persistence (git) |
| states against the origin | up to date, behind, ahead, diverged, no upstream, unreachable, no origin, each said only of an origin just seen. | `projects/forge/10-intent.md`, Operating environment; `.claude/skills/pull/SKILL.md` |
| pull | `/pull`: look at the remote and pull only a repository that is clean and behind. | `.claude/skills/pull/SKILL.md` |
| step of a conflict | A rebase or merge in conflict is left standing, laid out as a walkthrough, decided by the principal and finished by git on the hook's ask. | `.claude/skills/save/SKILL.md`, The step of a conflict |
| ways of merging | Text, derived or immutable and unique: the three ways each file of a project merges, which the forge tells git. | `projects/forge/10-intent.md`, Operating environment |
| merge driver `ours` | What a merge takes for a derived file, our side kept and the file made again, registered once per machine by `/setup`. | `.claude/skills/setup/SKILL.md`; `projects/forge/10-intent.md`, Operating environment |
| guard | The global git setting that makes a commit on a host with no identity fail aloud instead of taking a default. | `.claude/skills/setup/SKILL.md` |
| integrator | The maintainer, typically the principal, who merges the work of contributors. | `projects/forge/10-intent.md`, Operating environment |
| contributor | Someone who works on a branch and saves it, never writing to the integrator's clone. | `projects/forge/10-intent.md`, Operating environment |
| merge request | A request on the server to merge a branch, merged there when it has no conflict. | `CLAUDE.md`, Persistence (git); `projects/forge/10-intent.md`, Operating environment |
| what waits on GitHub | The open pull requests, the open issues and the unanswered discussions of a repository's origin, shown by the map and `/pull`. | `projects/forge/10-intent.md`, Operating environment; `scripts/forge-status.py`, header |
| what GitHub ran | How the runs on a pushed commit or the origin's head ended, read after every push and shown until a red run is green. | `projects/forge/10-intent.md`, Operating environment |
| taking up an issue | `/github <number>` reads one issue or discussion and, on the principal's word, registers it, opens a thread and posts one reply. | `projects/forge/10-intent.md`, Operating environment |
| migration | `/migrate`: a project brought to the shape a release changed, a dry run first and the rest on the principal's word. | `.claude/skills/migrate/SKILL.md`; `projects/forge/10-intent.md`, Operating environment |
| shape before the migration | A project without its project file, into which nothing writes until it is migrated. | `templates/project.md`; `CLAUDE.md`, Persistence (git) |
| guarded command | A command that changes files the moment it runs and therefore starts only on the principal's word. | `projects/forge/10-intent.md`, Operating environment |
| status line | The forge's own line of where a conversation stands and what is unsaved, offered and switched on only in the user's own settings. | `projects/forge/10-intent.md`, Growth path |

## The documentation

| Term | Meaning | Defined in |
|---|---|---|
| documentation | Pages of one topic each in `docs/` with an index, generated and never composed by hand. | `CLAUDE.md`, Document chain; `projects/forge/10-intent.md`, Growth path |
| documentation map | `docs-map.md` beside the owning project's ledger: one entry per page, never shown to the reader. | `CLAUDE.md`, Document chain; `.claude/agents/docs-planner.md`, The map |
| entry | The part of the documentation map for one page: title, line, kind, reader, says, inputs, links, must-not, made, evidence and state. | `.claude/agents/docs-planner.md`, The map |
| readers | The user, the extender and the evaluator, in this order. | `.claude/agents/docs-planner.md`, The readers |
| five sections | Start, Use, About, Extend and Reference, one directory each under `docs/`. | `.claude/agents/docs-planner.md`, The outline; `projects/forge/10-intent.md`, Growth path |
| how-to, explanation, reference | The three kinds of a page: what the person does, what a thing is and why, and facts in the structure of what they mirror. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| mirrored, derived | A page that restates its inputs, and one put together from evidence in several files. | `.claude/skills/docs-contract/SKILL.md`, The kinds of a page |
| home page | The one page whose kind and topic a rule is; every other page says one sentence and links. | `.claude/agents/docs-planner.md`, The outline; `projects/forge/10-intent.md`, Growth path |
| planner | The agent `docs-planner`, which reads the target and writes the documentation map. | `.claude/agents/docs-planner.md` |
| writer | The agent `docs-writer`, which makes one page from its entry and inputs and sees no other page. | `.claude/agents/docs-writer.md` |
| inputs-hash | The value in a page's front-matter, computed from its inputs, by which a run tells when the page is stale. | `.claude/skills/document/SKILL.md`; `.claude/agents/docs-planner.md`, The map |
| keep, new, remove, regenerate | The states of a page in the map; regenerate is set by the script from the hashes. | `.claude/agents/docs-planner.md`, The map |
| Unowned | The map's list of facts a page needs that no file supports. | `.claude/agents/docs-planner.md`, The map |
| documentation index | `docs/README.md`, derived by a script from the map. | `.claude/agents/docs-planner.md`, The outline |
| "the reason is not recorded" | What a page says where it wants a reason no input gives. | `.claude/skills/docs-contract/SKILL.md`, What must never reach a page or the map |

## Scripts, tests and the root

| Term | Meaning | Defined in |
|---|---|---|
| script | A Python program in `scripts/`, run as `python scripts/<name>.py`, written to run unchanged on Linux and macOS. | `.claude/reference/development.md`, Portability |
| module | A file beside the scripts holding what several of them share, imported and never run. | `.claude/reference/development.md`, Portability; `.claude/reference/scripts.md` |
| header | A script's help in its module docstring: what it is for, `SYNOPSIS`, `WHAT IT DOES` opening with `Writes:`, `WHAT IT NEEDS` and `EXAMPLES`. | `projects/forge/40-solution-design.md`, Across the parts |
| index of the scripts | `.claude/reference/scripts.md`, made from the scripts' headers by `forge-scripts.py` and never edited by hand. | `.claude/reference/scripts.md`; `projects/forge/10-intent.md`, Operating environment |
| test | A test of the scripts kept in the engine's `tests/`, run by `/test`. | `projects/forge/10-intent.md`, Operating environment; `.claude/skills/test/SKILL.md` |
| fixture | `tests/fixture`: a synthetic thought project copied by every test and never changed by one. | `projects/forge/10-intent.md`, Operating environment |
| CI | The tests run at every push and pull request of the engine, on Linux and Windows. | `projects/forge/10-intent.md`, Operating environment; `.claude/reference/repository-layout.md` |
| manual | `/man`, the forge's manual, read from its own definitions at the call and never a text of its own. | `projects/forge/10-intent.md`, Operating environment; `.claude/skills/man/SKILL.md` |
| working folder | `tmp/` at the engine root: packets, tasks, reports before filing and dry ledgers, in git as a folder but never its contents, and no source of truth. | `tmp/README.md`; `projects/forge/10-intent.md`, Operating environment |
| `SECURITY.md` | The security policy, the principal's own text and no render. | `.claude/reference/development.md`; `projects/forge/10-intent.md`, Growth path |
| `CODE_OF_CONDUCT.md` | The code of conduct, the Contributor Covenant 3.0 word for word and no render. | `.claude/reference/development.md`; `projects/forge/10-intent.md`, Growth path |

## See also

- [What the forge is and is not](../about/what-it-is-and-is-not.md): the forge in prose.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
