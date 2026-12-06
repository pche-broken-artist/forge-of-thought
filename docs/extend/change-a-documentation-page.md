---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 25db3a442dff881a
inputs:
  - .claude/skills/document/SKILL.md
  - .claude/skills/docs-contract/SKILL.md
  - .claude/agents/docs-planner.md
  - .claude/agents/docs-writer.md
  - scripts/docs-state.py
  - scripts/docs-check.py
  - templates/recipe-readme.md#Pinned facts (not rendered)
  - projects/forge/10-intent.md#POS.1450
---

# Change a documentation page

A page of the documentation is a generated file, and this page shows
the extender how to change what a page says, which pages exist, or
what the check of the pages refuses, without editing a page. A page
is never edited by hand. The reason is that the next run of
`/document` writes the page again from the files that own its matter,
and a mend made on the page is gone. Only a mend in the owning file
survives, and the page takes it at the next run. Running the command
itself is described on
[Generate the documentation](../use/generate-the-documentation.md).

## When to use it

- A page says something wrong, out of date or unclear.
- Every page should have a different shape, or a page of one kind
  should carry a different kind of content.
- A page is missing, is not needed, or is written for the wrong
  reader.
- A page needs a fact that no file of the project holds.
- The check of the pages refuses a page it should accept, or accepts
  what it should refuse.

## What you do

Find the file that owns the matter, change that file, and run:

```
/document
```

Bare, the command documents the engine. With a project's slug, such
as `/document example-project`, it documents that project.

Which file owns the matter depends on what you want to change:

| What you want to change | The file to change |
|---|---|
| What one page says | The file the page draws on: the page's front-matter lists it under `inputs` |
| The shape every page has, or what content a page of each kind carries | The writer's definition `.claude/agents/docs-writer.md` and the documentation contract `.claude/skills/docs-contract/SKILL.md` |
| Which pages exist, and which reader each page is for | The planner's definition `.claude/agents/docs-planner.md`, and the documentation position of the forge's own intent |
| A fact a page needs and no file holds | The section "Pinned facts (not rendered)" of the project's readme recipe, whose skeleton is `templates/recipe-readme.md` |
| What the check of the pages refuses | The check script `scripts/docs-check.py` |

A change to a file of the forge is made as any change of the forge is
made: see [Make a change to the forge](how-a-change-is-made.md).

## What happens

1. **Find the owner.** Open the page and read its front-matter. The
   `inputs` field names every file, or part of a file, the page was
   made from. A part is named after `#`: a section by its heading, or
   an item by its ID. The fields of the front-matter are listed on
   [Documentation map](../reference/documentation-map.md).
   You should now see the file, or the section of a file, where the
   wrong statement comes from.

2. **Change the owner.** Mend the matter in that file, never on the
   page.
   You should now see the corrected wording in the owning file, and no
   change in `docs/`.

3. **Run `/document`.** The run remakes only the pages whose inputs,
   entry or generating rule changed. Whether a page is remade is
   computed by `scripts/docs-state.py` from a hash of its inputs, never
   judged. A page that names only a part of a file is hashed on that
   part alone. A change elsewhere in that file leaves the page as it
   is.
   You should now see, in the run's report, the pages counted as new,
   regenerated, kept and removed, and the page you meant among the
   regenerated ones.

4. **Read the result of the check.** At the end of the run the pages
   are checked by `scripts/docs-check.py`.
   You should now see the check's result in the run's report.

5. **Settle what the run could not place.** The run files a report of
   its own in `reviews/`, named `reviews/YYYY-MM-DD-check-documentation.md`.
   It holds one finding per matter, settled by walkthrough (one item
   per message, each closed by a verdict of the principal, that is the
   person whose thinking is forged), as described on
   [Check conformance](../use/check-conformance.md). The mend of each
   finding lands in its owner, never on a page.
   You should now see each finding settled and its mend in the owning
   file.

### Changing the shape of every page

The writer's definition and the documentation contract are hashed
together with every page's inputs. Their whitespace is normalised
before the hash. A changed sentence in either file therefore
regenerates every page. A re-wrap of their lines regenerates nothing.

