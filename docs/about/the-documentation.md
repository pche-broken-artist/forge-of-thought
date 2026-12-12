---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: f2011f53c2cc64dc
inputs:
  - CLAUDE.md#Document chain
  - .claude/skills/document/SKILL.md
  - .claude/skills/docs-contract/SKILL.md
  - .claude/agents/docs-planner.md
  - .claude/agents/docs-writer.md
  - templates/docs-map.md
  - .claude/skills/man/SKILL.md
  - scripts/docs-state.py
  - scripts/docs-check.py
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

The documentation of a project is a set of pages of one topic each in
`docs/`, with an index that names each reader's path through them.
This page explains what the documentation is, who it is written for,
how one run of the documentation command makes it, and why it is
generated rather than written by hand. It is for anyone who works
with the forge, extends it or wants to understand it.

## What it is

The pages live in `docs/` of the engine root, or in `docs/` of a
project. The index is `docs/README.md`. It lists every page with the
one question the page answers, and it names a path through the pages
for each reader.

The documentation has three readers, in this order of weight:

- **The user**: he clones the forge and forges his own thinking in
  it.
- **The extender**: he adds an artefact, a lens, a persona, a genre,
  a check, a command or a script.
- **The evaluator**: he never runs the forge and wants to understand
  what it is and how it works. He gets the concept pages and nothing
  made for him alone.

The reason for this order is not recorded.

The pages fall into five sections by the reader's journey, each a
directory under `docs/`:

- **Start**: what the thing is, what must be on the machine, the
  first setup, the first result.
- **Use**: one page per job the thing has a command or a procedure
  for.
- **About**: one page per concept and per kind of artefact or part,
  the reasons included.
- **Extend**: what it is made of, how a change is made, proved and
  recorded, one page per kind of addition.
- **Reference**: the commands, the rosters, the conventions, the
  layout, the scripts, the templates, a glossary.

A section or a page with no material is left out, never left empty.
A project that is not installed has no install page, and that is no
gap.

Each page has one kind, and the kind says what content belongs on
it:

- **A how-to**: what the person does, step by step, and what he
  sees, never the reasons.
- **An explanation**: what a thing is, how it works and why, never a
  procedure and never a listing.
- **A reference**: facts in the structure of what it mirrors, never
  an explanation.

One rule of the forge has one home page. That is the page whose kind
and topic the rule is. Every other page that touches the rule says
one sentence and links to the home page. The same matter written on
two pages is a defect of the plan, not of the writer. Every page is
reached from at least one other page, so that the index is not the
only way in.

The pages are written in the project's language, as its artefacts
are. The README stays English. Which language each kind of document
carries is said on [Languages](languages.md).

The documentation is not a set of renders. No recipe stands behind a
page. What a render is, and why the pages are not one, is on
[Renders and recipes](renders-and-recipes.md).

Two folders under the engine's `docs/`, `docs/videos/` and
`docs/articles/`, are not the documentation's: the planner, the state
script and the check leave them alone, and the index lists the
articles alone ([The public folders of the engine](the-public-folders.md)).

## How it works

### Generated, never composed

The documentation is generated and never composed by hand. A page
either mirrors the files that own its topic, or it is derived from
evidence named in several files. A page says which in its
front-matter, as `made: mirrored` or `made: derived`. Nothing on a
page comes from anywhere but the files it names. What those files do
not support is left out and reported, never guessed.

The pages are made from a map, `docs-map.md`. The map lies beside the
owning project's ledger (the file that holds the state of a project,
made at read time). It never lies in `docs/` and is never shown to
the reader. Its header carries only two fields:

- `target`: `engine`, or the project's slug.
- `owner`: the project that owns the documentation.

The map holds a section of reader paths, then one entry per page. An
entry names the page's title, its one line for the index, its kind,
its reader, what it says, its exact inputs, its links, what it must
not say, whether it is mirrored or derived, and its state. Every
field is listed on [Documentation map](../reference/documentation-map.md).

