---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 8fb997fe5adcc9f8
inputs:
  - .claude/skills/document/SKILL.md
  - .claude/agents/docs-planner.md#What you read
  - .claude/skills/docs-contract/SKILL.md#What must never reach a page or the map
  - .claude/skills/release/SKILL.md
  - scripts/docs-state.py
  - scripts/docs-index.py
  - scripts/docs-check.py
  - projects/forge/10-intent.md#POS.1980
---

# Generate the documentation

`/document` is the command that generates the documentation of the
engine or of a project: pages of one topic each, in a folder `docs/`,
and an index over them. This page is for you if you use the forge and
want the pages made, or if you extend the forge and want to know what
the run does with a change you made. The principal (whoever's
thinking is being forged) types the command; the run asks nothing.
What the documentation is and why it is generated is on
[The documentation](../about/the-documentation.md).

## When to use it

Use it when the owners of the pages have changed (the intent, the
definitions, the scripts, the templates) and the pages should follow.
A page is never edited by hand: a wrong page is mended in the file
that owns the matter, and the page is made again. How that is done
is on [Change a documentation page](../extend/change-a-documentation-page.md).

## The command

```
/document [slug]
```

- Bare, the target is the engine. The pages land in `docs/` at the
  engine root. The map (the documentation map, the file the pages are
  made from) lies beside the ledger of `projects/forge`, the forge's
  own project. That project must therefore be cloned beside the
  engine. Whoever develops the engine has it so; a user who only
  uses the engine does not, and nothing a user runs reads it. Why it
  is a repository of its own is on
  [Projects and the engine](../about/projects-and-the-engine.md).
- With a slug, the target is that project. The pages land in
  `projects/<slug>/docs/`, and the map lies beside the project's
  ledger. The planner reads what its definition names for a project,
  and nothing a project would set for itself.

The pages are written in the project's language, as its artefacts
are.

The command runs on `main` only. It refuses a repository that is
behind its origin or has diverged from it, and one whose origin could
not be reached.

## What happens

1. The previous map is taken from git into the engine's working
   folder `tmp/`. You should now see the path of that file printed,
   or `none` where the map was never committed.
2. A planner (a subagent, an isolated agent that sees nothing of the
   conversation) reads the target on disk and writes the map. Its
   task names the open findings of the last documentation report that
   concern the map, and the file it writes its report to. You should
   now see the map beside the ledger and the planner's report in the
   working folder.
3. A script computes the state of every page from the content of its
   inputs and of the rule the pages are made by. The states are:
   - `new`: no page exists at the path.
   - `regenerate`: the page exists, and an input or the rule changed.
   - `keep`: the page exists and nothing changed.
   - `remove`: the page lost its entry in the map.

   The script writes one task per page that is new or to be
   regenerated, and counts the mirrored and the derived pages. You
   should now see these counts in the script's summary.
4. Pages that lost their entry are deleted. Claude says which. You
   should now see the list of the removed pages.
5. Claude says how many pages it is about to make and on which models
   before it launches the writers. You should now see that line, and
   the writers start at once, without a question.
6. One writer per page makes the page from its entry and its inputs
   alone and writes its report to the file its task names. You should
   now see the pages in the target's `docs/`.
7. A script derives the index from the map. You should now see
   `README.md` in `docs/`, one line per page, grouped by section.
8. A script checks every page against the map and the rules of a
   page, and writes the failures of a failing page into that page's
   task. The page is regenerated once from that task. A page that
   fails twice is left out of the documentation and said aloud; it is
   never mended by hand. You should now see the check's result.
9. The owning project's ledger is remade, so that its Renders table
   carries the index. Claude reports the counts and the check's
   result, and files what the run could not place. You should now see
   the closing report.

`docs/videos/` and `docs/articles/` of the engine are not the
documentation's, and the run leaves them alone. The index lists the
articles. What these two folders are is on
[The public folders of the engine](../about/the-public-folders.md).

## What you have afterwards

- The counts of pages new, regenerated, kept and removed.
- The check's result.
- The ledger remade, its Renders table carrying the index.
- A report of the run in `reviews/`, named
  `YYYY-MM-DD-check-documentation.md` after a check, for what the run
  could not place. It is made from the agents' reports, as
  `python scripts/docs-state.py --reports tmp/docs-tasks` prints
  them, with one finding per matter:
  - a fact that no file owns;
  - a matter on which the map and an owner disagree;
  - a claim the map asked for and no input carried;
  - every place where a writer wanted a reason and none is recorded.

  A run that leaves nothing files nothing.

The findings of that report are settled by walkthrough, one item at a
time, as a check's are (see
[Check conformance](check-conformance.md)). A mend lands in the file
that owns the matter, never on a page.

## How a release uses it

A release never runs the documentation on its own judgement. Released
by hand, it reports the age of the index against the version of the
intent and offers the command in one sentence; on your word it runs,
on your no or silence nothing runs. With `--auto` the release asks
once before anything runs whether the documentation is made, the
default being yes. See [Release a version](release-a-version.md).

## If something goes wrong

- The repository is not on `main`, is behind or diverged from its
  origin, or its origin could not be reached: the run refuses and
  makes nothing. Bring the repository level first.
- A page fails the check twice: it is deleted from the documentation,
  its entry is marked `remove` in the map by hand, and Claude says so.
  The cause is mended in the owner of the page, and the next run makes
  the page again.
- An input that the map names is missing on disk: the page is
  regenerated and its writer reports the gap, which reaches the run's
  report as a finding.

## A worked example

A closing report, with placeholders for what a run counts:

```
Documentation of <slug>: pages new <n>, regenerated <n>, kept <n>,
removed <n>.
Check: all pages pass.
Ledger remade; its Renders table carries docs/README.md.
Filed: reviews/<date>-check-documentation.md, <n> findings
  (1 fact no file owns, 1 reason not recorded).
```

You would then work the filed findings by walkthrough. A run with
nothing to place ends the same way without the last line.

The scripts that do the computing, the index and the check, with
their options, are on [Scripts](../reference/scripts.md). Terms of the
forge are in the [Glossary](../reference/glossary.md).

## See also

- [The documentation](../about/the-documentation.md): what the documentation is, for whom, and why it is generated.
- [Change a documentation page](../extend/change-a-documentation-page.md): how a page is changed through its owners.
- [Check conformance](check-conformance.md): how a report's findings are settled by walkthrough.
- [Release a version](release-a-version.md): the release that reports the documentation's age and offers the run.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` the run leaves alone.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own that whoever develops the engine clones beside it.
- [Scripts](../reference/scripts.md): the three documentation scripts with their options.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