The rules of the planner do not regenerate pages by themselves. They
reach the pages through the entries the planner writes into the map.

### Changing which pages exist

The documentation map (`docs-map.md`, beside the owning project's
ledger, the file of the project's state) is written by the planner,
an isolated subagent, that is a separate agent run that sees nothing
of the conversation. It reads the target on disk and writes the map
again at every run. Editing the map by hand therefore lasts one run
at most. The readers, and the five sections pages are cut into, are
set in the planner's definition and in the documentation position of
the forge's own intent.

### A fact no file holds

The planner lists every fact a page needs and no file supports under
`## Unowned` in the map. The writer leaves such a fact out of the
page. The home for it is the section "Pinned facts (not rendered)" of
the project's readme recipe:

- it holds facts of the project that no file of the project owns yet,
  such as prerequisites, how a tool is installed, or the public home
  of the repository;
- the README does not print them;
- the planner reads them there as an owner;
- one bullet each;
- a bullet is dropped the day a file owns the fact.

### What the check refuses

`scripts/docs-check.py` checks the pages against the map and against
the rules of a page. It refuses:

- an entry of the map not in state `remove` that has no page;
- a page in the documentation folder that the map does not name (the
  index `README.md` excepted);
- a relative link to a `.md` file that does not resolve;
- a long dash (em or en) in the prose of a page (a code span and a
  fenced block are exempt);
- a page that does not open with a front-matter;
- an instance fact (a value of the instance file, an e-mail address
  other than a placeholder at `example.*`, an absolute path of a
  machine, or a pattern given with `--fact`).

The check mends nothing. A false hit, such as a common word that
happens to be a value of the instance file, is answered by adjusting
the rule in the script, not the page.

### After changing an agent's definition

Claude Code loads an agent's definition once per session (one
conversation with Claude Code, from start to end). A change to
`.claude/agents/docs-planner.md` or `.claude/agents/docs-writer.md`
reaches the agents only in a new session.

## What you have afterwards

- The mend in the owning file, where every later run finds it.
- The affected pages regenerated, and every other page kept as it
  was.
- The index `docs/README.md` remade from the map.
- The run's report in `reviews/`, where the run could not place
  something.

## If something goes wrong

- **The run refuses to start.** `/document` runs on `main` only. It
  refuses a repository that is behind or diverged from its origin, or
  whose origin could not be reached.
- **The page did not change.** The page's hash did not change: the
  file you changed is not among the page's `inputs`, or you changed a
  part of the file the page does not name. Check the front-matter
  again.
- **An input is missing.** An input the map names and the disk does
  not have is reported and hashed as missing. The page is regenerated
  and its writer reports the gap.
- **A page fails the check.** It is regenerated once, with the failure
  named in its task. A page that fails twice is reported and left out
  of the documentation: it is deleted and its entry marked `remove` in
  the map. It is never mended by hand.
- **A reason is missing on a page.** Where a page wants a reason and
  no file records one, the page says that the reason is not recorded,
  and the run lists the place as a finding. The reason reaches the
  page once a file records it.

## A worked example

An invented case. A page `docs/use/<job>.md` tells the reader to give
an argument the command no longer takes.

1. Its front-matter lists `.claude/skills/<command>/SKILL.md` among
   its `inputs`. The wrong argument comes from there.
2. You correct the argument in the skill, as a change of the forge.
3. You run `/document`. The state script finds the page's hash
   changed and marks it `regenerate`. Every page that does not draw
   on that skill is marked `keep`.
4. A writer makes the page again from the corrected skill. The check
   passes.
5. The page now gives the right argument. The next run keeps it, until
   the skill changes again.

## See also

- [Generate the documentation](../use/generate-the-documentation.md):
  running the command.
- [Documentation map](../reference/documentation-map.md): the fields
  of an entry and of a page's front-matter.
- [Make a change to the forge](how-a-change-is-made.md): the chain a
  change of the forge goes through.
- [Check conformance](../use/check-conformance.md): how a report's
  findings are settled by walkthrough.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
