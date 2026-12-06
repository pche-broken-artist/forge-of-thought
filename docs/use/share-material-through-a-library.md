---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: cb407992145f9a97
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

A library is a project that holds material shared across projects:
documents, templates and research that several projects use, kept
in one place and cited from each. It has no chain of artefacts of
its own. This page is for the principal (the person whose thinking
is forged) who wants to keep such material in a library and cite it
from a project.

## When to use it

Use a library when one document serves more than one project.
Typical cases are these:

- a deck template or a Word reference document that every render of
  a certain format starts from;
- the roster of areas of the enterprise a BRD must consider;
- any document that several projects read and that has one owner
  who maintains it.

A document that belongs to one project only stays in that project's
`sources/`. Why a library is a kind of project is explained in
[Projects and the engine](../about/projects-and-the-engine.md).

## The command

```
/new-project lib-<name>
```

The slug starts with `lib-`. Claude infers the kind `library` from
that prefix or from your words, and asks when it is unclear.

## What happens

1. **The library is born.** `/new-project lib-<name>` creates
   `projects/lib-<name>/` with only these files:
   - `project.md` (the project file: slug, kind `library`, language);
   - `.gitattributes` (the ways of merging by path);
   - `.gitignore` (what never enters git: the ledger, the lock files
     of an open Office document, the noise of the operating systems);
   - `sources/00-INDEX.md` and `research/00-INDEX.md` (the indexes
     of the library's resources);
   - `recipes/readme.md` and its history companion
     `recipes/readme.history.md` (the recipe whose render, the
     library's README, is its catalogue).

   A library gets no brief, no decisions, no reviews or challenges
   and no release notes. The command writes files only and never
   touches git. Making the library a repository, and adding a remote
   if you want one, is your own one-off act. A library that is not
   under git yet is a property, not a defect.

   You should now see the folder with those files, and Claude
   proposing `/ingest` for the first documents.

2. **Documents enter the library.** Each document is registered with
   `/ingest`, exactly as in any project: it is stored in `sources/`,
   you are asked what it is for, and it gets an entry in
   `sources/00-INDEX.md`. A binary file you choose not to convert
   (a deck template, a graphic, a logo) is the source as it is, in a
   library as in a project. How a registration runs is described in
   [Register a source](register-a-source.md).

   You should now see the document in `projects/lib-<name>/sources/`
   and its entry in the library's index.

3. **The library is looked at.** Run `/forge` with the library's
   slug. The ledger (the state of a project, made at read time by
   `python scripts/forge-ledger.py <slug>` like every project's) is
   made, and the map reports the library's kind and language, its
   sources and research, and whether it is under git. It stops
   there: a library has no chain, no target states and no next step
   beyond `/ingest`. `/forge <state>` on a library says that it has
   no chain and stops.

   You should now see the library's sources listed and no artefact
   offered to work on.

4. **A project cites a library document.** Point the project at the
   document and run `/ingest` in the project. A document that lives
   in another project is cited, not copied. Nothing is stored in the
   project's `sources/`. Instead `/ingest` adds an index entry that
   names the path (`projects/lib-<name>/…`) and says what it is for.
   The ledger's Dependencies table finds the citation by itself. A
   file inside a bundle (a set of related files kept as one source)
   is cited by its own path.

   You should now see the new entry in the project's
   `sources/00-INDEX.md`, and the library listed in the Dependencies
   table of the project's ledger.

5. **A recipe names a template or a reference document.** A deck
   template or a Word reference document is typically a document of
   a library project. It is named by path in the `## Format` section
   of a recipe (a render's versioned file of inputs, audience,
   instructions and template):
   - the plain file's line, `reference <path | none>`, names the
     reference document;
   - the published file's line, `template <path | none>`, names the
     template.

   The conversion scripts receive that file as the path they are
   given.

   You should now see the path of the library's file in the recipe's
   Format section.

6. **The project's dependencies are checked.** The bare `/forge` map
   of the project says which libraries the project needs, from the
   ledger's Dependencies table, and whether each is cloned
   alongside. The light check of a project verifies that every path
   in the Dependencies table exists on disk. A missing library is the
   advisory finding "library `<name>` not cloned alongside:
   `/import-project <its remote>`".

   You should now see each needed library named in the map with
   whether it is present.

## What you have afterwards

- A library `projects/lib-<name>/` with its own indexes, ledger and
  catalogue README.
- Projects that cite its documents by path in their own indexes,
  with the library listed in each project's Dependencies table.
- Recipes that name a library's template or reference document by
  path.

The roster of areas a BRD walks is such a library document too,
cited by path; see [Write a BRD](write-a-brd.md).

A changed document in a library is its owner's ordinary
maintenance. When `/ingest` runs without arguments (its sweep over
`sources/`), it reports files changed since their registration. In a
library the answer is to update the index entry, its Date included,
and nothing else. This differs from a thought project. There a
changed source is a breach of immutability to resolve.

Moving a document out of a project into a library is the reverse of
citing it: ingest it in the library, then replace the project's
entry with the citation.

## If something goes wrong

- **`/forge <state>` stops on the library.** A library has no chain,
  so no state is worked there.
- **The map or the light check says a library is not cloned
  alongside.** The finding reads "library `<name>` not cloned
  alongside: `/import-project <its remote>`". Bring the library in
  with `/import-project` and its remote, as described in
  [Bring in an existing project](bring-in-an-existing-project.md).
- **`/new-project` stops because the folder exists.** The command
  never overwrites an existing project.

## A worked example

You keep a deck template shared by several projects.

1. `/new-project lib-<name>` creates `projects/lib-<name>/` with its
   project file, `.gitattributes`, `.gitignore`, the two indexes and
   the readme recipe.
2. In the library, `/ingest <file>.potx lib-<name>` stores the
   template. Asked whether to convert it to Markdown, you say no: the
   template is the source as a functional thing. Asked what it is
   for, you answer "the deck template of every presentation".
3. In the project `<slug>`, you point at
   `projects/lib-<name>/sources/<file>.potx` and run `/ingest`. The
   project's `sources/00-INDEX.md` gets an entry that names that path
   and says what it is for. Nothing is copied.
4. The project's recipe for a deck names the same path in its
   `## Format` section, on the published file's `template` line.
5. Bare `/forge <slug>` lists `lib-<name>` among the libraries the
   project needs and says it is cloned alongside.

On a machine where `lib-<name>` is missing, the map and the light
check say so, and `/import-project` with the library's remote brings
it in.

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

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
