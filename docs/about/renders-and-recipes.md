---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 8da14763b2448b36
inputs:
  - CLAUDE.md#Document chain
  - templates/recipe.md
  - templates/recipe-readme.md#Instructions
  - projects/forge/10-intent.md#POS.0710
  - projects/forge/10-intent.md#POS.0720
  - projects/forge/10-intent.md#POS.0730
  - projects/forge/10-intent.md#POS.0590
  - projects/forge/10-intent.md#POS.0770
  - projects/forge/10-intent.md#POS.0810
  - projects/forge/10-intent.md#POS.1000
  - projects/forge/10-intent.md#POS.1520
  - projects/forge/10-intent.md#POS.1550
  - projects/forge/10-intent.md#POS.1910
  - projects/forge/10-intent.md#POS.1920
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/10-intent.md#REJ.0160
  - projects/forge/10-intent.md#REJ.0240
  - .claude/skills/publish/SKILL.md
---

# Renders and recipes

A render is an output made for one audience and generated from the
documents of a project, such as a pitch, an executive summary, an
architecture picture or the README of a repository. Its recipe is the
file it is generated from, and the recipe is what you change when the
output should change. This page explains what the two are, how an
output is made from them, and why a render is never edited by hand.
It is written for the user who makes outputs, the extender who adds a
kind of recipe, and the evaluator who wants to know where the truth
of a project lies.

## What it is

The chain is the series of versioned documents of a project (the
brief, the intent and the layers below it), which the principal
composes with Claude. The principal is the person whose thinking is
being forged and who has the final word on all content. A document of
the chain is called an artefact.

A render is generated from artefacts for an audience. It is not part
of the chain and assigns nothing. The artefacts stay the source of
truth, and a render is never edited by hand.

The boundary between the chain and a render is authorship, not
audience. A chain artefact is composed by the principal, with Claude
proposing. A render is generated from artefacts. So an article the
principal writes is a layer of the chain, and its translation is a
render.

A recipe lives in `recipes/<recipe>.md` of a project. It holds in one
file:

- the inputs: the artefacts the render is generated from, one or
  several;
- the audience and the instructions: tone, emphasis, what to omit,
  length, register;
- the format: optional, the file to be made beside the Markdown;
- the template: the literal skeleton of the render, with
  placeholders.

A recipe is a tool, not a record of thinking. It carries a version
and no status. It stays at 0.x while it is iterated, unless the
principal names an integer such as 1.0 or 2.0. The recipe then takes
that number and the count goes on from it (2.1, 2.2). Claude never
proposes an integer. The integer is the principal's own mark and not
an approval, and nothing guards or reads it. The reason is that
approval means something only where someone receives the document,
and a recipe is received by nobody. Like every versioned document, a
recipe keeps its changes in a history companion beside it, and its
date is computed from that history.

Some outputs look like renders and are not:

- **A page of the documentation** is generated from the project's
  documents through the documentation map, with no recipe (see
  [The documentation](the-documentation.md)).
- **A work product** is an output made with work of its own, which
  the principal works with freely (see
  [The work product](the-work-product.md)).
- **The security policy and the code of conduct** in the engine's
  root derive from nothing in the chain (see
  [The security policy and the code of conduct](the-security-policy-and-the-code-of-conduct.md)).

## How it works

### From recipe to render

`/render <recipe>` generates the render from the recipe and its
inputs. The render is overwritten freely and carries no date in its
name. By default it lands in `renders/<recipe>.md`. A recipe's
`output:` line may send it elsewhere, read from the project root. A
path with a leading slash is read from the engine root.

Every render opens with its provenance: the recipe and every input,
each with its version. A render is stale when a version it cites
differs from the current one. The block and the exact definition of
stale are on [Render provenance](../reference/render-provenance.md).

A recipe fixes the structure and what information stands where,
never the wording. A presentation recipe says what belongs on a
slide, not how it is phrased. Each rendering derives the words again
from the current inputs. The reason is that text fixed in the
template would turn the recipe into the render and make the inputs
meaningless. Where a wording must not move (a title, a claim, a fixed
line), the recipe pins it as fixed text, and that text is generated
word for word.

A render may be the input of another render, such as a slide that
cites an architecture picture. The citing recipe then names it among
its inputs, so that provenance and staleness follow the dependency.

### When a render is made again

A render is made again only by a `/release` or by the principal's own
`/render`. Claude never regenerates a render on its own judgement:
it reports that a render is stale and offers to make it. The reason
is that regeneration is stochastic. The same inputs never guarantee
the same words, so a regeneration nobody looked at is an edit of an
outward-facing document that nobody reviewed.

