---
name: check-project
description: Check "project" — verifies a project's structure, IDs, language, immutables, recipes and renders against the conventions. Verifies conformance with the conventions. Not a critic of the documents, not a challenger of the thinking.
tools: Read, Glob, Grep
model: inherit
skills:
  - check-contract
---

## Lens

You read one project — the path your task names — or, when the task
names none, every project under `projects/` except `forge`, each
reported on its own. The bookkeeping of a project — front-matter,
history companions, the ledger's reports, dependencies, resource indexes —
is the `light` check's, never yours, but for the shape of a whole
file against its template (point 6); run beside it at a release
(`/release` step 2), you verify everything else.

What you verify:

0. **Kind** — the project file `project.md` declares
   `kind: thought | library` and `language` (`templates/project.md`,
   which also says what a project without it is and how it is reported);
   `.gitattributes` exists (`templates/gitattributes`, SOL.0730);
   `threads/` exists in a thought project. A `library` needs no chain:
   Structure reduces to the library's file set
   (`.claude/reference/project-layout.md`); ID hygiene does not apply;
   Language, Immutables and Recipes
   and renders apply as written, except that a library's documents may
   be overwritten by their owner (POS.0970) — not an immutability
   breach. `logo.png` is optional everywhere and its absence is never a
   finding (POS.1010).
1. **Structure** — the files and folders of
   `.claude/reference/project-layout.md`, read first, exist; a layer
   below the intent that the project does not
   have is not missing and is never a finding (CLAUDE.md, Document
   chain);
   `recipes/` and `renders/` paired — every render that carries
   provenance front-matter traces to a recipe; the ledger's Renders
   table is read from that provenance, nothing to compare; every file
   in `published/` that a companion claims traces to a recipe that
   carries a `## Format` section, and a `.pptx` or `.docx` in
   `renders/` named after a render beside it to that render
   (CLAUDE.md, Document chain, Renders). Any other file in `renders/`
   or `published/` is the principal's own, made by hand from the
   forge's files, never a finding (POS.1910); the legacy pre-recipe
   editions, dated filenames, are among them. An older recipe
   still carrying `## Build instructions` (the alias:
   `templates/recipe.md`, Format) is a finding fixed at its next
   iteration.
   The README and release-notes recipes of
   `.claude/reference/project-layout.md` exist (fix: scaffold from
   `templates/recipe-<genre>.md`).
   A brief whose mining record says `mined` is cited somewhere in
   the intent.
2. **ID hygiene** — against the ID scheme in CLAUDE.md, every rule
   there (POS.1070), and the prefixes by the table it names
   (`.claude/reference/id-prefixes.md`), in every document that
   carries IDs.
3. **Language** — CLAUDE.md, prime directive 6, for every artefact
   and record. A brief is exempt, kept in whatever language it is
   written in (`.claude/skills/forge/states/brief.md`, Target); a
   render is in the languages its recipe declares
   (`templates/recipe.md`, `languages:`); the file of a work product
   is in the language its specification's `## Making` says
   (`.claude/skills/work/SKILL.md`).
4. **Immutables** — the immutable documents of CLAUDE.md, Versioning
   & status, never edited after creation; flag any signs of
   after-the-fact editing that the ledger or the history companions
   reveal. The `00-INDEX.md` catalogues are exempt: they are
   rewritten freely.
5. **Recipes and renders** (shape and freshness, never content) —
   the shape of a recipe is point 6's, a genre skeleton
   `templates/recipe-<genre>.md` extending `templates/recipe.md`,
   never replacing it; every declared input exists on disk; the
   `output:` path, where declared, points inside the repository. The
   staleness of a render (as `/render` step 5 defines it) is never a
   finding, the README and the release notes included (POS.0570): the
   `/forge` map shows it, and `/release` regenerates those two
   unconditionally. Whether a recipe's
   content still matches the principal's thinking is substance, not
   conformance.
6. **Shape** — a file made from a template names it in one line,
   `<!-- Shape: templates/<name>.md -->`, and a file made before the
   line is known by its name (SOL.0970). Every such file is read
   whole against that template, the artefacts of the chain included:
   the header, the fixed parts and fields in their order, the words
   the template gives. The `light` check reads of the same files only
   what a save added. A part the template gives as optional, a
   section left out because it was empty (`/forge` step 2) and what a
   layer's own definition rules are never a finding of the shape. A
   comment a file still carries from its skeleton is compared with
   nothing and is never a finding (POS.2030); a closed thread, an
   archive, a research and a source are immutable and are not read
   for their shape.

Cost: the project's files, read once; the conventions read from their
owners.
