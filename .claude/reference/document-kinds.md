# Document kinds

The kinds of the forge's documents, each with what it is, who writes
it, whether it is versioned and how it behaves, and the files that
have no kind; what "document" and "artefact" mean and that every
document has one kind stand in CLAUDE.md, Document kinds, which names
this file and carries no table of its own.

| Group | Kind | Meaning | Written by | Versioned | Behaviour |
|---|---|---|---|---|---|
| artefacts | artefact | a document of the chain; what each is, its definition says | the principal with Claude | yes | rewritten freely |
| records | history | what changed in a versioned document, and why | forge | — | append-only |
| records | decisions | the principal's decisions with reasons | forge | — | append-only |
| records | review, challenge | one dated reviewer run | reviewer agent | — | immutable |
| state | ledger | single source of truth for state, made at read time | script | — | never in git (POS.1600) |
| state | project | the project file: slug, kind, language | /new-project | — | written once (POS.1590) |
| state | thread | one matter of a project set aside to be taken up later | the principal with Claude | — | freely rewritten while open, immutable once closed (POS.1680) |
| state | index | catalogue of a resource directory | forge | — | freely rewritten |
| state | map | the documentation map: one entry per page, everything a page is made from | generated | — | freely rewritten by the documentation run |
| rendering | recipe | how a render is made | Claude, principal iterates | yes | iterated; an integer only on the principal's word, his own mark, not an approval |
| rendering | render | audience-specific output, never a source of truth | generated | — | overwritten by /render |
| rendering | page | a page of the documentation, or its index; never a source of truth | generated | — | overwritten by the documentation run |
| work | work | an output of the project made with work of its own: the file holds the content, the specification beside it the way and the why | Claude, the principal judges | yes, the specification | the file remade from the specification; the principal works with it freely |
| resources | source | external input as it arrived | external, /ingest | — | immutable |
| resources | research | durable answer to one question; a research of several questions is a bundle with the plan and the synthesis at its head and one note per question per engine | Claude, /research | — | immutable |

A file of `tmp/`, the player page of `docs/videos/`, an article
in `docs/articles/` and
the principal's own file in `renders/` or `published/` have no kind:
the forge reads none of them as a document (POS.1540, POS.1910).
