---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: c5fcab023b5bfa33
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

The documentation of a project is a set of pages of one topic each in
`docs/`, with an index that names each reader's path through them.
This page explains what the documentation holds, who reads it, how one
run of the documentation command makes it, and why it is generated
rather than written. It is for the user of the forge, for the extender
who adds to it and for the evaluator who wants to understand it.

## What it is

The documentation is a set of pages kept with the project. The pages
are readable where the project is published and in a clone. An index,
`docs/README.md`, lists every page and names each reader's path
through them.

The documentation has three readers, in this order of weight:

1. **The user**: he clones the thing and works with it.
2. **The extender**: he adds to it, such as an artefact, a lens, a
   persona, a check, a command or a script.
3. **The evaluator**: he never runs it and wants to understand what it
   is and how it works. He gets the concept pages and nothing made for
   him alone.

The reason for this order is not recorded.

The pages stand in five sections, one directory each, ordered by the
reader's journey and the same for every project:

- **Start** (`docs/start/`): what the thing is, what must be on the
  machine, the first setup, the first result.
- **Use** (`docs/use/`): one page per job the thing has a command or a
  procedure for.
- **About** (`docs/about/`): one page per concept and per kind of
  artefact or part, the reasons included.
- **Extend** (`docs/extend/`): what it is made of, how a change is
  made, proved and recorded, one page per kind of addition.
- **Reference** (`docs/reference/`): the commands, the rosters, the
  conventions, the layout, the scripts, the templates, a
  [Glossary](../reference/glossary.md). It mirrors its owners and never
  explains.

A section or a page with no material is left out, never left empty. A
project that is not installed has no install page, and that is no gap.

Each page has one kind, and the kind says what content belongs on it:

- **A how-to**: what the person does and what he sees, never the
  reasons.
- **An explanation**: what a thing is, how it works and why it is so,
  never a procedure and never a listing.
- **A reference**: facts in the structure of what it mirrors, never an
  explanation.

One rule of the forge has one home page: the page whose kind and topic
it is. Every other page that touches the rule says one sentence and
links to the home page. The same matter written on two pages is a
defect of the plan, not of the writer. Every page is reached from at
least one other page. The index is not the only way in.

The pages are written in the project's language, as its artefacts are.
The README stays English. Which language each kind of document carries
is told on [Languages](languages.md).

Two folders under the engine's `docs/` are not the documentation's:
`docs/videos/` and `docs/articles/` are left alone by the planner, the
state script and the check, and the index lists the articles alone
(see [The public folders of the engine](the-public-folders.md)).

## How it works

### Generated, never composed by hand

Every page is generated from the project's documents. A page either
mirrors the files that own its topic, or is derived from evidence
named in several files. Its front-matter says which (`made: mirrored`
or `made: derived`) and names its inputs. Nothing on a page comes from
anywhere but those inputs. What they do not support is left out and
reported, never guessed.

A page is never mended by hand. The next run writes the page again
from its owners, and the mend is gone. Only a mend in the file that
owns the matter survives, and the page takes it at the next run. How
such a change is made is told on
[Change a documentation page](../extend/change-a-documentation-page.md).

A page is not a render: no recipe stands behind it, and `/render`
does not make it. What a render is, and why the pages are not one, is
told on [Renders and recipes](renders-and-recipes.md).

### The map

