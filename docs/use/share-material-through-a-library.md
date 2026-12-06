---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 51e985d92775e1cf
inputs:
  - .claude/skills/new-project/SKILL.md
  - .claude/skills/ingest/SKILL.md
  - .claude/skills/forge/SKILL.md
  - .claude/agents/check-light.md
  - .claude/reference/project-layout.md
  - templates/recipe.md
  - scripts/md2pptx.py
  - scripts/md2docx.py
  - .claude/skills/forge/states/brd.md#Inputs
---

# Share material through a library

A library is a project of kind `library` that holds material shared
across projects and has no chain of documents of its own. This page
is for the principal (the person whose thinking is forged) and shows
how to make a library, fill it, and cite its documents from the
projects that use them. Why a library is a kind of project is
explained in [Projects and the engine](../about/projects-and-the-engine.md);
every term of the forge has one line in the [Glossary](../reference/glossary.md).

## When to use it

Use a library when one document serves more than one project.
Typical members are:

- a deck template or a Word reference document that gives renders
  their look;
- a standard, a regulation or a report that several projects read;
- the roster of the areas of the enterprise a BRD must consider.

A project then cites the document by its path instead of keeping a
copy.

## The command

```
/new-project lib-<name>
```

The prefix `lib-` marks the project as a library.

## What happens

1. **Create the library.** Run `/new-project lib-<name>`. Claude
   reads the kind `library` from the `lib-` prefix or from your
   words, and asks when it is unclear. It creates only these files
   in `projects/lib-<name>/`:
   - `project.md`: the project file, with the slug, the kind
     `library` and the language;
   - `.gitattributes`: the ways of merging by path;
   - `.gitignore`: what never enters git, the ledger among it;
   - `sources/00-INDEX.md` and `research/00-INDEX.md`: the two
     resource indexes, with no entries yet;
   - `recipes/readme.md` with its history companion
     `recipes/readme.history.md`: the recipe of the library's README.

   The library gets no brief, no decisions, no reviews or challenges
   and no release notes. Its README is a catalogue: the render of the
   readme recipe, made from the ledger and the two indexes. The
   ledger (the project's state, built from its documents) is made by
   `python scripts/forge-ledger.py lib-<name>` like every project's
   and is never in git. The command touches no git and ends by
   proposing `/ingest` for the first documents.
   You should now see `projects/lib-<name>/project.md` with
   `kind: library` in it.

2. **Put the library under git.** The command leaves this to you,
   because a project is a repository of its own. Run
   `git -C projects/lib-<name> init -b main`, then add a remote if
   you want one. A library that is not under git yet is a property,
   not a defect.
   You should now see a `.git/` folder in `projects/lib-<name>/`.

3. **Bring documents into the library.** Run `/ingest <file>
   lib-<name>` for each document. It is the same registration every
   project uses, described in [Register a source](register-a-source.md).
   For a binary file Claude asks whether to convert it to Markdown.
   Answer no for a document that is used as it is, such as a deck
   template: it is then stored and indexed as it stands. Claude also
   asks what the document is for, and writes your answer into the
   index entry.
   You should now see the file in `projects/lib-<name>/sources/` and
   its entry in `projects/lib-<name>/sources/00-INDEX.md`.

4. **Cite a library document from a project.** Point the project at
   the document by its path, for example
   `/ingest projects/lib-<name>/sources/<file> <slug>`. Nothing is
   copied into the project's `sources/`. Instead Claude adds an index
   entry that names the path and says what the document is for. The
   ledger finds the citation by itself and lists it in its
   Dependencies table.
   You should now see an entry naming `projects/lib-<name>/...` in
   the project's `sources/00-INDEX.md`, and no copy of the file
   beside it.

5. **Name a template or a reference document in a recipe.** A
   recipe's Format section names the file by its path:
   - `reference <path | none>` for the plain file that `/render`
     makes;
   - `template <path | none>` for the published file that `/publish`
     makes.

   Such a file is typically a document of a library project. The
   path written here is the path the conversion is given.
   You should now see the library path in the Format section of the
   recipe.

6. **See which libraries a project needs.** Run `/forge` in the
   project. The map it reports (the state map) says which libraries
   the project needs, taken from the ledger's Dependencies table, and
   whether each is cloned alongside.
   You should now see each library named, with whether it is present
   beside the project.

The roster of areas a BRD walks is a library document of this kind,
cited by path: see [Write a BRD](write-a-brd.md).

## What you have afterwards

- A library `projects/lib-<name>/` with its documents registered in
  its indexes and a README that catalogues them.
- Projects that cite the library's documents by path, each citation
  an entry of the project's `sources/00-INDEX.md`.
- A Dependencies table in each citing project's ledger that lists
  those citations.

Keeping a library's documents current is the owner's ordinary
maintenance. Change the document in the library, then run `/ingest`
without a file in the library. This sweep reports the files changed
since registration and asks what to do with each. In a library
Claude then updates the index entry, its Date included, and nothing
else.

To move a document out of a project into a library, ingest it in the
library, then replace the project's index entry with the citation.

## If something goes wrong

- **`/forge <state>` in a library stops.** A library has no chain,
  so Claude says so and works no state there. The bare `/forge` map
  of a library reports its sources and research, and its only next
  step is `/ingest`.
- **A library is not cloned alongside.** The check of a project's
  bookkeeping reports it as
  `library <name> not cloned alongside — /import-project <its remote>`.
  The finding is advisory. Bring the library in with
  `/import-project <its remote>`, as described in
  [Bring in an existing project](bring-in-an-existing-project.md).
- **The folder already exists.** `/new-project` never overwrites a
  project folder: it stops and reports.

## A worked example

You keep a deck template in a library and use it from a project with
the placeholder slug `<slug>`.

1. `/new-project lib-<name>` creates `projects/lib-<name>/` with its
   project file, its two indexes and its readme recipe.
2. `/ingest deck-template.potx lib-<name>`: to the question whether
   to convert it you answer no, and to "what is it for?" you answer
   "the deck template of our presentations". The file lies in
   `projects/lib-<name>/sources/deck-template.potx` with its entry in
   the library's index.
3. `/ingest projects/lib-<name>/sources/deck-template.potx <slug>`:
   the project `<slug>` gets an index entry that names this path, and
   no copy.
4. In the project `<slug>`, the recipe of a deck names the template
   in its Format section:

   ```
   ## Format
   - Format: pptx
   - Plain file, made by `/render` through pandoc: reference
     none, page size A4.
   - Published file, made by `/publish` through a model: template
     projects/lib-<name>/sources/deck-template.potx, model <model>.
   ```

5. `/forge` in `<slug>` lists `lib-<name>` among the libraries the
   project needs and says whether it is cloned alongside.

## See also

- [Projects and the engine](../about/projects-and-the-engine.md): why
  a library is a kind of project.
- [Register a source](register-a-source.md): the ingest the library
  shares with every project.
- [Bring in an existing project](bring-in-an-existing-project.md):
  cloning a library that is missing alongside.
- [Write a BRD](write-a-brd.md): the BRD that walks the instance's
  roster of areas, a library document.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
