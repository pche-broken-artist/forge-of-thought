---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 5bbb6bf404e466df
inputs:
  - .claude/skills/render/SKILL.md
  - .claude/skills/publish/SKILL.md
  - templates/recipe.md
  - templates/ledger.md#Published
---

# Render provenance

This page is the reference for the provenance block that every render
opens with, for the one definition of a stale render, for the places
where render files land and for the companion file of a published
file. It is for the user and the extender. A render is an output
generated from a recipe and never edited by hand. The principal is
the person whose thinking is forged. The ledger is the state file
that a script builds at read time from the documents.

## The provenance block

Every render opens with this YAML front-matter, as
[`/render`](../use/render-an-output.md) gives it:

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
| `project` | the slug of the project |
| `render` | the name of the recipe |
| `generated` | the date of the render |
| `recipe` | the path of the recipe with its version |
| `inputs` | one line per input, the path and its version |

An input without a version of its own is cited by path alone.

A render in one of several languages adds two fields:

| Field | Holds | Where |
|---|---|---|
| `language` | the language of this render | every render of a recipe with several languages |
| `translated_from` | `renders/<recipe>.<primary>.md`, the primary render | a translation only |

## Stale

A render is stale when any version cited in its front-matter differs
from the current version of that file, or when a cited file no
longer exists. This is the one definition.

## Where the files land

| File | Place |
|---|---|
| the render | `renders/<recipe>.md` |
| the render of one language | `renders/<recipe>.<lang>.md` |
| the render with an `output:` in the recipe | the path of `output:`, read relative to the project root, a leading slash meaning the engine root |
| the picture of a recipe whose Format is `png` | `renders/<recipe>.png` |
| the plain file | beside the render |
| the player file of a screenplay | beside the render, or at the recipe's `output:` in the engine's `docs/videos/` |
| the designed file | `published/<recipe>.<ext>` |
| the companion of the designed file | `published/<recipe>.md` |

The recipe declares two optional header fields:

- `output:` overrides the default place `renders/<recipe>.md`.
- `languages:` lists the languages, the first the primary and the rest
  its translations, one render per language.

The formats that the Format section of a recipe names are:

- `pptx`
- `docx`
- `video`
- `html-player`
- `png`

The Markdown render always stays in the project's `renders/`, even
where `output:` points into the engine's `docs/videos/`. The picture
of a `png` recipe is drawn by the renderer itself. The Markdown render
beside it carries the provenance and a link to the picture, nothing
else. A recipe without a Format section ends at the Markdown.

## The published companion

The command [`/publish`](../use/publish-a-designed-file.md) writes
the companion `published/<recipe>.md` after it has made the designed
file. Its front-matter holds these fields and nothing else:

| Field | Holds |
|---|---|
| `project` | the slug of the project |
| `file` | the name of the published file |
| `recipe` | the recipe, with its version |
| `render` | `generated <date>` and the input versions of the render's front-matter |
| `model` | the model that made the file |
| `published` | the date of publishing |

A failed run writes no companion.

## The state of a published file

The ledger computes the state of a published file, and nobody writes
it. The state is one of two words:

| State | When |
|---|---|
| `current` | the render's `generated` date is the one the companion names |
| `stale` | the render is newer than that date, or is missing |

The ledger shows one row per designed file in its Published table:
File, Recipe, From render, Model, Published and State.

## See also

- [Render an output](../use/render-an-output.md): the command.
- [Publish a designed file](../use/publish-a-designed-file.md): the command that writes the companion.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