Two light defences stand against this, and neither blocks anything:

- the pinned fixed text of the recipe, described above;
- a `/release` that regenerated renders says in its summary what
  materially changed in them, so that the principal rules on the
  change before the release is committed.

The README and the release notes are regenerated by every release.
Every other render is as stale as the principal lets it be. No check
reports the staleness of a render. The state map of `/forge` shows
it.

### Several languages

A recipe may declare its output languages in a `languages:` line.
The first is the primary language, and the others are translations
of it. `/render` generates the primary render and, in the same run,
translates it into every other language scene for scene and line for
line. Each language gets its own render, `renders/<recipe>.<lang>.md`,
with its own provenance. A translation cites the primary render it
was made from. The reason for translating instead of generating
again is that a second generation would choose the quotes, the beats
and the cut again, and differently.

### Markdown first, two steps to a file

Everything the forge produces is Markdown, renders included. A
presentation is a `.md` that says what is on each slide. A picture
takes the format its recipe names, which is the principal's choice
recipe by recipe:

- **mermaid**: the diagram stands inside the Markdown;
- **`png`**: the renderer draws the picture itself in the render's
  run, beside a render that carries the provenance and a link to the
  picture. The recipe states the width in pixels, and the height
  follows the content.

The Markdown render stays the one source of truth. A file made from
it is an output of second order. It is made again at will and never
edited by hand.

An output is made in two steps, each with its own command. The steps
are divided by cost, so that the expensive conversion runs as seldom
as possible.

1. **The plain file.** `/render` makes the Markdown and, where the
   recipe's Format section names a format, the plain file beside it
   through pandoc. This step is deterministic and cheap, and it is
   repeated freely. A screenplay is turned into a video or into the
   events of its player through `scripts/md2video.py` instead (see
   [The screenplay and its player](the-screenplay-and-its-player.md)).
2. **The designed file.** `/publish` makes the designed `.pptx` or
   `.docx` through a model and its document skills, into
   `published/`. It runs only on the principal's command, never by
   `/render`, by `/release` or on Claude's own judgement. It makes a
   file and sends nothing anywhere.

A screenplay and a `png` picture have no designed step. A recipe that
names no format ends at the Markdown.

`/publish` takes the render as it lies on disk and never renders. The
reason is that a render is made by a model and is never the same
twice, so a second rendering would publish a text the principal has
not read. Where the render is stale, `/publish` names the version
that differs before anything runs, and the principal decides whether
to publish as it is or to render first.

Beside the designed file `/publish` writes its companion,
`published/<recipe>.md`, which holds its provenance:

- `project`;
- `file`: the name of the published file;
- `recipe`: with its version;
- `render`: the date the render was generated and the input versions
  of its provenance;
- `model`;
- `published`: the date.

Whether the published file is current or stale is not written in the
companion. The ledger computes it from the date the render was
generated. The ledger is the generated file that holds the state of a
project. A failed run writes no companion.

The plain file and the published file are kept in git like any
render output. A stale published file is reported, never made again
without the principal's command.

```mermaid
flowchart LR
  A[artefacts of the chain] --> R[recipe]
  R -->|/render| M[render, Markdown]
  M -->|/render, pandoc| P[plain file]
  M -->|/publish, a model| D[designed file]
  D --- C[companion with provenance]
```

### The principal's own files

In `renders/` and `published/` the forge owns only the files its
recipes name:

- the render and its translations;
- the plain file;
- the designed file and its companion.

Any other file there is the principal's own, made by hand from the
forge's files. Examples are a copy under a new name that he edits, a
PDF saved from a word processor or a presentation program, or an HTML
of a diagram. Such a file is kept in git beside the forge's files. It
has no companion, no row in the ledger and no check, and the forge
never reads, overwrites or raises it. A file of the forge stays
untouched by hand: what is to change in it is copied first. The
reason for this arrangement is not recorded.

### The README and the release notes

Every project has a README. A thought project also has release notes.
Both are renders of the project's own recipes, `recipes/readme.md`
and `recipes/release-notes.md`, whose `output:` places them in the
project root. Every `/release` of the project regenerates both after
its check.

The README presents the project to someone meeting its repository for
the first time, and it stands alone. It carries what the thing is,
what one gets, how to start, where it stands and where the
documentation is. Every claim in it is derived from its inputs. A
README closes with a short section saying it is a render, followed by
a fixed sentence that names what runs the project.

The release notes are a log of releases, not a story. They hold one
section per release, newest first, with fixed groups in a fixed order
and one sentence per change from the reader's side. The sections are
derived from the history records since the previous release. What the
reader must do is never derived: it is written with the change and
carried into the release notes word for word. The reason given is
that a reader wants to see plainly what was added, changed and
removed.

