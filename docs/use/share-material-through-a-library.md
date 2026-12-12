---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 5e94d7ade4ae2a46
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

A library is a project that holds material shared across projects,
such as a deck template, a standard or a reference document, with no
chain of artefacts of its own. This page is for you as the principal
(the person whose thinking is being forged): it shows how to make a
library, how to put documents into it, and how another project cites
them by path instead of copying them. What sets a library apart from
a thought project is explained in
[Projects and the engine](../about/projects-and-the-engine.md).

## When to use it

Use a library when the same document serves more than one project.
Typical cases are these:

- a deck template or a Word reference document that gives every
  output the same look;
- the roster of the areas of the enterprise a BRD must consider;
- a standard, a regulation or a report that several projects rely
  on.

A document that lives in one project only stays in that project's
`sources/`.

## The command

```
/new-project lib-<name>
```

The `lib-` prefix tells Claude that the project is a library. The
kind is written as `kind: library` in the project file.

## What happens

1. **The library is born.** `/new-project lib-<name>` creates
   `projects/lib-<name>/` with only these files:
   - `project.md` (the project file: slug, kind, language);
   - `.gitattributes` (the ways of merging by path);
   - `.gitignore` (what never enters git, the ledger among it);
   - `sources/00-INDEX.md` and `research/00-INDEX.md` (the resource
     indexes, empty);
   - `recipes/readme.md` and its history companion
     `recipes/readme.history.md` (the recipe whose render, the
     library's README, is its catalogue).

   A library gets no brief, no decisions, no reviews or challenges
   and no release notes. The command touches files only, never git.
   The library is a repository of its own once you initialise it,
   for example with `git -C projects/lib-<name> init -b main` and then
   a remote if you want one. Until then it is "not under git", which
   is a property and not a defect.

   You should now see the files above under `projects/lib-<name>/`,
   and Claude proposing `/ingest` for the first documents.

2. **Documents enter by `/ingest`.** A document comes into a library
   exactly as it comes into any project: stored in `sources/`, asked
   what it is for, and catalogued in the index. The steps are on
   [Register a source](register-a-source.md). A binary you keep as a
   functional thing, such as a deck template, is registered as it is,
   with no Markdown extract: you answer "no" when Claude asks whether
   to convert it. The ledger (the state of the project, made from its
   documents by `python scripts/forge-ledger.py <slug>` like every
   project's) is remade at the end.

   You should now see the document in `projects/lib-<name>/sources/`
   and its entry in `sources/00-INDEX.md`.

3. **A changed document is maintenance.** In a thought project a
   registered source never changes. In a library a changed document
   is the owner's ordinary maintenance. Run `/ingest` without
   arguments in the library: the sweep finds files changed since
   registration and asks what to do with each. In a library the
   answer is to update the index entry, its Date included, and
   nothing else.

   You should now see the index entry of the changed document carry
   the new Date.

4. **A project cites the library's document.** When you point a
   project at a document of a library, run `/ingest` in that project
   and name the document's path. Nothing is stored in the project's
   `sources/`. Instead `/ingest` adds an index entry that names the
   path and says what it is for. The ledger's Dependencies table
   finds the citation by itself.

   You should now see the new entry in the project's
   `sources/00-INDEX.md`, and the library listed under Dependencies
   in its ledger.

5. **A recipe names a template or a reference document by path.**
   The Format section of a recipe has two lines that can name such a
   file:
   - the plain file, made by `/render`, takes a `reference <path>`;
   - the published file, made by `/publish`, takes a
     `template <path>`.

   Such a file is typically a document of a library project, named
   there by its path under `projects/lib-<name>/sources/`. The path
   is what reaches the conversion scripts.

   You should now see the path of the library's document in the
   recipe's Format section.

6. **The `/forge` map shows what is missing.** In a project, the
   `/forge` map says which libraries the project needs, read from
   the Dependencies table of its ledger, and whether each is cloned
   alongside. A library that is not cloned alongside is brought in
   with `/import-project`, as
   [Bring in an existing project](bring-in-an-existing-project.md)
   shows.

   You should now see each needed library reported as cloned
   alongside.

## What you have afterwards

- A library under `projects/lib-<name>/` with its documents in
  `sources/` and `research/`, each catalogued in its index.
- A README of the library, rendered from `recipes/readme.md`, that is
  its catalogue.
- In every project that uses the library, an index entry per cited
  document that names its path, and the library under Dependencies in
  the project's ledger.
- No copy of the shared document in any project.

The roster of areas a BRD walks is one such library document of the
instance, cited by path; how the BRD uses it is on
[Write a BRD](write-a-brd.md).

## If something goes wrong

- **`/forge <state>` in a library stops.** A library has no chain, so
  no state is worked there. Claude says so and stops. The `/forge`
  map in a library reports its sources and research and stops, with
  no next step beyond `/ingest`.
- **A library is not cloned alongside.** The light check of the
  project (the check of its bookkeeping) verifies that every path in
  the Dependencies table exists on disk. A missing library is
  reported as not cloned alongside, with the command
  `/import-project <its remote>` to bring it in. The finding is
  advisory.
- **The slug already exists.** `/new-project` never overwrites a
  folder that is already there: it stops and reports.

## A worked example

You keep a deck template that two projects share.

1. `/new-project lib-<name>` creates the library with its project
   file, its `.gitattributes` and `.gitignore`, the two indexes and
   the readme recipe.
2. In the library, `/ingest <deck-template-file> lib-<name>` stores
   the file in `projects/lib-<name>/sources/`. Asked whether to
   convert it, you answer "no", because the template is used as it
   is. Asked what it is for, you answer "the deck template of every
   presentation".
3. In the project `<slug>`, `/ingest projects/lib-<name>/sources/<deck-template-file> <slug>`
   adds an index entry in `projects/<slug>/sources/00-INDEX.md` that
   names that path and says it is the deck template. The project's
   ledger lists `lib-<name>` under Dependencies.
4. In the project's recipe of a deck, the Format section names the
   template by its path:

   ```
   - Published file, made by `/publish` through a model: template
     projects/lib-<name>/sources/<deck-template-file>, model <name>.
   ```

5. A colleague who clones the project without the library sees, in
   the `/forge` map, that `lib-<name>` is needed and not cloned
   alongside, and brings it in with `/import-project`.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
