---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 7c31be3cafbaa607
inputs:
  - .claude/skills/new-project/SKILL.md
  - templates/project.md
  - templates/gitignore
---

# Start a project

`/new-project <slug>` scaffolds a new project under `projects/<slug>/`:
either a thought project, which carries the chain of documents, or a
library, which holds material only. This page is for you when you begin
a new piece of work and want its folder, its project file and its first
documents in place. The command writes files only and never touches git.

A word on terms. The principal is whoever's thinking is being forged,
here you. The ledger is the file that lists the state of every document
of a project; a script makes it. The [Glossary](../reference/glossary.md)
has every other term of the forge in one line.

## When to use it

Use it when a new idea, initiative or body of material needs a project
of its own. Choose a thought project when the idea is to travel the
chain. Choose a library when the material is to be shared across
projects (see [Share material through a library](share-material-through-a-library.md)).

## The command

```
/new-project <slug>
```

The slug is lowercase with hyphens and no spaces. A library takes the
prefix `lib-`, as in `lib-<name>`.

Two things are asked only where your words leave them open:

- The kind: `thought` (the default) or `library`. Claude infers a
  library from the `lib-` prefix or from your words, and asks when it
  is unclear.
- The language of the chain's documents: English unless you name
  another. See [Languages](../about/languages.md) for why a project
  declares one.

Both answers are written once into the project file `project.md`.

## What happens

1. Claude checks the slug. If `projects/<slug>/` already exists, it
   stops and reports, and overwrites nothing.

   You should now see a slug accepted, or a report that the folder
   exists.

2. Claude creates the files of every project: the project file
   `project.md` (slug, kind, language), `.gitattributes` from its
   template and `.gitignore` from its template. The `.gitignore` keeps
   three things out of git: the ledger, the lock files of an open
   Office document, and the files an operating system leaves in a
   folder.

   You should now see `project.md`, `.gitattributes` and `.gitignore`
   in `projects/<slug>/`.

3. For a thought project, Claude creates beside them:
   - `sources/`, `reviews/`, `challenges/`, `research/` and
     `threads/`, empty but for the two resource indexes,
     `sources/00-INDEX.md` and `research/00-INDEX.md`
   - `decisions.md`
   - `recipes/readme.md` and `recipes/release-notes.md`, each with its
     history companion `recipes/<recipe>.history.md`

   You should now see these folders and files, the indexes with a
   header and no entries.

4. For a library, Claude creates only the two indexes and the readme
   recipe `recipes/readme.md` with its history companion. The library's
   readme is its catalogue. A library has no brief, no decisions, no
   reviews or challenges and no release notes. Claude finishes by
   proposing `/ingest` for the first documents, and the steps below do
   not apply.

   You should now see the indexes and the readme recipe, and nothing
   of the chain.

5. For a thought project, Claude asks you to paste or dictate the
   founding brief at once and hands it to the brief procedure. How the
   brief is composed is on [Write a brief](write-a-brief.md).

   You should now see the brief taken up by that procedure.

6. Claude does not create the intent or any layer below it. Each is
   born at its first `/forge <state>`.

7. Claude makes the ledger once, by its script, and proposes the next
   step: `/forge intent`, which starts the elicitation interview.

   You should now see the ledger made and `/forge intent` proposed.

## What you have afterwards

- A thought project with the files above, the founding brief, and the
  ledger, or a library with its indexes and readme recipe.
- A project that is not yet under git. That is a property, not a
  defect: a project is a repository of its own, which the engine does
  not track (see [Projects and the engine](../about/projects-and-the-engine.md)).
  Claude says so once at the end.
- `logo.png` is optional and yours to supply. Claude mentions it once
  and never asks for it.

Every file of both kinds is listed on [Repository layout](../reference/repository-layout.md).

The one act that is yours is to initialise the repository, and then to
add a remote if you want one:

```
git -C projects/<slug> init -b main
```

## If something goes wrong

- The slug is invalid (not lowercase with hyphens): Claude asks for a
  valid one.
- `projects/<slug>/` already exists: the command stops and reports.
  Nothing is overwritten.
- The kind is unclear from your words and the slug: Claude asks.

## A worked example

You type:

```
/new-project <slug>
```

Claude asks whether this is a thought project or a library, and which
language the documents are in. You answer "a thought project, English".
Claude creates `projects/<slug>/` with the project file, the two git
files, the five folders, the two indexes, `decisions.md` and the two
recipes with their companions. It asks for the brief, and you paste it.
The brief procedure takes it from there. Claude makes the ledger and
proposes `/forge intent`. You then run the one act that is yours:

```
git -C projects/<slug> init -b main
```

## See also

- [Write a brief](write-a-brief.md): composing the founding brief.
- [Share material through a library](share-material-through-a-library.md): what a library is for.
- [Projects and the engine](../about/projects-and-the-engine.md): why a project is a repository of its own and what its project file declares.
- [Languages](../about/languages.md): why a project declares one output language.
- [Repository layout](../reference/repository-layout.md): every file of a thought project and of a library.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
