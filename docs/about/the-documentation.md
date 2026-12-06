---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 8a1757808982d5b9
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

The documentation of a project is a set of pages in `docs/`, one
topic each, with an index that names each reader's path through them.
This page explains what the documentation is, who reads it, how one
run makes it and why it is generated rather than written by hand. It
is for anyone who uses the forge, extends it or wants to judge it.
Every term of the forge it uses is defined in one line in the
[Glossary](../reference/glossary.md).

## What it is

The pages live in `docs/` of the engine root or of a project. The
index is `docs/README.md`. It lists every page with the one question
the page answers, and it names a path for each reader: a few pages in
the order that reader reads them.

There are three readers, in this order of weight:

- the user: he clones the forge and forges his own thinking in it;
- the extender: he adds an artefact, a lens, a persona, a genre, a
  check, a command or a script;
- the evaluator: he never runs the forge and wants to understand what
  it is and how it works. He gets the concept pages and nothing made
  for him alone.

The reason for this order is not recorded.

The pages stand in five sections, by the reader's journey:

- `start/`: what the thing is, what must be on the machine, the first
  setup and the first result;
- `use/`: one page per job the thing has a command or a procedure for;
- `about/`: one page per concept and per kind of artefact or part, the
  reasons included;
- `extend/`: what the thing is made of, how a change is made, proved
  and recorded, one page per kind of addition;
- `reference/`: the commands, the rosters, the conventions, the
  layout, the scripts, the templates and a glossary.

A section or a page with no material is left out, never left empty. A
project that is not installed has no install page, and that is no
gap.

Each page is of one kind, and the kind says what content belongs on
it:

- a how-to: what the person does and what he sees, never the reasons;
- an explanation: what a thing is, how it works and why, never a
  procedure and never a listing;
- a reference: facts in the structure of what it mirrors, never an
  explanation.

One rule of the forge has one home page: the page whose kind and
topic it is. Every other page that touches the rule says one sentence
and links to that home page. The same matter written on two pages is
a defect of the plan, not of the writer. Every page is reached from at
least one other page, so the index is not the only way in.

The pages are written in the project's language, as its artefacts
are. The README stays English. Which language each kind of document
carries is said on [Languages](languages.md).

The two public folders under `docs/` (`docs/videos/` and
`docs/articles/`) are not the documentation's: the planner, the state
script and the check leave them alone, and the index lists the
articles only, as described on
[The public folders of the engine](the-public-folders.md).

The index has a second reader besides people. The manual `/man`,
asked a need in free words, reads the index and chooses the pages
whose question meets the need. This works because every page carries
the one question it answers. How to ask it is on
[Look up a command, or ask how to do something](../use/look-up-a-command.md).

## How it works

The documentation is generated and never composed by hand. A page
either mirrors the files that own its topic, or it is derived from
named evidence in several files; its front-matter says which. A
mirrored page restates its owners in the reader's words. A derived
page puts together what no single file says, by a reasoning its entry
names. No page is invented.

### The map

