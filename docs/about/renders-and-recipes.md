---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 8b2e54fc2e0bd479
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
  - .claude/skills/render/SKILL.md
  - projects/forge/10-intent.md#POS.1540
---

# Renders and recipes

A render is an output for one audience that Claude generates from the
documents of a project, such as a pitch, an executive summary, a
picture of an architecture or the project's README. This page
explains what a render and its recipe are, how an output is made from
them, and why a render is never edited by hand. It is written for
anyone who uses the forge, extends it or wants to understand how it
works. The principal (the person whose thinking is forged and who has
the final word on every document) composes the recipe, and Claude
generates the render from it.

## What it is

A **render** is an audience-specific output generated from the chain
(the versioned documents of a project, from the brief and the intent
downward). Examples are a pitch for a group, an architecture picture,
an executive summary and the repository README. Every term of the
forge has one line in the [Glossary](../reference/glossary.md).

A render is never edited by hand. What is changed instead is its
**recipe**, the file `recipes/<recipe>.md`. A recipe holds in one
versioned file:

- the inputs: the artefacts the render is generated from, one or
  several;
- the audience and the purpose;
- the instructions: tone, emphasis, what to leave out, length and
  register;
- the template: the literal skeleton of the render, with
  placeholders;
- optionally a format: the kind of file made from the render beyond
  the Markdown.

How a recipe is written is shown in
[Compose a recipe](../use/compose-a-recipe.md). How a render is
generated from it is shown in
[Render an output](../use/render-an-output.md).

A render assigns nothing and is not part of the chain. The artefacts
stay the one source of truth.

The boundary between an artefact of the chain and a render is
authorship, not audience. An artefact of the chain is composed by the
principal, with Claude proposing. A render is generated from
artefacts. So an article the principal writes himself is a layer of
the chain, and its translation is a render.

Three kinds of output are not renders:

- A page of the documentation. It is generated from the project's
  documents without a recipe, as [The documentation](the-documentation.md)
  explains.
- A work product. It is a result of Claude's work that the principal
  asked for, such as a model or an analysis, which adds work of its
  own and is handed over as a result of the project. It is described
  in [The work product](the-work-product.md).
- The security policy and the code of conduct of the engine's root.
  They derive from nothing in the chain, as
  [The security policy and the code of conduct](the-security-policy-and-the-code-of-conduct.md)
  explains.

## How it works

### A recipe is a tool

A recipe carries a version in its front-matter and no status. It stays
at 0.x while it is iterated. When the principal names an integer, such
as 1.0 or 2.0, the recipe takes it and the count goes on from there
(2.1, 2.2). Claude never proposes such a number. The integer means
nothing beyond the principal's own mark, and nothing guards or reads
it. Like every versioned document, a recipe keeps its history in a
companion file beside it.

A recipe is deliberately loose. Its template fixes the structure and
what information appears where, never the wording. A presentation
recipe says what belongs on a slide, not its phrasing. Each rendering
derives the words again from the current inputs.

A recipe may pin load-bearing wording as fixed text, such as a title,
a claim or a fixed line. What is pinned is regenerated word for word,
and everything else is derived freely.

A render may itself be an input of another render, such as a slide
deck citing an architecture picture. The citing recipe must declare it
among its inputs.

### Genres

A recipe may be composed by genre. A genre has one definition carrying
the questions to ask, and a skeleton of its own that extends the base
recipe shape and never replaces it. The genres are:

- `presentation`: a deck, slide by slide, whose render becomes a
  PowerPoint file;
- `readme`: the README of a project;
- `release-notes`: the log of a project's releases;
- `screenplay`: a script that becomes a video or the events of a
  player, described in
  [The screenplay and its player](the-screenplay-and-its-player.md);
- `user-stories-export`;
- `sad-impact`.

### Every project's README and release notes are renders

Every project has a README, and a thought project also has release
notes. Both are renders of the project's own recipes,
`recipes/readme.md` and `recipes/release-notes.md`, written into the
project root. Every release of the project regenerates both. A library
has a README only, because release notes are derived from the history
of an intent and a library has none.

A README presents the project to someone meeting its repository for
the first time. It says what the thing is, what one gets, how to
start, where it stands and where the documentation is. Release notes
are a log of releases, newest first, one sentence per change from the
reader's side.

A recipe's `output:` line may send a render out of the project. The
forge's own project sends its README, release notes and CONTRIBUTING
into the engine root this way, as
[Projects and the engine](projects-and-the-engine.md) describes.

### Provenance and staleness

Every render opens with its provenance: a front-matter that names the
project, the recipe with its version, the date it was generated and
every input with its version. An input without a version of its own is
cited by path alone. The exact block and the definition of stale are
given in [Render provenance](../reference/render-provenance.md).

A render is **stale** when a version it cites differs from the current
version of that file, or when a cited file no longer exists.

A render is regenerated only on the principal's explicit command or by
a release. Claude never regenerates a render on its own judgement. It
reports that a render is stale and offers to regenerate it. A release
regenerates the README and the release notes. Every other render stays
as stale as the principal lets it be. No check reports staleness: the
state map of `/forge` shows it.

### Several languages

A recipe may declare several languages in its `languages:` line. The
first is the primary language, and the others are translations of it.
In the same run, Claude generates the primary render and then
translates it into every other language, scene for scene and line for
line. Each language gets its own render, `renders/<recipe>.<lang>.md`,
with its own provenance. A translation names the primary render it was
made from.

### Everything is Markdown

Everything the forge produces is Markdown, renders included. A
presentation is a Markdown file saying what is on each slide.

