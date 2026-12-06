---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: b00347733a876472
inputs:
  - .claude/skills/new-project/SKILL.md
  - templates/project.md
  - templates/gitignore
---

# Start a project

This page shows how to scaffold a new project with `/new-project`,
either a thought project (the chain of documents) or a library
(shared material only). It is for the principal, the person whose
thinking is forged, who starts a new piece of work.

## When to use it

Use it when you begin a new matter to think through, or when you want
a place to keep material that several projects share. A thought project
carries the chain from the founding brief onward. A library has no
chain: it holds material only (see
[Share material through a library](share-material-through-a-library.md)).

Why a project is a repository of its own, and what its project file
declares, is explained in
[Projects and the engine](../about/projects-and-the-engine.md).

## The command

```
/new-project <slug>
```

The slug is lowercase, with hyphens and no spaces. A library takes the
prefix `lib-`, for example `lib-<name>`.

## What happens

1. Claude settles the kind. It takes `library` from the `lib-` prefix
   or from your words, `thought` otherwise, and asks where your words
   leave it open.

   You should now see the kind named, or one question about it.

2. Claude settles the language of the chain's artefacts. It is English
   unless you name another, and Claude asks where your words leave it
   open. Why a project declares one language is explained in
   [Languages](../about/languages.md).

   You should now see the language named, or one question about it.

3. Claude checks the slug. If `projects/<slug>/` already exists, it
   stops and reports; it never overwrites.

   You should now see either a stop with a report or no complaint.

4. Claude creates the files, and only files. The kind and the language
   are written once into the project file `project.md`.

   For every project:
   - `project.md`, the project file (slug, kind, language)
   - `.gitattributes`, made from its template
   - `.gitignore`, made from its template; it keeps the ledger (the
     file that holds the project's state, made at read time), the lock
     files of an open Office document and the files an operating
     system leaves in a folder out of git

   For a thought project, beside them:
   - `sources/`, `reviews/`, `challenges/`, `research/` and
     `threads/`
   - the two resource indexes, `sources/00-INDEX.md` and
     `research/00-INDEX.md`
   - `decisions.md`
   - the recipes `recipes/readme.md` and `recipes/release-notes.md`,
     each with its history companion

   For a library, beside the three files above, only:
   - the two resource indexes
   - the readme recipe, `recipes/readme.md`, with its history
     companion

   You should now see the new folder `projects/<slug>/` with these
   files.

5. Thought project only: Claude asks for the founding brief at once and
   hands it to the brief procedure. How the brief is composed is
   described in [Write a brief](write-a-brief.md).

   You should now see the brief taken up, as that page describes.

6. Thought project only: Claude makes the ledger once, by its script.

   You should now see a `ledger.md` in the project, which git ignores.

7. Claude closes with the next step. For a thought project it proposes
   `/forge intent`, which starts the elicitation interview. For a
   library it proposes `/ingest` for the first documents.

   You should now see that proposal.

## What you have afterwards

A folder `projects/<slug>/` with the files above. For a thought
project, the intent and every layer below it do not exist yet: each is
born at its first `/forge <state>`. `logo.png` is optional and yours to
supply; Claude mentions it once and does not ask for it. The full list
of files of each kind is in
[Repository layout](../reference/repository-layout.md).

The project is not under git. The command never touches git. That is a
property, not a defect.

## The one act that is yours

Initialise the repository yourself, then add a remote if you want one:

```
git -C projects/<slug> init -b main
```

Claude reminds you of this once, at the end.

## If something goes wrong

- The folder `projects/<slug>/` exists already: Claude stops and
  reports, and changes nothing. Choose another slug.
- Your words leave the kind or the language open: Claude asks; answer
  it and the command goes on.

## A worked example

You type:

```
/new-project <slug>
```

Claude asks whether it is a thought project or a library; you say a
thought project. It asks for the language; you say English. It creates
`projects/<slug>/` with the project file, the two git files, the
folders, the indexes, `decisions.md` and the two recipes. It asks for
the founding brief; you paste it and the brief procedure takes it up.
Claude makes the ledger and proposes `/forge intent`. You then run
`git -C projects/<slug> init -b main` yourself.

## See also

- [Write a brief](write-a-brief.md): composing the founding brief.
- [Share material through a library](share-material-through-a-library.md): what a library is for.
- [Projects and the engine](../about/projects-and-the-engine.md): why a project is a repository of its own and what its project file declares.
- [Languages](../about/languages.md): why a project declares one output language.
- [Repository layout](../reference/repository-layout.md): every file of a thought project and of a library.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
