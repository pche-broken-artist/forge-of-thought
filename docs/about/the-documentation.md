---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 2b9491c9fee82821
inputs:
  - CLAUDE.md#Document chain
  - .claude/skills/document/SKILL.md
  - .claude/skills/docs-contract/SKILL.md
  - .claude/agents/docs-planner.md
  - .claude/agents/docs-writer.md
  - templates/docs-map.md
  - .claude/skills/man/SKILL.md
  - scripts/docs-state.py
  - projects/forge/10-intent.md#POS.1450
  - projects/forge/10-intent.md#POS.0930
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/10-intent.md#POS.1690
  - projects/forge/10-intent.md#POS.1710
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/10-intent.md#REJ.0240
  - projects/forge/10-intent.md#REJ.0250
  - projects/forge/10-intent.md#REJ.0260
  - projects/forge/10-intent.md#REJ.0500
  - projects/forge/40-solution-design.md#SOL.0460
  - projects/forge/40-solution-design.md#SOL.0700
---

# The documentation

The documentation of a project is a set of pages of one topic each,
kept in the project's `docs/` folder, with an index that names a path
through them for each kind of reader. This page explains what the
documentation is, who it is written for, how one run makes it and
why it is generated rather than written by hand. It is for the user
who works with the forge, the extender who adds to it and the
evaluator who wants to understand it without running it.

## What it is

The documentation is a set of pages in `docs/`, one topic per page.
An index, `docs/README.md`, lists every page with the one question it
answers. The index also names each reader's path: three to five pages
in the order that reader reads them.

There are three readers, in this order of weight:

- **The user**: clones the forge and forges his own thinking in it.
- **The extender**: adds an artefact, a lens, a persona, a genre, a
  check, a command or a script.
- **The evaluator**: never runs it and wants to understand what it is
  and how it works. He gets the concept pages and nothing made for
  him alone.

The reason for this order is not recorded.

The pages fall into five sections by the reader's journey, the same
for every project:

- **Start**: what the thing is, what must be on the machine, the first
  setup, the first result.
- **Use**: one page per job the thing has a command or a procedure
  for.
- **About**: one page per concept and per kind of artefact or part,
  the reasons included.
- **Extend**: what it is made of, how a change is made, proved and
  recorded, one page per kind of addition.
- **Reference**: the commands, the rosters, the conventions, the
  layout, the scripts, the templates and a glossary.

A section or a page with no material is left out, never left empty.
A project that is not installed has no install page, and that is no
gap.

Each page is of one kind, and the kind says what content belongs on
it:

- **A how-to**: what the person does, step by step, and what he sees;
  never the reasons.
- **An explanation**: what a thing is, how it works and why; never a
  procedure and never a listing.
- **A reference**: facts in the structure of what it mirrors; never
  an explanation.

One rule of the forge has one home page: the page whose kind and
topic it is. Every other page that touches the rule says one sentence
about it and links to the home page. The same matter written on two
pages is a defect of the plan, not of the writer. Every page is
reached from at least one other page. The index is therefore not the
only way in.

The pages are written in the project's language, as its artefacts
are. The README stays English. Which language each kind of document
carries is explained in [Languages](languages.md).

The documentation is not a render. A render is an audience-specific
output that `/render` makes from a recipe, as
[Renders and recipes](renders-and-recipes.md) explains. No recipe
stands behind a page.

Two public folders lie under the engine's `docs/`: the videos and the
articles. They do not belong to the documentation. The planner does
not map them, and the scripts that compute the state and check the
pages leave them alone. The index lists the articles alone, each with
its title and opening paragraph. What the two folders are is
explained in [The public folders of the engine](the-public-folders.md).

## How it works

The documentation is generated, never composed by hand. Each page
either mirrors the files that own its topic or is derived from named
evidence in several files. Its front-matter says which. A mirrored
page restates what its inputs say. A derived page puts together what
no single file says, by a reasoning its entry names.

### The map

Every page is made from one entry of the documentation map,
`docs-map.md`. The map lies beside the ledger of the owning project.
The ledger is the project's state file, made from its documents when
it is read. The map is never in `docs/` and never shown to the
reader. Its header carries two fields only:

- `target`: `engine` or the project's slug.
- `owner`: the project that owns the documentation.

Nothing in the header changes with a run. The map of the previous run
is therefore taken from git, as it was last committed. Each field of
an entry and of a page's front-matter is listed in
[Documentation map](../reference/documentation-map.md).

### The two agents and the scripts