### Two agents under one contract

Two agents make the documentation. An agent here is a subagent: a
separate run of Claude that sees nothing of the conversation and
reads every input from disk itself.

- **The planner** (`docs-planner`) reads the target on disk and writes
  the map. It writes no page.
- **The writer** (`docs-writer`) makes one page. One writer runs per
  page.

The two share their conduct through one contract skill,
`docs-contract`. The contract owns the isolation, the kinds of a page,
the voice and the sentence of a page, and what must never reach a
page.

A writer sees its own entry and the inputs the entry names, and
nothing else. It sees no other page and no other entry of the map.
The links of its page come to it ready to copy: the state script
computes their paths from the page's place and writes them into the
writer's task. A mirrored page is written on a faster model and a
derived page on the session model, chosen by the entry's `made`. The
reason is that a mirrored page leaves the model no room.

### What the planner reads

For the engine, the planner reads:

- `CLAUDE.md`, the core;
- the files under `.claude/reference/`, read on demand;
- the skills under `.claude/skills/`;
- the agents under `.claude/agents/`;
- the settings, `.claude/settings.json`;
- the templates under `templates/`;
- the help header of every script under `scripts/`;
- the owning project's briefs, intent, threads, solution design,
  `decisions.md` and recipes.

Because the planner reads the owning project, the engine's
documentation is made where the forge's own project is cloned beside
the engine. The paths `projects/forge/...` that the pages cite are the
paths of that clone. How the engine and the forge's own project stand
beside each other is on [Projects and the engine](projects-and-the-engine.md).

For a project, the planner reads:

- its briefs, intent and threads;
- the layers below the intent;
- its ledger;
- the indexes of `sources/` and `research/`;
- its recipes;
- whatever those documents point to on disk.

What a project wants documented beyond that is not a setting of its
own.

### One run

One run of `/document` makes the documentation, and it asks nothing.
The reason the run asks nothing is not recorded. How you start a run
is on [Generate the documentation](../use/generate-the-documentation.md).

```mermaid
flowchart TD
    G[git: the map as last committed] -->|previous map, or none| P[Planner writes the map]
    P --> S[State script: hashes, states, one task per stale page]
    S --> R[Pages no entry names are removed]
    S --> W[One writer per task writes its page]
    W --> I[Index script derives docs/README.md]
    I --> C[Check script verifies the pages]
    C -->|a page fails: failure written into its task| W
    C --> L[Ledger remade]
    L --> F[Run report filed in reviews/]
```

1. **The previous map.** The run takes the map of the last run from
   git, as git last committed it. The map's header carries no field
   that changes with a run, so the previous map cannot be named
   there. Such a field would be a certain conflict at a merge.
2. **Plan.** The planner writes the map. It keeps the path of every
   page that still has material and marks a page with no material
   `remove`.
3. **State.** The script `scripts/docs-state.py` computes the state of
   every page and writes one task for every page that is new or must
   be regenerated.
4. **Remove.** The pages listed as `remove` are deleted.
5. **Write.** One writer per task writes its page.
6. **Index.** The script `scripts/docs-index.py` derives the index
   from the map.
7. **Check.** The script `scripts/docs-check.py` verifies the pages.
8. **Record and report.** The owning project's ledger is remade, and
   the run's own report is filed.

### Only the stale pages

A run regenerates only the pages whose inputs changed. This is decided
mechanically, never by judgement, so that a run is cheap and the page
names stay stable.

The state script hashes each entry together with the content of every
input it names. An input may be a whole file or a named part of a
file: a section by its heading, or an item by its ID. A part is hashed
as that part. A change elsewhere in the file therefore leaves the page
as it is.

The rule the pages are made by is hashed with the inputs: the
writer's definition and the contract. A change of that rule
regenerates every page made by the old one. Their whitespace is
normalised before hashing, so that a re-wrap of the rule regenerates
nothing.

A page carries in its front-matter the hash it was made from,
`inputs-hash`. The script compares the two and sets the entry's state:

- `new`: no page at the path.
- `regenerate`: a page exists and its hash differs.
- `keep`: a page exists with the same hash.

### When a page fails the check

The check looks for broken links, long dashes in prose and instance
facts (what names the principal or the machine), among other rules.
When a page fails, the check script writes the failure at the end of
the page's task, as a paragraph that opens `Regeneration:`. The page
is regenerated once, so that its second writer knows what failed. A
page that fails twice is left out of the documentation, its entry
marked `remove`, and the run says so.

### The agents' reports and the run's report

Each agent writes its report to a file of the run. The run's own
report is made from those files. This is so that the report does not
hang on a session (the conversation with Claude in which the command
runs) that may no longer hold them.

What a run cannot place is a finding of the run:

- a fact a page needs and no file owns;
- a matter the map and an owner disagree on;
- a reason a page wants and no file records.

The run files these findings in `reviews/` as a check's report. They
are settled as a check's findings are, by walkthrough (one item per
message, each closed with a verdict by the principal, the person
whose thinking is forged). How a check's report is shaped and settled
is on [The check](the-check.md).

### Only on main

A run is made on `main` only. It refuses a repository that is behind,
diverged from its origin, or whose origin could not be reached. The
reason is that the pages are taken as `ours` at a merge, and that
turns round in the rebase of a save. Pages made on a `main` nobody
compared would silently lose to older ones.

A release never regenerates the documentation on its own judgement.
A release by hand reports the age of the index against the intent's
version and offers `/document`. A release with `--auto` asks once
before anything runs.

### A page is never mended by hand

A page is never edited by hand. The reason is that the next run
writes the page again from its owners, and the mend is gone. Only a
mend in the file that owns the matter survives, and the page takes it
at the next run. How to change what a page says is on
[Change a documentation page](../extend/change-a-documentation-page.md).

### The index answers questions

Every page carries the one question it answers, its line in the
index. The manual `/man` reads the index to answer a need said in
free words. It chooses the pages whose question meets the need and
reads them ([Look up a command, or ask how to do something](../use/look-up-a-command.md)).

## Why

The README was the whole documentation of the engine, and it was
poor as one, since it did three things at once. A page of one topic
can say a thing well. People inside the company and outside it
should understand the forge and use it in full.

Three other shapes were considered and dropped:

- **A recipe per page**, the pages as renders: every page would be a
  recipe to iterate by hand. A recipe is a tool the principal shapes,
  while a page is to come from the project's documents with no hand
  in between. The map replaces the recipes, with one generated entry
  per page.
- **A site or a wiki now**: pages in the repository are readable as
  they stand, without a build, a host or a second place to keep
  current. A site stays possible later over the same pages.
- **A hand-kept file of the philosophy** in the project root: the why
  lives in the brief and the intent already, and a hand-kept copy
  would drift from them. The About pages are derived from those two.

The map lies beside the ledger and not in `docs/`, because a visitor
of the documentation would not understand it. The outlines per kind
of page and the one line per page in the index are fixed, because
the writer's judgement alone does not converge.

## A worked example

A generic entry of a project's map, in the shape the map's template
gives:

```
### docs/use/<job>.md
- title: <Do the job>
- line: How do I do the job?
- kind: how-to
- reader: user
- says: <what the page says, its one topic and nothing beside it>
- inputs:
  10-intent.md#<ID.NNNN>
  <the file that owns the job>
- links:
  `docs/reference/glossary.md`: every term in one line.
- must-not: <what the page must not say of its topic>
- made: mirrored
- state: new
```

On the first run there is no page at `docs/use/<job>.md`, so the state
script sets `new` and writes a task. Because the entry is `mirrored`,
its writer runs on the faster model. The writer reads the one item of
the intent and the owning file, and nothing else, and writes the page
with the hash from its task. On the next run, a change to another item
of the intent leaves the hash as it is, and the entry stays `keep`. A
change to the named item, or to the entry itself, changes the hash,
and the page is regenerated.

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

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