A library has a README only. The reason is that release notes are
derived from the history of an intent, which a library does not
have.

The forge's own project uses the same mechanism for the engine. Its
recipes send the README, the release notes and CONTRIBUTING into the
engine root by their `output:` (see
[Projects and the engine](projects-and-the-engine.md)).

### Recipes by genre

A recipe may be composed by genre through `/recipe <genre>`. Each
genre has one definition with its questions and a skeleton that
extends the base recipe shape, never replaces it. The genres are:

- `presentation`: a deck, slide by slide, turned into a PowerPoint
  file;
- `readme`;
- `release-notes`;
- `screenplay`;
- `user-stories-export`.

How a recipe is composed is on
[Compose a recipe](../use/compose-a-recipe.md).

## Why

- **Never edited by hand.** The artefacts are the source of truth,
  and a render carries no content of its own. Fixes go into the
  recipe or the inputs, and the render is generated again.
- **The recipe is loose.** Fixing the words would make the recipe the
  render and the inputs meaningless.
- **No status on a recipe.** A recipe is received by nobody, so
  approval means nothing for it.
- **Regenerated only on the principal's word or by a release.**
  Regeneration is stochastic, and every regeneration is an edit of an
  outward-facing document.
- **Two steps.** The conversion through a model is expensive, so it
  runs only when the principal asks for it.
- **Translated, not generated again.** A second generation would cut
  differently.
- **A work product is no render.** Stretching the render to cover it
  was weighed and dropped. It would have cost the rule that a render
  is never edited by hand.
- **The policy and the code of conduct are no render.** A policy
  derived from the design stays true only when it is rendered again,
  and a release renders the documentation again, not a policy. A
  standard that is adopted is worth exactly its unchanged text.
- **A page of the documentation is no render.** A recipe per page was
  considered and dropped. Eighty pages would mean eighty recipes to
  iterate by hand. A recipe is a tool the principal shapes, while a
  page is to come from the project's documents with no hand in
  between. The documentation map replaces the recipes, with one
  generated entry per page.
- **No stale-only rendering at the save.** A design was rejected in
  which `/save` regenerated only the renders whose recipe or input had
  moved in that save, with a mark in the ledger for a render skipped on
  the principal's word. It would have spared perhaps a third of the
  engine's saves. It would have added a staleness state that `/save`,
  `/forge` and `/check` must all read alike. The shape that was kept,
  in which a save regenerates nothing and a release does, spares all
  of that work and adds nothing.

## A worked example

A generic recipe for a one-page summary of a project with the
placeholder slug `example-project`, following `templates/recipe.md`:

```markdown
---
project: example-project
purpose: summary
audience: colleagues who have not followed the project
version: 0.3
languages: en, cs
---

# Recipe — summary

<!-- Shape: templates/recipe.md -->

## Inputs
- 10-intent.md

## Instructions
- One page, plain and direct; the problem, the direction and what is
  asked of the reader.
- Omit the open threads.
- Fixed text, verbatim: the title "Summary of the project".

## Format
- Format: docx
- Plain file, made by `/render` through pandoc: reference none, page
  size A4.
- Published file, made by `/publish` through a model: template none,
  model <name>.

## Template
# Summary of the project

<one paragraph: the problem>

<one paragraph: the direction>

<a short list: what is asked of the reader>
```

`/render summary` would make `renders/summary.en.md` and its
translation `renders/summary.cs.md`, each opening with its provenance,
and a plain `.docx` beside each. Only the principal's `/publish
summary` would make the designed file in `published/`, with its
companion. How a render is generated is on
[Render an output](../use/render-an-output.md), and the designed file
on [Publish a designed file](../use/publish-a-designed-file.md).

## See also

- [Compose a recipe](../use/compose-a-recipe.md): composing a recipe.
- [Render an output](../use/render-an-output.md): generating a render.
- [Publish a designed file](../use/publish-a-designed-file.md): the
  designed file.
- [The screenplay and its player](the-screenplay-and-its-player.md):
  the screenplay and its two formats.
- [The public folders of the engine](the-public-folders.md): where a
  project's file is made public.
- [The work product](the-work-product.md): the output that is not a
  render.
- [Projects and the engine](projects-and-the-engine.md): the forge's
  own project, whose root renders land in the engine.
- [Render provenance](../reference/render-provenance.md): the
  provenance block and the definition of stale.
- [The documentation](the-documentation.md): the pages, generated
  without a recipe.
- [The security policy and the code of conduct](the-security-policy-and-the-code-of-conduct.md):
  the two fixed files of the root, which are no render either.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