A picture comes in the format its recipe names, recipe by recipe:

- mermaid: a diagram written inside the Markdown;
- `png`: a picture file. The isolated run that writes the render
  writes the drawing code, and Claude runs it. The picture lands
  beside the render, and the Markdown render carries only the
  provenance and a link to the picture.

### Two steps, divided by cost

An output is made in two steps, each with its own command.

```mermaid
flowchart LR
  A[Artefacts of the chain] --> R[Recipe]
  R -->|/render| M[Markdown render]
  M -->|/render, where the recipe names a format| P[Plain file]
  M -->|/publish, on the principal's command| D[Designed file]
  D --- C[Companion with its provenance]
```

1. `/render` makes the Markdown render and, where the recipe's Format
   section names a format, the plain file beside it. The plain file is
   made by pandoc for a document or a deck, or by the screenplay script
   for a video or a player. This step is cheap and repeated freely.
2. `/publish` makes the designed file through a model into
   `published/`. It runs only on the principal's command, never by
   `/render`, never by a release and never on Claude's own judgement.
   It makes a file and sends nothing anywhere. Beside the designed
   file it writes a companion, `published/<recipe>.md`, which records
   the file, the recipe and its version, the render's date and input
   versions, the model and the date of publishing. How it runs is
   shown in [Publish a designed file](../use/publish-a-designed-file.md).

A screenplay and a picture have no designed step. A recipe without a
Format section ends at the Markdown.

The plain file and the designed file are tracked in git like any
render and are never edited by hand. The Markdown render stays the
source of truth.

A recipe's `output:` may also send the file a Format makes, such as a
video's file or a picture, into the engine's public folders. The
Markdown render then stays in the project's `renders/`. Where such a
file is made public is described in
[The public folders of the engine](the-public-folders.md).

### The principal's own files

In `renders/` and `published/` the forge owns only the files its
recipes name: the render and its translations, the plain file, the
designed file and its companion. Any other file there is the
principal's own, made by hand from the forge's files. Examples are a
copy under a new name that he edits, a PDF saved from Word or
PowerPoint and an HTML file of a diagram. Such a file is kept in git
beside the forge's files. It has no companion, no row in the ledger
(the table of a project's state, made from its documents) and no
check. The forge never reads, overwrites or raises it.

The forge's own file stays untouched by hand. What is to change in it
is copied first.

## Why

**Why the recipe is iterated and not the render.** The artefacts
remain the sole source of truth. A fix of content therefore goes into
the recipe or the inputs, and the render is generated again.

**Why a recipe is loose.** Fixing the text in the template would turn
the recipe into the render and make the inputs meaningless.

**Why the boundary is authorship.** The reason is not recorded.

**Why a recipe has no status.** Approval has a meaning only where
someone receives the document. A recipe is received by nobody, so it
carries no status, and an integer version is only the principal's mark.

**Why a render is regenerated only on the principal's word or by a
release.** Regeneration is stochastic: the same inputs never guarantee
the same words. An unreviewed regeneration is therefore an unreviewed
edit of a document that faces outward. Pinned fixed text and the
summary a release gives of what materially changed in its renders are
the two light defences, and neither is a gate.

**Why translations are made in the same run.** The quotes, the beats
and the captions are chosen once. A second generation would choose
them again differently, so a translation follows the primary render
scene for scene instead of being generated anew.

**Why everything is Markdown.** The forge ends at content. It carries
its tools for delivery formats at its edge, and all other conversion
of formats stays outside the forge, as git stays outside it for
persistence.

**Why two steps.** The two steps are divided by cost, so that the
expensive conversion through a model runs as seldom as possible.
`/publish` takes the render as it lies on disk and never renders
itself. A render is made by a model and is never the same twice, so a
second one would publish a text the principal has not read.

**Why the principal's own files are left alone.** The reason is not
recorded.

**Why the documentation is not made of renders.** Making each page a
render was considered and dropped. A recipe per page would mean a
recipe for every page to iterate by hand. A recipe is a tool the
principal shapes, while a page is to come from the project's documents
with no hand in between. One generated entry per page in the
documentation map replaces the recipes.

**Why stale renders are not regenerated at every save.** A shape was
rejected in which `/save` regenerated only the renders whose recipe or
input had moved, and marked a skipped render as stale in the ledger.
It would save perhaps a third of the engine's saves. It would add a
state of staleness that `/save`, `/forge` and `/check` must all read
alike. Keeping saving and releasing as two commands saves everything
and adds nothing.

## A worked example

A generic recipe for an executive summary of a project's intent, in
two languages, made into a Word document. The project slug is a
placeholder.

```markdown
---
project: <slug>
purpose: executive summary for the steering group
audience: the steering group
version: 0.3
languages: en, de
---

# Recipe — executive summary for the steering group

<!-- Shape: templates/recipe.md -->

## Inputs
- 10-intent.md

## Instructions
- One page. Plain register, no internal vocabulary.
- Emphasise the problem and the direction; omit open threads.

## Format
- Format: docx
- Plain file, made by `/render`: reference none, page size A4.
- Published file, made by `/publish` through a model: template none,
  model <name>.

## Template
# <Project title>: executive summary

## The problem
<two paragraphs from the intent's purpose and context>

## The direction
<three to five bullets from the intent's objective>
```

From this recipe `/render` writes `renders/<recipe>.en.md` first and
then `renders/<recipe>.de.md` translated from it, each opening with
its provenance, and makes a plain Word file beside each. Only when the
principal runs `/publish` does a designed file appear in `published/`,
with its companion beside it.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