The pages are made from a map: the documentation map, `docs-map.md`,
one entry per page with everything that page is made from. It lies
beside the owning project's ledger (the file that holds the project's
state, made at read time), never in `docs/`. The reader of the
documentation never sees it. Its header carries only its target
(`engine` or the project's slug) and its owner. Every field of an
entry is told on [Documentation map](../reference/documentation-map.md).

The header carries no field that changes with a run. So a run takes
the previous map as git last committed it.

### Two agents under one contract

Two agents make the documentation. Each is a subagent: an agent of
Claude that runs on its own, sees nothing of the conversation and
reads every input from disk. They share one contract, the skill
`.claude/skills/docs-contract/SKILL.md`. The contract holds their
isolation, the kinds of a page, the voice and the sentence of a page,
and what never reaches a page.

- **The planner** (`.claude/agents/docs-planner.md`) reads the target
  on disk and writes the map. It writes no page.
- **The writer** (`.claude/agents/docs-writer.md`) makes one page. One
  writer runs per page. It sees its own entry of the map and the inputs
  the entry names, and nothing else: no other page and no other entry.
  The paths of the page's links are computed by the state script and
  handed to it ready to copy.

A mirrored page is written on a faster model. A derived page is
written on the model the rest of the forge runs on. The reason: a
mirrored page leaves the model no room. The choice is made by the
page's entry, never per run.

### What the planner reads

For the engine, the planner reads:

- `CLAUDE.md` (the core) and the files under `.claude/reference/`
  (the files read on demand);
- every skill under `.claude/skills/` and every agent under
  `.claude/agents/`;
- `.claude/settings.json`;
- every template under `templates/`;
- the help header of every script under `scripts/`;
- in the owning project: the briefs, the intent, the threads, the
  solution design, the decisions and the recipes.

The owning project of the engine is the forge's own project. So the
engine's documentation is made where that project is cloned beside the
engine. The paths `projects/forge/...` the pages cite are the paths of
that clone. How the engine and that project stand to each other is
told on [Projects and the engine](projects-and-the-engine.md).

For a project, the planner reads:

- its briefs, its intent and its threads;
- the layers below the intent and its ledger;
- the indexes of `sources/` and `research/`;
- its recipes;
- whatever those documents point to on disk.

What a project wants documented beyond that is not a setting of its
own.

The planner never reads the renders or the README of the target. They
are outputs, not owners.

### One run

One run of `/document` (bare for the engine, with a slug for a
project) makes the documentation. It asks nothing. The reason it asks
nothing is not recorded. Running it is told on
[Generate the documentation](../use/generate-the-documentation.md).

```mermaid
flowchart TD
    G["previous map, taken from git"] --> P["planner writes the map"]
    P --> S["state script: hashes the inputs, sets each page's state, writes one task per stale page"]
    S --> W["writers: one page each, from its task"]
    W --> I["index script derives docs/README.md"]
    I --> C["check script scans the pages"]
    C --> R["report: pages new, regenerated, kept, removed; what could not be placed filed in reviews/"]
```

A run regenerates only the pages whose inputs changed. The state
script (`scripts/docs-state.py`) decides it mechanically, never by
judgement. It hashes each entry together with the content of every
input the entry names. An input that names a part of a file (a section
by its heading, an item by its ID) is hashed as that part alone. So a
change elsewhere in the file leaves the page as it is. The rule the
pages are made by (the writer's definition and the contract) is hashed
with the inputs, its whitespace normalised. So a change of the rule
regenerates every page made by the old one, and a re-wrap of the rule
regenerates nothing. The page carries the hash it was made from in its
front-matter, `inputs-hash`, and the script compares the two.

A run is made on `main` only. It refuses a repository that is behind
or diverged from its origin, or whose origin could not be reached. At
a merge the pages are taken as `ours`, and that turns round in the
rebase of a save. So pages made on a `main` nobody compared would
silently lose to older ones.

A release never regenerates the documentation on its own judgement.
Run by hand, a release reports the age of the index against the
intent's version and offers `/document`. Run with `--auto`, it asks
once before anything runs.

### What a run cannot place

Some matters a run cannot place:

- a fact a page needs and no file owns;
- a matter the map and an owner disagree on;
- a reason a page wants and no file records.

Each is a finding of the run. It is filed in `reviews/` as a check's
report, named `reviews/YYYY-MM-DD-check-documentation.md`. It is
settled as a check's findings are: by walkthrough (one item at a time,
each with the verdict of the principal, the person whose thinking is
forged). A mend lands in the owning file, never on a page. How a check
reports and is settled is told on [The check](the-check.md).

### The index and the manual

The index is also what the manual reads. Every page carries the one
question it answers, and the index lists those questions. So `/man`
with a need said in free words reads the index, chooses the pages
whose question meets the need and answers from them (see
[Look up a command, or ask how to do something](../use/look-up-a-command.md)).

## Why

The README was the whole documentation of the engine, and poor as one:
it was three things at once. A page of one topic can say a thing well.
People inside the company and outside it should understand the forge
and use it in full.

The pages are generated. So a page cannot drift from what it mirrors.

A run regenerates only what changed. So a run is cheap, and the page
names stay stable.

An input is named by its part. The reason: the body of a whole file
changes at every round, and hashing the whole would regenerate a page
that cites one item for every change to any other. The cost is that a
moved heading or a renumbered item loses the part and regenerates the
page, which is the safe side.

The writer works to a fixed outline for each kind of page, and the
index takes a one-line question per page. The reason: the writer's own
judgement does not converge.

The map lies beside the ledger and not in `docs/`. The reason: a
visitor of the documentation would not understand it.

The index is named `README.md`. The reason: GitHub shows a directory's
README as its front page.

The previous map comes from git. The reason: a field in the header
that changes with every run is a certain conflict.

What a run cannot place is filed as a finding. The reason: the
documentation finds what no other check does.

Three other shapes were considered and dropped:

- **A recipe per page.** Every page would need a recipe to iterate by
  hand. A recipe is a tool the principal shapes, while a page is to
  come from the project's documents with no hand in between. The map
  replaces the recipes, with one generated entry per page.
- **A site or a wiki now.** GitHub shows Markdown pages and the README
  of a directory as they stand. So pages in the repository are readable
  without a build, a host or a second place to keep current. A site
  stays possible later over the same pages.
- **A hand-kept file of the philosophy in the project root.** The why
  lives in the brief and the intent already, and a hand-kept copy would
  drift from them. The About pages are derived from those two, and the
  pitch stays a render.

## A worked example

A generic entry of the map, in the shape of the skeleton
`templates/docs-map.md`, for a concept page of an invented project:

```
### docs/about/<concept>.md
- title: <Concept>
- line: What is <concept>, and why does the project have it?
- kind: explanation
- reader: user, evaluator
- says: What <concept> is, how it works and why it is so.
- inputs:
  10-intent.md#<item ID>
  20-<layer>.md#<Heading>
- links:
  `docs/reference/glossary.md`: every term in one line.
- must-not: no content of a real project.
- made: derived
- evidence: what <concept> is from the layer's section; the reason from the intent's item.
- state: new
```

The state script hashes this entry together with the one item of the
intent and the one section of the layer. A change to one of those, to
the entry itself or to the rule the pages are made by marks the page
`regenerate`. A change elsewhere in the intent leaves the page as it
is. The writer gets one task file with this entry, the hash to carry
and the link to the glossary, its path already computed from the
page's place.

## See also

- [Generate the documentation](../use/generate-the-documentation.md):
  running `/document`.
- [Change a documentation page](../extend/change-a-documentation-page.md):
  changing a page through its owners.
- [Documentation map](../reference/documentation-map.md): the map's
  entry and the page's front-matter, field by field.
- [Renders and recipes](renders-and-recipes.md): the renders, which
  the pages are not.
- [The check](the-check.md): the check, whose report shape and settling
  the documentation run borrows.
- [The public folders of the engine](the-public-folders.md): the two
  folders under `docs/` that the documentation leaves alone.
- [Projects and the engine](projects-and-the-engine.md): the forge's
  own project, cloned beside the engine by whoever develops it.
- [Languages](languages.md): which language each kind of document
  carries, the pages among them.
- [Look up a command, or ask how to do something](../use/look-up-a-command.md):
  the manual that reads the index to answer a question.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