The pages are made from a map, `docs-map.md`. It lies beside the
owning project's ledger (the file that holds the state of the
project, made at read time), never in `docs/`. It is never shown to
the reader. Its header carries only its target (`engine` or the
project's slug) and its owner. It holds a Paths section with each
reader's path, and one entry per page: the title, the one line for
the index, the kind, the reader, what the page says, its inputs, its
links, what it must not say, whether it is mirrored or derived with
the evidence, and its state. The map's entry and the page's
front-matter are described field by field on
[Documentation map](../reference/documentation-map.md).

### Two agents, one contract

Two agents make the documentation. Each is a subagent: a separate run
of Claude that sees nothing of the conversation and reads every input
from disk itself.

- The planner reads the target on disk and writes the map. It writes
  no page.
- A writer makes one page. There is one writer per page, and each sees
  its own entry and the inputs the entry names, nothing else.

The two share one contract. It holds their conduct and isolation, the
kinds of a page, the voice and the sentence of a page, and what must
never reach a page. A writer of a mirrored page runs on a faster
model, and a writer of a derived page runs on the same model as the
planner and the rest of the forge. Because a mirrored page leaves the
model no room, the faster model is enough for it. The choice is made
by the entry's `made` field, never per run.

What the planner reads depends on the target. For the engine it reads:

- the core instructions, `CLAUDE.md`, and the files under
  `.claude/reference/` that are read on demand;
- the skills, the agents and the settings;
- the templates and the help header of every script;
- in the owning project `projects/forge`: the briefs, the intent, the
  threads, the solution design, the decisions and the recipes.

For that reason the engine's documentation is made where the forge's
own project is cloned beside the engine. The paths
`projects/forge/...` that the pages cite are the paths of that clone.
How the two repositories stand to each other is on
[Projects and the engine](projects-and-the-engine.md).

For a project the planner reads its briefs, intent and threads, the
layers below the intent, its ledger, the indexes of `sources/` and
`research/`, its recipes, and whatever those documents point to on
disk. What a project wants documented beyond that is not a setting of
its own.

The planner never reads the renders or the README of the target.
These are outputs, not owners.

### One run

One run of `/document` goes as the diagram shows. How to start it is
on [Generate the documentation](../use/generate-the-documentation.md).

```mermaid
flowchart TD
    G[git: the map as last committed] -->|previous map| P[planner agent]
    P -->|writes| M[docs-map.md beside the ledger]
    M --> S[state script: hashes, states, tasks]
    S -->|one task per new or stale page| W[writer agents, one per page]
    W -->|pages and reports| D[docs/]
    D --> I[index script: docs/README.md]
    I --> C[check script]
    C -->|a failure written into the task| W
    C --> R[the run's report, filed in reviews/]
```

1. The previous map is taken from git, as git last committed it. It
   comes from git because the map's header carries no field that
   changes with a run.
2. The planner writes the new map.
3. The state script `scripts/docs-state.py` computes the state of
   every page and writes a task file for each page that is new or
   stale. A task carries the entry verbatim and the links of the page,
   their paths computed by the script, ready to copy.
4. Pages that have no entry any more are removed.
5. One writer per task makes its page and writes its report to a file
   of the run.
6. The index script derives `docs/README.md` from the map.
7. The check script `scripts/docs-check.py` checks the pages: every
   entry has its page, every link resolves, there is no long dash in
   prose and no instance fact. It writes the failures of a page into
   that page's task, so that the second writer knows what failed. A
   failing page is regenerated once. A page that fails twice is left
   out of the documentation, never mended by hand.
8. The ledger is remade, and the run's own report is made from the
   agents' report files.

The agents' reports are files, so that the run's report does not hang
on a session that may no longer hold them. The session is the
conversation with Claude in which the command runs.

### What makes a page stale

A run regenerates only the pages whose inputs changed. The state is
computed from content hashes, never judged. An input is hashed as the
part of the file the entry names: a section by its heading, or an
item by its ID. A change elsewhere in the same file leaves the page as
it is.

The rule the pages are made by is hashed with the inputs. That rule is
the writer's definition and the contract. Their whitespace is
normalised before hashing, so that a re-wrap of the rule regenerates
nothing. A real change of the rule regenerates every page made by the
old one.

### Where a run may happen

A run is made on `main` only. It refuses a repository that is behind
or diverged from its origin, or whose origin could not be reached. At
a merge the pages are taken as `ours`, that is, this side's copy wins.
In the rebase of a save that turns round. A fresh page made on a
`main` nobody compared would then silently lose to an older one.

A release does not regenerate the documentation on its own judgement.
Run by hand, it reports the age of the index against the version of
the intent and offers `/document`. With `--auto` it asks once before
anything runs.

### Mends and findings

A page is never mended by hand. Because the next run writes the page
again from its owners, a mend on the page is gone. Only a mend in the
file that owns the matter survives, and the page takes it at the next
run. How a page is changed through its owners is on
[Change a documentation page](../extend/change-a-documentation-page.md).

What a run cannot place is a finding of the run:

- a fact with no owner;
- a matter the map and an owner disagree on;
- a reason a page wants and no file records.

The run files these in `reviews/` as a check's report. They are settled
as a check's findings are, by walkthrough: one finding at a time, each
put to the principal (the person whose thinking is forged) for a
verdict. A reason that no file records is never written on a page.
The page says that the reason is not recorded, and the reason reaches
the page only once it is written into the intent. How a check's report
is shaped and settled is on [The check](the-check.md).

### A worked example

A generic entry of the map, for a how-to of one command, could read:

```
### docs/use/<job>.md
- title: <The job, in the reader's words>
- line: How do I <do the job>?
- kind: how-to
- reader: user
- says: <what the page says: the command as it is typed, what happens, what the person sees>
- inputs:
  .claude/skills/<command>/SKILL.md
  10-intent.md#<item ID>
- links:
  `docs/reference/glossary.md`: every term of the forge in one line.
- must-not: <what the page must not say of its topic>
- made: mirrored
- state: new
```

At the first run no page lies at `docs/use/<job>.md`, so the state
script marks the entry `new` and writes a task. A writer on the faster
model reads the skill file and the one named item of the intent, and
writes the page with the hash of its inputs in its front-matter. At a
later run where only another item of the intent changed, the hash is
the same and the entry is `keep`. Where the named item or the skill
file changed, the hash differs and the entry is `regenerate`.

## Why

The README was the whole documentation of the engine and was poor as
one, because it did three things at once. A page of one topic can say
a thing well. People both close to the forge and outside it should
understand it and use it in full.

The documentation is generated so that a page cannot drift from what
it mirrors. Only stale pages are made again, decided mechanically,
so that a run is cheap and the page names stay stable.

Some ways were weighed and not taken:

- A recipe per page, the pages as renders of `/render`. A recipe is a
  tool the principal shapes by hand, while a page is to come from the
  project's documents with no hand in between. The map replaces the
  recipes, with one generated entry per page. How renders and recipes
  work is on [Renders and recipes](renders-and-recipes.md).
- A site or a wiki now. GitHub shows Markdown pages and the README of
  a directory as they stand. Pages in the repository are therefore
  readable without a build, a host or a second place to keep current.
  A site stays possible later over the same pages.
- A hand-kept file of the philosophy in the project root. The why
  lives in the brief and the intent already, and a hand-kept copy
  would drift from them. The `about/` pages are derived from those
  two.

Other choices of the design, with their reasons:

- The index is named `README.md`, because GitHub shows a directory's
  README as its front page.
- The map lies beside the ledger and not in `docs/`, because a visitor
  of the documentation would not understand it.
- Inputs are named parts of files rather than whole files, because a
  page citing one item would otherwise be regenerated for every change
  to every other. The cost is that a moved heading or a renumbered ID
  regenerates the page, which is the safe side.
- The rule is hashed with the inputs rather than forced by a switch,
  so that the state stays computed, never judged. The cost is that a
  change of the writer's definition or the contract regenerates every
  page.
- Each kind of page has a fixed outline rather than leaving it to the
  writer's judgement, because the writer's judgement does not
  converge.
- The map's header carries no field that changes with a run, because
  such a field is a certain conflict in git. The previous map is
  therefore taken from git.

A run asks nothing once it starts. The reason is not recorded.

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

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
