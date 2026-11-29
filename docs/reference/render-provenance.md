---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: ffa5c20f006506c7
inputs:
  - .claude/skills/render/SKILL.md
  - .claude/skills/publish/SKILL.md
  - templates/recipe.md
  - templates/ledger.md#Published
---

# Render provenance

This page lists the provenance block that every render opens with,
the definition of a stale render, the companion file of a published
file and the places where these files land. It is for the person who
reads a render or a published file and for the one who extends the
forge with a recipe. A render is an audience-specific output
generated from the chain's documents by a recipe; the principal is
the person whose thinking is forged.

## The provenance block

Every render opens with this YAML front-matter, written by the
subagent (a helper agent that sees only the recipe and its inputs)
that generates it.

```yaml
---
project: <slug>
render: <recipe>
generated: YYYY-MM-DD
recipe: recipes/<recipe>.md v<version>
inputs:
  - <path> v<version>
---
```

| Field | Holds |
|---|---|
| `project` | the project's slug |
| `render` | the recipe's name |
| `generated` | the date of the render |
| `recipe` | the recipe's path and its version |
| `inputs` | one line per input: its path and its version |

An input without a version of its own is cited by path alone.

### A render in several languages

A recipe that declares `languages:` gets one render per language.
The first language is the primary, the rest are its translations.

| Field | Where | Holds |
|---|---|---|
| `language: <lang>` | every render in one of several languages | the language of this file |
| `translated_from: renders/<recipe>.<primary>.md` | a translation only | the primary render it was made from |

### Stale

A render is stale when any version cited in its front-matter differs
from the current version of that file, or when a cited file no
longer exists. This is the one definition of stale for a render.

## Where the files land

| File | Place |
|---|---|
| the render | `renders/<recipe>.md` |
| the render in one of several languages | `renders/<recipe>.<lang>.md` |
| the render where the recipe declares `output:` | the recipe's `output:` path, read relative to the project root; a leading slash means the engine root |
| the plain file of a render (`pptx`, `docx`) | beside the render |
| the plain file of a screenplay (`video`, `html-player`) | beside the render, or at the recipe's `output:`, which may lie in the engine's `docs/videos/` |
| a picture (format `png`) | `renders/<recipe>.png` |
| the designed file made by `/publish` | `published/<recipe>.<ext>` |
| the companion of the designed file | `published/<recipe>.md` |

The Markdown render always stays in the project's `renders/`, even
where the plain file of a screenplay lies in `docs/videos/`. A
render of a `png` recipe carries the provenance block and a link to
the picture, nothing else.

The two optional header fields of a recipe name these places:

- `output:` overrides the default `renders/<recipe>.md`.
- `languages:` lists the languages, the first the primary, one render per language.

The formats a recipe's Format section names are `pptx`, `docx`,
`video`, `html-player` and `png`. A recipe without a Format section
ends at the Markdown. A screenplay and a `png` have no published
file.

## The published companion

The companion `published/<recipe>.md` is the provenance of a
published file. Its front-matter holds these fields and nothing
else.

| Field | Holds |
|---|---|
| `project` | the project's slug |
| `file` | the published file's name |
| `recipe` | the recipe, with its version |
| `render` | `generated <date>` and the input versions of the render's front-matter |
| `model` | the model that made the file |
| `published` | the date of publishing |

A failed run writes no companion. The command that writes it is
described in [Publish a designed file](../use/publish-a-designed-file.md).

## The state of a published file

The ledger lists each designed file in its Published table, one row
per companion: File, Recipe, From render, Model, Published and
State. The state is computed, never written.

| State | When |
|---|---|
| `current` | the render's `generated` date is the one the companion names |
| `stale` | the render is newer than the companion names, or is missing |

Rendering again does not remake the published file. It only makes
the published file older than its render, which the ledger then
shows as `stale`. The command that makes a render is described in
[Render an output](../use/render-an-output.md).

## See also

- [Render an output](../use/render-an-output.md): the command.
- [Publish a designed file](../use/publish-a-designed-file.md): the command that writes the companion.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
