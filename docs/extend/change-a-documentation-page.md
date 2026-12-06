---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 855d995ff1ac1657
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

A page of the documentation is a generated file. You change it by
changing the file that owns what it says and running the
documentation command again, never by editing the page. This page is
for the extender. It shows where to make a change: to what a page
says, to the shape every page has, to which pages exist, and to what
the check refuses.

## When to use it

Use it when a page says something wrong, leaves something out, has
the wrong shape, or should not exist.

Do not edit the page itself. The next run of `/document` writes the
page again from its owners, and a mend made on the page is gone. Only
a mend in the file that owns the matter survives. The page takes it
at the next run.

## What you do

1. Find the file that owns the matter (the table below).
2. Change that file, as any change of the forge is made (see
   [Make a change to the forge](how-a-change-is-made.md)).
3. Run the documentation command:

   ```
   /document
   ```

   Bare, it documents the engine into `docs/`. For a project, give
   its slug: `/document <slug>`. How the run goes is described in
   [Generate the documentation](../use/generate-the-documentation.md).

### Where each kind of change is made

| You want to change | Change this | What follows |
|---|---|---|
| What one page says | The file the page names among its `inputs` | The pages that name that file or part are regenerated |
| The shape every page has | `.claude/agents/docs-writer.md` | Every page is regenerated |
| What kind of content a page of each kind carries, the voice, what must never reach a page | `.claude/skills/docs-contract/SKILL.md` | Every page is regenerated |
| Which pages exist, who reads them, the sections | `.claude/agents/docs-planner.md` and the position of the forge intent on the documentation | The planner writes a new map at the next run |
| A fact a page needs and no file owns | The "Pinned facts (not rendered)" section of the project's readme recipe | The planner reads it as an owner at the next run |
| What the check refuses | `scripts/docs-check.py` | The check applies the new rule at the next run |

The rows are explained below.

#### What one page says

Every page opens with a front-matter, and its `inputs:` list names
the files it was made from. A part of a file is named after `#`: a
section by its heading or an item by its ID. That list is where you
find the owner. The fields of the front-matter are described in
[Documentation map](../reference/documentation-map.md).

A run regenerates only the pages whose state changed. The script
`scripts/docs-state.py` hashes, for every entry of the map, the
entry's text together with the content of every input it names. A
part of a file is hashed as that part. A change elsewhere in the same
file therefore leaves the page as it is. The page carries the hash it
was made from as `inputs-hash`, and the two are compared:

- `new`: no page at the path.
- `regenerate`: a page exists and its hash differs, because an input
  or the entry changed.
- `keep`: a page exists with the same hash.

The state is computed, never judged.

#### The shape every page has

The writer's definition (`.claude/agents/docs-writer.md`) holds the
shape of a page and the outline of each kind. The documentation
contract (`.claude/skills/docs-contract/SKILL.md`) holds the kinds of
a page, the voice, the sentence and what must never reach a page.
Both are hashed with the inputs of every page. A change to either
regenerates every page made by the old rule. Their whitespace is
normalised before hashing, so that a re-wrap of the text regenerates
nothing.

#### Which pages exist and who reads them

The map of the documentation is written by the planner (a subagent:
an isolated agent that sees nothing of the conversation and reads
every input from disk). The planner writes the map from the target at
every run, so a change made in the map by hand does not last. The
readers, their order and the five sections of the outline are set in
`.claude/agents/docs-planner.md` and in a position of the forge
intent. Change them there. The planner's rules reach the pages
through the entries it writes.

#### A fact no file owns

A fact a page needs and no file supports is listed by the planner
under `## Unowned` in the map, and the writer leaves it out. Nothing
is invented to fill the gap. The home for such a fact is the section
"Pinned facts (not rendered)" of the readme recipe, from the template
`templates/recipe-readme.md`:

- One bullet per fact, such as a prerequisite, how a tool is
  installed, or the public home of the repository.
- The README does not print them.
- The planner reads them there as an owner.
- A bullet is dropped the day a file owns the fact.

#### What the run could not place

What a run cannot place is filed by the run as a check's report in
`reviews/`, named `reviews/YYYY-MM-DD-check-documentation.md`. A run
cannot place:

- a fact with no owner;
- a matter on which the map and an owner disagree;
- a reason a page wants and no file records.

