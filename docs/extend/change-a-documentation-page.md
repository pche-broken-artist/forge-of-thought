---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: aa738ac69a22152b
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

A documentation page is a generated file in `docs/`, made from the
files that own its topic, and you change it by changing those files,
never the page. This page is for the extender: whoever wants a page to
say something else, wants a page added or removed, wants every page
shaped differently, or wants to know what the check of the pages
refuses. It shows where each kind of change lands and how the page
then follows.

## When to use it

Use it when a page of `docs/` is wrong, missing, or shaped in a way
you want changed. Do not open the page in an editor. The next run of
`/document` writes the page again from its owners, and a mend made on
the page is gone. Only a mend in the file that owns the matter
survives, and the page takes it at the next run.

## What you do

First find the owner. Every page opens with a front-matter, and its
`inputs` list names the files, or the parts of files, the page was made
from. A part is named after `#`: a section by its heading, an item by
its ID. The fields of the front-matter are listed on
[Documentation map](../reference/documentation-map.md).

Then mend the file that fits what you want to change:

| What you want to change | Where the change lands |
|---|---|
| What one page says | the owning file its front-matter lists under `inputs` |
| The shape every page has, or what kind of content a page of each kind carries | the writer's definition `.claude/agents/docs-writer.md` and the documentation contract `.claude/skills/docs-contract/SKILL.md` |
| Which pages exist, what each is about, who reads it | the planner's definition `.claude/agents/docs-planner.md`, which holds the readers and the outline, and the position of the forge intent on the documentation |
| A fact a page needs that no file owns | the section "Pinned facts (not rendered)" of the project's readme recipe, made from `templates/recipe-readme.md` |
| What the check refuses | the check script `scripts/docs-check.py` |

A change to the forge's own files goes through the chain every change
of the forge goes through; that chain is on
[Make a change to the forge](how-a-change-is-made.md).

Then run the documentation command:

```
/document
```

For a project rather than the engine, add its slug, such as
`/document my-project`. Running the command in full is on
[Generate the documentation](../use/generate-the-documentation.md).

## What happens

1. **The planner writes the map.** The planner (an isolated subagent,
   that is, a separate run of Claude that sees only its task) reads
   the target on disk and writes the documentation map at every run:
   one entry per page, with the files each page is made from. A page
   you added to the outline gets its entry here; a page with no
   material any more is marked `remove`. The planner's rules reach the
   pages only through the entries it writes.
   You should now see the map `docs-map.md` beside the owning
   project's ledger (the file of the project's state, made at read
   time), and the planner's Unowned list in the report.
2. **The state script decides which pages are stale.** It hashes each
   entry together with the content of every input it names. A part of
   a file is hashed as that part. Because of this, a change elsewhere
   in the file leaves the page as it is. The writer's definition and
   the contract are hashed with the inputs, their whitespace
   normalised. So a change of a sentence in either regenerates every
   page, and a re-wrap of their lines regenerates nothing. The hash is
   compared with the `inputs-hash` the page carries: `new` where no
   page exists, `regenerate` where the hashes differ, `keep` where
   they agree. The state is computed, never judged.
   You should now see your page listed as `regenerate` in the
   script's summary.
3. **Pages without an entry are removed.**
   You should now see the run say which pages it deleted.
4. **The writers remake the stale pages.** One writer (a subagent like
   the planner) makes each `new` or `regenerate` page alone, from its
   entry and the inputs it names, read from disk.
   You should now see the page in `docs/` with the new wording and a
   new `inputs-hash` in its front-matter.
5. **The index is derived** from the map.
   You should now see `docs/README.md` list the page.
6. **The check runs over every page.**
   You should now see the check report no failure.
7. **The run files what it could not place.** A fact with no owner, a
   disagreement of the map and an owner, and a reason a page wants and
   no file records are each a finding of the run. They are filed as a
   check's report, `reviews/YYYY-MM-DD-check-documentation.md`. The
   unowned facts and the disagreements are of medium severity, an
   unrecorded reason of low.
   You should now see that report among the reviews, when the run
   met any such matter.

### What the check refuses

The check mends nothing. It refuses:

- an entry of the map, not marked `remove`, that has no page;
- a page in `docs/` that the map does not name (the index
  `README.md` excepted);
- a relative link to a `.md` file that does not resolve;
- a long dash (em or en) in the prose of a page; a code span and a
  fenced block are exempt, since a literal is copied as its owner has
  it;
- a page that does not open with a front-matter;
- an instance fact: a value of the instance file `CLAUDE.local.md` at
  the engine root, looked for outside web addresses;
- an e-mail address, but a placeholder at `example.*`;
- an absolute path of a machine (a drive letter, a user's home
  directory);
- any pattern you give with `--fact`.

## What you have afterwards

The page says what its owner now says, and carries the hash of the
inputs it was made from. Every other page whose inputs did not change
is kept as it was. The mend lives in the owning file, so the next run
keeps it.

## If something goes wrong

- **The page fails the check.** The run regenerates it once, with the
  failure named in its task. A page that fails twice is reported and
  left out of the documentation: it is deleted and its entry is
  marked `remove` in the map by hand. It is never mended by hand.
- **The check hits a common word.** A match is printed with its line,
  so a false hit (a common word that happens to be a value of the
  instance) is seen. The rule is adjusted, not the page.
- **A page needs a fact no file owns.** The planner lists it under
  Unowned and the writer leaves it out. Nothing is invented to fill
  the gap. The fact waits until the principal (the person whose
  thinking the forge works on, with final say over its content) gives
  it a home, such as the section "Pinned facts (not rendered)" of the
  readme recipe. There each fact is one bullet, dropped the day a file
  owns it.
- **A page wants a reason no file records.** The page says that the
  reason is not recorded, and the run lists the place. The reason,
  where the principal wants one, enters the intent and reaches the
  page at the next run.
- **The run filed a report.** Its findings are settled by
  walkthrough (one finding at a time, each closed with the
  principal's verdict), as on
  [Check conformance](../use/check-conformance.md). The mend lands in
  the owner, never on a page.
- **You changed the planner's or the writer's definition, and the run
  ignores it.** Claude Code loads an agent's definition once per
  session (one continuous conversation with Claude). A change to
  `docs-planner.md` or `docs-writer.md` reaches the agents only in a
  new session. Within the session that changed one, the changed rule
  is passed in the task, and the report says so.
- **An input named in the map is gone.** The state script reports it
  and hashes it as missing. The page is regenerated, and its writer
  reports the gap.

## A worked example

Say a page under `docs/use/` tells you that a command takes no
argument, while the command takes a slug.

1. You open the page and read its front-matter. Its `inputs` list
   names `.claude/skills/<command>/SKILL.md`.
2. You read that skill and find the slug missing from its
   `argument-hint`. You mend the skill, and the mend goes through the
   chain every change of the forge goes through.
3. You run `/document`. The state script hashes the skill afresh. The
   hash differs from the one the page carries, so the page is marked
   `regenerate`, and every page that does not draw on the skill is
   marked `keep`.
4. A writer remakes the page from the mended skill. The check finds
   no failure.
5. The page now names the slug. The next run keeps it so, because the
   slug lives in the skill.

Had you corrected the page alone, the skill would still lack the slug,
and the next run that regenerated the page would have written the old
sentence back.

## See also

- [Generate the documentation](../use/generate-the-documentation.md): running the command.
- [Documentation map](../reference/documentation-map.md): the fields of an entry and of a page's front-matter.
- [Make a change to the forge](how-a-change-is-made.md): the chain a change of the forge goes through.
- [Check conformance](../use/check-conformance.md): how a report's findings are settled by walkthrough.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
