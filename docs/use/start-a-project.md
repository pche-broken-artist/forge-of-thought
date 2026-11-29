---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 659fb076a8cf9114
inputs:
  - .claude/skills/new-project/SKILL.md
  - templates/project.md
  - templates/gitignore
---

# Start a project

This page shows how to scaffold a new project with `/new-project`, for
a principal (the person whose thinking is forged) who begins a new
thought project or a library. The command creates the folders and
files of the project and nothing else: it never touches git.

Two kinds of project exist. A thought project holds the chain, the
documents that carry an idea from the founding brief onward. A library
(slug prefix `lib-`) holds material shared across projects and has no
chain; see [Share material through a library](share-material-through-a-library.md)
for what a library is for. Why a project is a repository of its own
is explained in [Projects and the engine](../about/projects-and-the-engine.md).

## When to use it

Use it once, when a new idea or a new body of shared material needs a
home of its own. Every project lives under `projects/<slug>/`.

## The command

```
/new-project <slug>
```

The slug is lowercase with hyphens and no spaces. A library slug starts
with `lib-`.

## What happens

1. Claude settles the kind. It takes a library from the `lib-` prefix
   or from your words, and a thought project otherwise. Where this is
   unclear, it asks.

   You should now see the kind named, or one question about it.

2. Claude settles the language of the chain artefacts. It is English
   unless you name another, and Claude asks where your words leave it
   open. Why a project declares one output language is explained in
   [Languages](../about/languages.md).

   You should now see the language named, or one question about it.

3. Claude checks the slug. If `projects/<slug>/` already exists, it
   stops and reports. It never overwrites.

   You should now see either the stop or the next step.

4. Claude creates the files. Every project gets three:
   - `project.md`, the project file: the slug, the kind and the
     language, written once here.
   - `.gitattributes`, copied from its template: the ways of merging
     files by path.
   - `.gitignore`, copied from its template: it keeps the ledger (the
     single source of truth for state, made when it is read), the lock
     files of an open Office document and the files an operating
     system leaves in a folder out of git.

   A thought project gets in addition:
   - the empty folders `sources/`, `reviews/`, `challenges/`,
     `research/` and `threads/`
   - `sources/00-INDEX.md` and `research/00-INDEX.md`, the two
     resource indexes, with the header filled and no entries
   - `decisions.md`, with the slug filled
   - `recipes/readme.md` and `recipes/release-notes.md`, each with its
     history companion `recipes/<recipe>.history.md`

   A library gets in addition only:
   - `sources/00-INDEX.md` and `research/00-INDEX.md`
   - `recipes/readme.md` and its history companion, with library
     inputs: its README is the catalogue of the library

   You should now see the new folder `projects/<slug>/` with these
   files.

5. For a thought project, Claude asks you to paste or dictate the
   founding brief at once and hands it to the brief procedure. How the
   brief is composed is described in [Write a brief](write-a-brief.md).

   You should now see Claude asking for the brief.

6. For a thought project, Claude makes the ledger once with its script
   and proposes the next step, `/forge intent`, which starts the
   elicitation interview for the intent.

   You should now see the proposal of `/forge intent`.

   For a library, Claude finishes by proposing `/ingest` for the first
   documents. Steps 5 and 6 do not apply to it.

## What you have afterwards

A project folder with the files above. The intent and every layer
below it do not exist yet: each is born from its own first
`/forge <state>`. The file `logo.png` is optional and yours to supply;
Claude mentions it once and never asks for it. Every file of a thought
project and of a library is listed in
[Repository layout](../reference/repository-layout.md), and every term
of the forge in the [Glossary](../reference/glossary.md).

The project is not under git yet. That is a property of a fresh
project, not a defect. Starting version control is the one act that is
yours: initialise the repository, then add a remote if you want one.

```
git -C projects/<slug> init -b main
```

## If something goes wrong

- The folder `projects/<slug>/` already exists: Claude stops and
  reports, and changes nothing. Choose another slug.
- The slug has capitals or spaces: use lowercase words joined by
  hyphens.

## A worked example

You want a new thought project and type:

```
/new-project <slug>
```

Claude asks which language the chain artefacts are written in. You
answer "English". It creates `projects/<slug>/` with `project.md`
(kind `thought`, language `en`), `.gitattributes`, `.gitignore`, the
five empty folders, the two indexes, `decisions.md` and the two
recipes with their history companions. It asks for the founding brief,
and you paste it. It makes the ledger and proposes `/forge intent`.
Last, you start version control yourself:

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

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