The report is made from the reports the agents of the run write to
files, printed by `python scripts/docs-state.py --reports
tmp/docs-tasks`. A fact with no owner and a disagreement are medium
findings. An unrecorded reason is a low one; the page itself says
"the reason is not recorded". The findings are settled by walkthrough
(one finding at a time, the principal, that is the person whose
thinking is forged, giving a verdict on each), as described in
[Check conformance](../use/check-conformance.md). The mend lands in
the owner, never on a page.

#### What the check refuses

The check `scripts/docs-check.py` verifies the pages against the map
and the rules of a page, and prints each failure with its file and
line:

- every entry of the map not marked `remove` has its page, and no page
  lies in the documentation directory that the map does not name (the
  index `README.md` excepted);
- every relative link to a `.md` file resolves;
- no long dash (em or en) in the prose of a page; a code span and a
  fenced block are exempt, since a literal is copied as its owner has
  it;
- every page opens with a front-matter;
- no instance fact: the values of `CLAUDE.local.md` at the engine
  root, an e-mail address other than a placeholder at `example.*`, an
  absolute path of a machine, and every `--fact` pattern given.

To change what it refuses, change the script and its header.

## What happens

1. The planner writes the map from the target.
   You should now see the map beside the owning project's ledger (the
   file that holds the project's state), with the planner's report.
2. `scripts/docs-state.py` computes the state of every page and
   writes one task for every page that is `new` or `regenerate`.
   You should now see its summary of the tasks it wrote.
3. Pages marked `remove` are deleted.
   You should now see them named in the run's report.
4. One writer per task writes its page.
   You should now see the pages whose owner you changed rewritten.
5. The index is derived and the check runs.
   You should now see the check's result: every rule holds, or the
   failures with file and line.
6. The run files what it could not place.
   You should now see the report under `reviews/`, where there is
   anything to file.

## What you have afterwards

The page says what its owner now says, and its `inputs-hash` matches
the new content of its inputs. The mend lives in the owning file, so
every later run keeps it.

## If something goes wrong

- **The command refuses to run.** It runs on `main` only, and refuses
  a repository behind or diverged from its origin, or whose origin
  could not be reached.
- **A changed agent definition has no effect.** Claude Code (the
  harness that runs Claude and its agents) loads an agent's definition
  once per session, a session being one conversation with Claude
  Code. A change to `docs-planner.md` or `docs-writer.md` reaches the
  agents only in a new session. Within the session that changed one,
  the changed rule is passed in the task, and the run's report says
  so.
- **An input is missing.** An input the map names and the disk does
  not have is reported and hashed as missing. The page is regenerated
  and its writer reports the gap.
- **A page fails the check.** The check writes the failures into that
  page's task, as a paragraph opening `Regeneration:`. The page is
  regenerated once and the check runs again.
- **A page fails twice.** It is reported and left out of the
  documentation: the page is deleted and its entry marked `remove` in
  the map by hand, said aloud. It is never mended by hand. The mend
  belongs in the owner.

## A worked example

A page in `docs/use/` on the job of a command, here
`docs/use/<job>.md`, says the command takes no argument. The command
does take one.

1. You open the page's front-matter. Its `inputs:` list names
   `.claude/skills/<command>/SKILL.md`.
2. You read that skill. Its argument is missing from its description,
   so the owner is wrong, not the page.
3. You change the skill so that it names the argument, as any change
   of the forge is made.
4. You run `/document`.
5. `scripts/docs-state.py` hashes the skill's new content. Every
   page that names the skill among its inputs gets the state
   `regenerate`. The pages that do not name it stay `keep`.
6. A writer remakes `docs/use/<job>.md` from the changed skill, and
   the check passes.

The page now names the argument. Had you edited the page instead,
the skill would still lack it, and the next run that regenerates the
page would write the old text again.

## See also

- [Generate the documentation](../use/generate-the-documentation.md):
  running the command.
- [Documentation map](../reference/documentation-map.md): the fields
  of an entry and of a page's front-matter.
- [Make a change to the forge](how-a-change-is-made.md): the chain a
  change of the forge goes through.
- [Check conformance](../use/check-conformance.md): how a report's
  findings are settled by walkthrough.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
