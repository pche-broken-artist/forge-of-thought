---
project: <slug>
purpose: <purpose>
audience: <audience>
version: 0.1
# output: <path>   # optional — overrides the default renders/<recipe>.md, or where the Format makes a file of its own, a video or a picture, the place of that file (POS.1540); read relative to the project root, a leading slash the engine root (the form the engine's own project uses for its README, release notes and CONTRIBUTING)
# languages: <cs, en>   # optional — the first primary, the rest its translations, one render per language renders/<recipe>.<lang>.md (POS.1550)
---

# Recipe — <purpose>

<!-- Shape: templates/recipe.md -->

<!-- A recipe is a tool, not a record of thinking: CLAUDE.md, Document
chain, Renders (what it is) and Versioning & status (how it is
versioned). This skeleton owns the shape only. -->

## Inputs
<!-- Artefacts this render is generated from, by path, one per line.
More than one input is legitimate (CLAUDE.md, Document chain, Renders),
e.g. intent + assignment. Another render may stand here as a picture
source; a render cites none that is not named here. -->
- 10-intent.md

## Instructions
<!-- Audience, tone, what to emphasise, what to omit, target length,
register. Everything the renderer must know beyond the template. -->

## Format
<!-- Optional. A recipe without this section ends at the Markdown.
The two steps: CLAUDE.md, Document chain, Renders. Never copied into the
render (/render step 3). An older recipe's `## Build instructions` reads as this
section until its next iteration. -->
- Format: <pptx | docx | video | html-player | png>
- Plain file, made by `/render`
  (`.claude/skills/render/SKILL.md`, steps 3 and 7): reference
  <path | none>, page size <A4 | Letter>; for a `video` or an
  `html-player` the pace, the date and the look; for a `png` the
  width in pixels.
- Published file, made by `/publish` through a model: template
  <path | none>, model <name>, <anything else the model must
  know>.

## Template
<!-- The literal skeleton of the render, with placeholders. Always
Markdown — the files made from it: CLAUDE.md, Document chain, Renders. -->
