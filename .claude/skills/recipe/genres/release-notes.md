---
description: Compose or iterate a thought project's release-notes recipe — one section per release in six fixed groups, derived from the records of the chain's history logs
---

Genre: release-notes. Skeleton: `templates/recipe-release-notes.md`.
Output: `RELEASE-NOTES.md` in the project root (POS.1000 of the forge
intent). Thought projects only — a library has no intent and
therefore no release notes; its history is git.

That every thought project carries this recipe is
`.claude/reference/project-layout.md`'s; when its render is made,
`.claude/skills/release/SKILL.md`'s; the skeleton owns the shape
(POS.0730 of the forge intent).

Role: interviewer, lightly — this genre has few degrees of freedom.
Elicit:
1. **Which companions feed the notes.** The default is every chain
   artefact but the brief — the intent, the assignment, later layers
   as they appear; a project may narrow it (the forge itself reads
   the intent alone).
2. **The reader.** The recipients tracking the project by default; a
   different reader changes what Action required means.

The language question and the composition from the skeleton close
every genre (`/recipe`, step 2).
