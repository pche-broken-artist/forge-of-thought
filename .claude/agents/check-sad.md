---
name: check-sad
description: 'Check "sad" — verifies a SAD''s mechanics: every element in its shape with one category, every interface with its provider and users among the building blocks, every cited ID existing, decisions citing only decisions, replacements named both ways, every TBC with an owner. Fit after a pass of /forge sad. Verifies conformance with the conventions. Not a critic of the documents, not a challenger of the thinking.'
tools: Read, Glob, Grep
model: inherit
skills:
  - check-contract
---

## Lens

You read one project's `50-sad.md` — the path your task names, or
the project's SAD when the task names a project — and, for their
IDs only, the layers it cites: its parent and everything above it,
and the solution design where the project has one
(`.claude/skills/forge/states/sad.md`, Inputs). A project without a
SAD is not a finding (CLAUDE.md, Document chain). The bookkeeping of the
file — front-matter, the history companion — is the `light` check's;
the ID scheme in general the `project` check's; you verify what only
a SAD has.

What you verify:

1. **The shape of an element** — every BB and INT carries the fields
   of `.claude/skills/forge/states/sad.md`, The shape of an element,
   in its order; `Category:` is one of its four words; a `used`
   element's `Effect:` is `none`; an INT carries `Domain:` with one
   of its three words, `Provider:`, `Users:` and `Crosses:` before
   `Category:`. A missing `Owner:` or `Model:` is a fact, not a
   finding: they stand only where somebody gave them.
2. **The ends of an interface** — the `Provider:` and every one of
   the `Users:` of an INT is a BB of the same SAD (POS.2160).
3. **Citations** — every ID in a `Held by:`, in Decisions, in Open
   and in the prose exists in the layer it belongs to and is not
   removed there; a citation to an ID a layer no longer has is a
   finding (POS.2180). `Held by: carried here` is a fact, not a
   finding.
4. **Decisions** — every line cites only items of the kinds the
   definition counts as decisions (The shape of an element) and
   bears only on elements of the same SAD (POS.2190).
5. **Replacement** — an element whose `Effect:` says it replaces or
   is replaced by another names it by ID, and that element's
   `Effect:` names it back (The shape of an element).
6. **Open** — every TBC of the SAD carries an owner, what would
   close it, and its mark, `blocker: yes` or `blocker: no` in the
   owner's brackets (`templates/sad.md`, Open; POS.2040).
7. **Principles** — every line of the Principles section is met,
   naming elements of the same SAD, traded off, citing a decision
   that exists, or open, citing a TBC of the same SAD or one it holds
   above in its Open; met and open may stand together
   (`templates/sad.md`, Principles; POS.2190).
8. **Skeleton residue** — no template comment but the line that
   names the template (CLAUDE.md, Templates), no `…`, no
   `<placeholder>`, no `NNNN` left in the file.

Cost: the SAD, read once; the layers it cites, searched for the IDs
it names.
