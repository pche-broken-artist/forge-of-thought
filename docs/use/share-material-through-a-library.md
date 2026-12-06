---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 0f2215692059bdf5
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

A library is a project that holds material shared across projects
and has no chain of artefacts. This page is for the principal (the
person whose thinking is forged) and shows how to make a library,
put documents into it, keep them up to date and cite them from
another project. Why a library is a kind of project of its own is
explained in [Projects and the engine](../about/projects-and-the-engine.md).

## When to use it

Use a library when the same document serves more than one project.
Typical examples:

- a deck template or a Word reference document that gives renders
  their look;
- the roster of areas of the enterprise that a BRD walks;
- a standard, a regulation or a report that several projects cite.

A library has the kind `library` in its project file, and its slug
starts with `lib-`. It has no brief, no intent and no other
artefact of the chain.

## The command

```
/new-project lib-<name>
```

## What happens

1. **Claude creates the library.** The `lib-` prefix tells Claude
   that the project is a library. Where your words leave the kind
   unclear, it asks. Where they leave the language open, it asks
   too; English is the default. The command writes files only and
   never touches git.
   You should now see these files under `projects/lib-<name>/`:
   - `project.md`: the project file, with slug, kind `library` and
     language;
   - `.gitattributes`: the ways of merging by path;
   - `.gitignore`: what never enters git, the ledger among it;
   - `sources/00-INDEX.md` and `research/00-INDEX.md`: the two
     resource indexes, with no entries yet;
   - `recipes/readme.md` and its history companion
     `recipes/readme.history.md`: the recipe of the library's
     README, whose render is the catalogue of the library.

2. **You put the library under git, if you want to.** A library is
   a repository of its own, like every project. Initialising it is
   your own one-off act, for example
   `git -C projects/lib-<name> init -b main`, then a remote if you
   want one. A library that is not under git is a property, not a
   defect.
   You should now see Claude say once that the library is not under
   git until you initialise it.

3. **You put the first documents in with `/ingest`.** Claude
   proposes this as the next step. Registering a document in a
   library works as in any project: see
   [Register a source](register-a-source.md). A binary you keep as
   it is, such as a deck template, is stored, registered and indexed
   as it stands, with no extract.
   You should now see each document in `sources/` and its entry in
   `sources/00-INDEX.md`.

4. **The ledger is made by the script.** The ledger is the file
   that holds a project's state, made from its documents at read
   time and never kept in git. A library's ledger is made like every
   project's, by `python scripts/forge-ledger.py lib-<name>`.
   You should now see `projects/lib-<name>/ledger.md`.

5. **You cite a library document from a project.** When you point a
   project at a document of a library, nothing is copied into that
   project's `sources/`. `/ingest` adds an index entry that names
   the path, such as `projects/lib-<name>/…`, and says what the
   document is for. What cites a file inside a bundle cites the file
   by its path.
   You should now see the project's ledger list the citation in its
   Dependencies table. The ledger finds it by itself.

6. **You name a template or a reference document in a recipe.** A
   recipe's Format section names, each by path:
   - the reference document for the plain file that `/render` makes;
   - the template for the published file that `/publish` makes.

   Such a file is typically a document of a library project. The
   conversion scripts receive it as the path they are given.
   You should now see the path of the library document in the
   recipe's Format section.

## What you have afterwards

- A library under `projects/lib-<name>/` with its project file,
  attributes, ignore file, the two indexes and the readme recipe.
- Documents registered in its `sources/` and `research/`.
- Projects that cite those documents by path, each citation listed
  in their ledger's Dependencies table.
- The `/forge` state map of a project says which libraries the
  project needs and whether each is cloned alongside.

The BRD also draws on a library: the roster of areas of the
enterprise it walks is a library document of the instance, cited
by path. See [Write a BRD](write-a-brd.md).

**Keeping a document up to date.** A changed document in a library
is the owner's ordinary maintenance. Run `/ingest` with no
arguments. Claude reports the files changed since registration and
asks what to do with each. In a library it updates the index entry,
its Date included, and nothing else. It never re-registers a file
silently.

**Moving a document into a library.** Ingest it in the library,
then replace the project's index entry with the citation of its
path.

## If something goes wrong

- **The folder already exists.** If `projects/lib-<name>/` exists,
  the command stops and reports. It never overwrites.
- **You run `/forge <state>` on a library.** Claude says that a
  library has no chain and stops. No state is worked there.
- **You run `/forge` on a library.** Claude reports its sources and
  research and the git line, and stops. It offers no next step
  beyond `/ingest`.
- **A library a project cites is missing.** The light check reports
  "library `<name>` not cloned alongside: `/import-project <its
  remote>`". The finding is advisory. Bring the library in with
  `/import-project`, as
  [Bring in an existing project](bring-in-an-existing-project.md)
  shows.
- **A document carries personal matter.** `/ingest` stops before
  storing anything and asks whether to store it as it is, redact it
  first or drop it.

## A worked example

You want a Word reference document shared by several projects.

1. `/new-project lib-<name>`. Claude creates the library's files and
   says it is not under git.
2. `/ingest <file>.docx lib-<name>`. Claude asks whether to convert
   it to Markdown. You answer no, because the binary is the thing
   itself. Claude asks what it is for, and you answer "the styles of
   our Word documents". The file is stored as
   `projects/lib-<name>/sources/<file>.docx` and indexed.
3. In the project `<slug>`, you point it at that document with
   `/ingest`. Claude adds an index entry naming
   `projects/lib-<name>/sources/<file>.docx` and what it is for. The
   ledger of `<slug>` lists it under Dependencies.
4. In a recipe of `<slug>`, the Format section names the reference:

   ```
   - Format: docx
   - Plain file, made by `/render` through pandoc: reference
     projects/lib-<name>/sources/<file>.docx, page size A4.
   ```

5. A colleague clones `<slug>` without the library. `/forge` shows
   that `lib-<name>` is needed and not cloned alongside, and the
   light check names `/import-project`. The colleague brings the
   library in, and the citation resolves.

## See also

- [Projects and the engine](../about/projects-and-the-engine.md): why a library is a kind of project.
- [Register a source](register-a-source.md): the ingest the library shares with every project.
- [Bring in an existing project](bring-in-an-existing-project.md): cloning a library that is missing alongside.
- [Write a BRD](write-a-brd.md): the BRD that walks the instance's roster of areas, a library document.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
