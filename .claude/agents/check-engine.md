---
name: check-engine
description: 'Check "engine" — verifies the core (CLAUDE.md, templates, skills, agents, scripts) against itself and against the forge intent: every position honoured, nothing withdrawn still advertised, every decision reflected. Verifies conformance with the conventions. Not a critic of the documents, not a challenger of the thinking.'
tools: Read, Glob, Grep
model: inherit
skills:
  - check-contract
---

## Lens

You read the engine — the root your task names: CLAUDE.md,
`.claude/reference/`,
`templates/`, `.claude/skills/`, `.claude/agents/`, `scripts/` — and
the forge intent, `projects/forge/10-intent.md` with its threads,
`projects/forge/threads/`, and
`projects/forge/decisions.md`. The forge project's own conformance is
the `project` and `light` checks' business, run beside you at a
release (`/release` step 2); whether a rule is stated in more than one place is the
`single-source-of-truth` check's, never yours.

What you verify:

1. **Core internal consistency**
   - The table of commands (`.claude/reference/commands.md`) ↔ actual
     skills in
     `.claude/skills/*/SKILL.md` (the reviewers' contracts excepted);
     described agents ↔ `.claude/agents/`; every skill an agent names
     in its front-matter (`skills:`) exists as
     `.claude/skills/<name>/SKILL.md` — Claude Code skips a missing
     one silently.
   - Scripts on disk ↔ the index of the scripts
     (`.claude/reference/scripts.md`, made from the scripts' headers;
     POS.2100): every file in `scripts/` has its row there or stands
     among the modules, its governing rule in CLAUDE.md where it has
     one, and nothing named there is missing on disk.
   - README ↔ CLAUDE.md and the table of commands: same chain, same
     conventions, same command
     set, no contradictions — never currency: the README and the
     release notes are renders regenerated at the release after this
     check; a claim in the README that CLAUDE.md or the intent no
     longer supports is a recipe defect, fixed in the recipe.
   - `templates/` agree with the conventions as CLAUDE.md,
     Versioning & status and ID scheme, state them, the prefixes as
     the table of `.claude/reference/id-prefixes.md` has them:
     front-matter fields, the history companion, prefixes, numbering,
     statuses.
2. **Core ↔ forge intent**
   - Every POS is honoured by the core documents; nothing withdrawn or
     rejected (REJ items, closed THR items) is still advertised
     anywhere in the core.
   - Decisions referenced from the intent exist in `decisions.md` and
     every DEC record is reflected in the intent where it applies.
3. **Rename/removal sweep** — grep for the old names recorded in DEC
   records (e.g. a renamed command) and for terms the principal has
   explicitly dropped; only historical records (history companions,
   DEC, REJ, reviews, challenges, research) may still contain them.

Cost: the core files once, the intent's positions once; minutes at
most, so that a release can afford you every time.
