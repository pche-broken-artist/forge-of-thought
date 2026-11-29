---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 69e86bae463134e6
inputs:
  - CLAUDE.md#Document kinds
---

# Document kinds

This page is the table of document kinds of the forge: every file of a
project has one kind, and the kind says what the file is, who writes
it, whether it is versioned and how it behaves. It is for anyone who
needs to know what a given file is allowed to be and who may change it.

"Document" is the word for every file of a project. "Artefact" is
reserved for the documents of the chain.

## The table

| Group | Kind | Meaning | Written by | Versioned | Behaviour |
|---|---|---|---|---|---|
| artefacts | artefact | a document of the chain; what each is, its definition says | the principal with Claude | yes | rewritten freely |
| records | history | what changed in a versioned document, and why | forge | no | append-only |
| records | decisions | the principal's decisions with reasons | forge | no | append-only |
| records | review, challenge | one dated reviewer run | reviewer agent | no | immutable |
| state | ledger | single source of truth for state, made at read time | script | no | never in git |
| state | project | the project file: slug, kind, language | /new-project | no | written once |
| state | thread | one matter of a project set aside to be taken up later | the principal with Claude | no | freely rewritten while open, immutable once closed |
| state | index | catalogue of a resource directory | forge | no | freely rewritten |
| state | map | the documentation map: one entry per page, everything a page is made from | generated | no | freely rewritten by the documentation run |
| rendering | recipe | how a render is made | Claude, principal iterates | yes | iterated; an integer only on the principal's word, his own mark, not an approval |
| rendering | render | audience-specific output, never a source of truth | generated | no | overwritten by /render |
| rendering | page | a page of the documentation, or its index; never a source of truth | generated | no | overwritten by the documentation run |
| work | work | an output of the project made with work of its own: the file holds the content, the specification beside it the way and the why | Claude, the principal judges | yes, the specification | the file remade from the specification; the principal works with it freely |
| resources | source | external input as it arrived | external, /ingest | no | immutable |
| resources | research | durable answer to one question; a research of several questions is a bundle with the plan and the synthesis at its head and one note per question per engine | Claude, /research | no | immutable |

## Files that have no kind

The forge reads none of these as a document.

- A file of `tmp/`: the engine's working folder.
- The player page of `docs/videos/`.
- An article in `docs/articles/`.
- The principal's own file in `renders/` or `published/`.

## Wrapping

Prose in every document is hard-wrapped at about 72 columns so that
git diffs stay legible. Tables, code blocks and front-matter are never
wrapped.

## See also

- [Documents and records](../about/documents-and-records.md): why the kinds exist.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