One command makes the documentation: `/document` for the engine,
`/document <slug>` for a project. Its steps are listed in
[Generate the documentation](../use/generate-the-documentation.md).
The run asks nothing. It uses two agents and three scripts. Each
agent is a subagent: an isolated agent that sees nothing of the
conversation and reads its inputs from disk.

- **The planner** (`docs-planner`): reads the target on disk and
  writes the map. It writes no page.
- **The writer** (`docs-writer`): makes one page. One writer runs per
  page. It sees its own entry and the inputs the entry names, and no
  other page. The paths of the page's links are computed by the state
  script and handed to the writer ready to copy.

The two agents share one contract, the skill `docs-contract`. The
contract owns their conduct and isolation, the kinds of a page, the
voice and the sentence of a page, and what must never reach a page.
A mirrored page is written on a faster model. A derived page is
written on the session model, as the planner is.

The three scripts each do one job:

- `scripts/docs-state.py`: computes which pages are new, to be
  regenerated, kept or removed, and writes one task per writer.
- `scripts/docs-index.py`: derives the index from the map.
- `scripts/docs-check.py`: scans the pages for broken links, long
  dashes in prose and instance facts before they are kept.

### What the planner reads

For the engine, the planner reads:

- the core file `CLAUDE.md`;
- every file under `.claude/reference/`;
- the skills, the agents and the settings;
- the templates;
- the help header of every script, never its body;
- in the owning project (the forge's own project): the briefs, the
  intent, the threads, the solution design, the decisions and the
  recipes.

The engine's documentation is therefore made where the forge's own
project is cloned beside the engine. The paths `projects/forge/...`
that the pages cite are the paths of that clone. How the engine and
its projects lie side by side is explained in
[Projects and the engine](projects-and-the-engine.md).

For a project, the planner reads:

- its briefs, intent and threads;
- the layers below the intent;
- its ledger;
- the indexes of `sources/` and `research/`;
- its recipes;
- whatever those documents point to on disk.

What a project wants documented beyond that is not a setting of its
own.

### Only what changed is remade

A run regenerates only the pages whose inputs changed. The state
script decides this mechanically from content hashes, never by
judgement. It hashes each entry together with every input the entry
names. An input may be a whole file or a named part of a file, such
as one section by its heading or one item by its ID. A part is hashed
as that part. A change elsewhere in the file therefore leaves the page
as it is.

The rule the pages are made by is hashed with the inputs: the
writer's definition and the contract. Their whitespace is normalised
first. A change of the rule regenerates every page made by the old
rule. A re-wrap of the rule's lines regenerates nothing.

### On `main` only

A run is made on `main` only. It refuses a repository that is behind
or diverged from its origin, or whose origin could not be reached.
The pages are taken as `ours` at a merge: git keeps this side's file
and drops the other. In the rebase of `/save` that rule turns round.
Pages made on a `main` nobody compared with its origin would then
silently lose to older ones.

A release never runs the documentation on its own judgement. By hand,
`/release` reports the age of the index against the intent's version
and offers `/document`. With `--auto`, it asks once before anything
runs.

### A page is never mended by hand

A page is never mended by hand. The next run writes it again from its
owners, and the mend is gone. Only a mend in the file that owns the
matter survives, and the page takes it at the next run. How such a
change is made is shown in
[Change a documentation page](../extend/change-a-documentation-page.md).

### What a run cannot place

Some things a run cannot place:

- a fact that no file owns;
- a matter on which the map and an owner disagree;
- a reason a page wants and no file records.

Each is a finding of the run. Nothing is invented to fill the gap. A
page that wants a reason no file gives says that the reason is not
recorded. The findings are filed in `reviews/` as a check's report.
They are settled as a check's findings are, by walkthrough: one item
per message, each closed with the principal's verdict. The principal
is the person whose thinking is forged. The documentation run borrows
the check's shape. The reason is that the documentation finds what no
other check does. How a check reports and is settled is explained in
[The check](the-check.md).

### The index answers questions

Every page carries the one question it answers, and the index prints
it. The manual `/man` reads the index to answer a need said in free
words. It chooses the pages whose question meets the need and answers
from them, as
[Look up a command, or ask how to do something](../use/look-up-a-command.md)
shows.

### One documentation run

```mermaid
flowchart TD
    G["git: the map as last committed"] -->|previous map| P
    P["1. Plan: docs-planner reads the target on disk"] -->|writes| M["docs-map.md beside the ledger"]
    M --> S["2. State: docs-state.py hashes entries and inputs"]
    S -->|"new / regenerate"| T["one task file per page"]
    S -->|remove| R["3. Remove: pages without an entry deleted"]
    T --> W["4. Write: one docs-writer per page"]
    W --> D["pages in docs/"]
    D --> I["5. Index: docs-index.py derives docs/README.md"]
    I --> C["6. Check: docs-check.py scans the pages"]
    C --> L["7. Record and report: ledger remade"]
    L --> F["what the run could not place, filed in reviews/"]
```

## Why

The README was the whole documentation of the engine, and it was poor
as one. It did three things at once. A page of one topic can say a
thing well. Readers should be able to understand the forge and use it
in full.

The documentation is generated from its owners. The reason is that a
generated page cannot drift from what it mirrors. Only pages whose
inputs changed are regenerated. The purpose is that a run stays cheap
and the names of the pages stay stable.

The choices behind it, each with what it was chosen against:

- **A command of its own, not a recipe per page.** A recipe is a tool
  the principal shapes by hand. A page is to come from the project's
  documents with no hand in between. The map replaces the recipes,
  one generated entry per page.
- **Pages in the repository, not a site or a wiki now.** GitHub shows
  Markdown pages and the README of a folder as they stand. The pages
  are readable without a build, a host or a second place to keep
  current. A site stays possible later over the same pages.
- **No hand-kept file of the philosophy.** The reasons already live in
  the brief and the intent, and a hand-kept copy would drift from
  them. The About pages are derived from those two.
- **The index named `README.md`.** GitHub shows a folder's README as
  its front page.
- **The map beside the ledger, not in `docs/`.** A visitor of the
  documentation would not understand it.
- **No field in the map's header that changes with a run.** Such a
  field would be a certain conflict at a merge. The previous map is
  taken from git instead.
- **Inputs by a named part, not a whole file.** The body of a file
  changes at every round. A page citing one item would be regenerated
  for every other. The cost is that a moved heading or a renumbered
  ID loses the part and regenerates the page, which is the safe side.
- **The rule hashed with the inputs, not a switch that forces a
  run.** The state stays computed, never judged. The cost is that a
  change of the writer's definition or the contract regenerates every
  page.
- **Outlines per kind and a one-line question per page, not the
  writer's judgement.** The writer's judgement does not converge.
- **A faster model for a mirrored page only.** A mirrored page leaves
  the model no room. The choice is made by the page's entry, never per
  run.

The reason the run asks no question is not recorded.

## A worked example

A generic entry of the map, for a concept page of a project, in the
shape of the map's template:

```
### docs/about/<concept>.md
- title: <The concept>
- line: What is <the concept>, and why does the project have it?
- kind: explanation
- reader: evaluator
- says: What <the concept> is, how it works in the project, and the
  reason the intent gives for it.
- inputs:
  10-intent.md#<item ID>
- links:
  `docs/reference/glossary.md`: every term of the project in one line.
- must-not: no value of an instance.
- made: mirrored
- state: new
```

Read field by field:

- The heading is the page's path, relative to the project's root.
- `title` is the heading the page will carry, and the title a link
  cites.
- `line` is the one question the page answers, printed in the index.
- `inputs` names one item of the intent, not the whole file. A change
  to any other item leaves this page as it is.
- `links` gives the one sentence the writer will know of the linked
  page. The writer never sees that page.
- `made: mirrored` puts the page on the faster model. A derived page
  would also carry `evidence`: what it is put together from, and by
  what reasoning.
- `state: new` says no page exists yet at the path. At the next run
  the state script sets `keep` or `regenerate` from the hashes.

Every term of the forge used here is defined in one line in the
[Glossary](../reference/glossary.md).

## See also

- [Generate the documentation](../use/generate-the-documentation.md): running `/document`.
- [Change a documentation page](../extend/change-a-documentation-page.md): changing a page through its owners.
- [Documentation map](../reference/documentation-map.md): the map's entry and the page's front-matter, field by field.
- [Renders and recipes](renders-and-recipes.md): the renders, which the pages are not.
- [The check](the-check.md): the check, whose report shape and settling the documentation run borrows.
- [The public folders of the engine](the-public-folders.md): the two folders under `docs/` that the documentation leaves alone.
- [Projects and the engine](projects-and-the-engine.md): the forge's own project, cloned beside the engine by whoever develops it.
- [Languages](languages.md): which language each kind of document carries, the pages among them.
- [Look up a command, or ask how to do something](../use/look-up-a-command.md): the manual that reads the index to answer a question.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
