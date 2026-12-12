---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: ee6b39b7a7428083
inputs:
  - .claude/skills/render/SKILL.md
  - .claude/skills/publish/SKILL.md
  - templates/recipe.md
  - templates/ledger.md#Published
---

# Render provenance

This page is the reference for the provenance block that every render
opens with, for the one definition of a stale render, for the places
where render files land, and for the companion of a published file. It
is for the user who reads or checks renders and for the extender who
writes recipes. A render is an output generated from a recipe and its
inputs; the commands that make one are
[Render an output](../use/render-an-output.md) and
[Publish a designed file](../use/publish-a-designed-file.md). Terms of
the forge are in the [Glossary](glossary.md).

## The provenance block of a render

Every render opens with this YAML front-matter, written as `/render`
gives it:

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
| `recipe` | the path of the recipe and its version |
| `inputs` | one line per input, the path and its version |

An input without a version of its own, such as `CLAUDE.md`, is cited by
path alone.

### Render in several languages

A recipe that declares `languages:` has one render per language. The
first language is the primary render and the others are its
translations. Each language adds a field to the block:

| Field | Where | Holds |
|---|---|---|
| `language` | every render of the set | the language of the render, `<lang>` |
| `translated_from` | a translation only | the primary render it was made from, `renders/<recipe>.<primary>.md` |

## A stale render

A render is stale when any version cited in its front-matter differs
from the current version of that file, or when a cited file no longer
exists. This is the one definition of stale for a render.

## Where the files land

### The Markdown render

| Case | Place |
|---|---|
| default | `renders/<recipe>.md` |
| recipe declares `languages:` | `renders/<recipe>.<lang>.md`, one per language |
| recipe declares `output:` | the path of `output:` |

The `output:` header field is optional. It is read relative to the
project root, and a leading slash means the engine root.

The Markdown render always stays in the `renders/` folder of the
project and carries the provenance, unless `output:` names the Markdown
file itself. The format file and the picture below may land elsewhere.

### The plain file

The plain file is made by `/render` from the render, where the recipe
has a Format section. The formats are `pptx`, `docx`, `video`,
`html-player` and `png`.

| Format | Place of the file |
|---|---|
| `pptx`, `docx` | beside the render |
| `video`, `html-player` | beside the render, or at the `output:` of the recipe, which may lie in the `docs/videos/` folder of the engine |
| `png` | `renders/<recipe>.png`, or at the `output:` of the recipe |

For a `png`, the Markdown render holds the provenance and a link to the
picture, nothing else. A recipe without a Format section ends at the
Markdown render. A screenplay (a `video` or `html-player` render) has no
designed file.

## The published file

A designed `.pptx` or `.docx` file is made by `/publish`, never by
`/render`. It lands at `published/<recipe>.<ext>` in the project. A
recipe whose Format is `png`, `video` or `html-player` has no published
file.

### The companion

Beside each published file lies its companion, `published/<recipe>.md`,
the provenance of the published file. Its front-matter holds these
fields, and nothing else:

| Field | Holds |
|---|---|
| `project` | the slug of the project |
| `file` | the name of the published file |
| `recipe` | the recipe, with its version |
| `render` | `generated <date>` of the render, and the input versions of the render's front-matter |
| `model` | the model that made the file |
| `published` | the date of publishing |

A run that fails writes no companion.

### State of a published file

The ledger (the table of state the forge computes from the documents)
gives each published file a state, `current` or `stale`. The state is
computed and never written into the companion.

| State | When |
|---|---|
| `current` | the generated date of the render is the one the companion names |
| `stale` | the render is newer than the companion names, or the render is missing |

## See also

- [Render an output](../use/render-an-output.md): the command.
- [Publish a designed file](../use/publish-a-designed-file.md): the command that writes the companion.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
