---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 5c8316549ac2e362
inputs:
  - .claude/skills/document/SKILL.md
  - .claude/agents/docs-planner.md#What you read
  - .claude/skills/docs-contract/SKILL.md#What must never reach a page or the map
  - .claude/skills/release/SKILL.md
  - scripts/docs-state.py
  - scripts/docs-index.py
  - scripts/docs-check.py
  - projects/forge/10-intent.md#REJ.0500
  - projects/forge/10-intent.md#POS.1980
---

# Generate the documentation

This page describes `/document`, the command that generates the
documentation of the engine or of one project: pages of one topic each,
and an index. It is for the user who wants the documentation of a
project and for the extender who regenerates the engine's own. What the
documentation is and why it is generated is explained in
[The documentation](../about/the-documentation.md).

## When to use it

Use it when the pages are missing or older than the intent they
describe. The command asks nothing while it runs. It makes no page by
hand: what is wrong on a page is mended in the file that owns the
matter, and the page is regenerated (see
[Change a documentation page](../extend/change-a-documentation-page.md)).

## The command

```
/document [slug]
```

Bare, the target is the engine:

- the pages land in `docs/`;
- the documentation map (the file that lists every page with the
  inputs it is made from) is written beside the ledger of
  `projects/forge`;
- the forge's own project must therefore be cloned beside the engine.
  Whoever develops the engine has it; a user who only clones the
  engine does not, and does not need it. Why it is a repository of its
  own is in [Projects and the engine](../about/projects-and-the-engine.md).

With a slug, for example `/document my-project`, the target is that
project:

- the pages land in `projects/my-project/docs/`;
- the map lies beside the project's ledger (the file that holds the
  project's state, made from its documents when it is read);
- the pages are written in the project's language, as its artefacts
  are.

For a project, the planner reads:

- the briefs;
- the intent;
- the threads;
- the layers below the intent;
- the ledger;
- the indexes of `sources/` and `research/`;
- the recipes;
- whatever those documents point to on disk.

A project has no setting of its own for documenting more than that.

The command runs on `main` only. It refuses a repository that is behind
its origin or has diverged from it, and one whose origin could not be
reached.

## What happens

The run is carried out by two kinds of subagent (an agent Claude
launches that sees nothing of the conversation): one planner and one
writer per page. Three scripts do the computing.

1. The previous map is taken from git into the engine's working folder
   `tmp/`. You should now see a path printed, or `none` when there is
   no earlier map.
2. A planner reads the target on disk and writes the map. Its task
   names the open findings of the last documentation report that
   concern the map, so that it brings those entries to their owners'
   wording. You should now see the map written beside the ledger.
3. A script computes the state of every page from the content of its
   inputs and of the rule the pages are made by, and writes one task per
   page. You should now see each page counted as one of:
   - new: no page exists at its path;
   - regenerate: a page exists and an input or the rule changed;
   - keep: a page exists and nothing changed;
   - remove: a page that no entry of the map names any longer.
4. Pages that lost their entry are deleted. You should now see which
   ones were removed.
5. Claude says how many pages it is about to make and on which models,
   then launches the writers. Each writer makes one page from its
   entry and its inputs alone. You should now see the writers' pages
   appear under `docs/`.
6. A script derives the index, `README.md` of the documentation, from
   the map. You should now see the index with one line per page, and a
   section for the articles where the engine has any.
7. A script checks every page. It verifies that:
   - every page the map names exists and no other page lies there;
   - every relative link to a Markdown file resolves;
   - no page carries a long dash in its prose;
   - every page opens with a front-matter;
   - no page carries a fact of the instance: a value of the local
     instance file, an e-mail address, or the absolute path of a
     machine.

   A failing page is regenerated once. One that fails twice is left out
   of the documentation. You should now see the check pass.
8. The ledger is remade, so that its Renders table carries the index.
   You should now see the index in that table.

`docs/videos/` and `docs/articles/` of the engine are not the
documentation's. The run leaves them alone, and the index lists the
articles. See [The public folders of the engine](../about/the-public-folders.md).

## What you have afterwards

Claude reports:

- the pages new, regenerated, kept and removed;
- the check's result.

Then it files what the run could not place as a report of the run in
`reviews/`, named as a check's report is. It holds one finding per
matter:

- a fact that no file owns;
- a matter on which the map and an owner disagree;
- a claim the map asked for and no input carried;
- every place where a writer wanted a reason and none is recorded.

The findings are settled by walkthrough, as a check's findings are (see
[Check conformance](check-conformance.md)). A mend lands in the file
that owns the matter, never on a page. A run that leaves nothing files
nothing.

## If something goes wrong

- The repository is not on `main`, is behind or has diverged from its
  origin, or its origin could not be reached: the command refuses and
  offers `/pull`.
- A page fails the check: it is regenerated once with the failure
  named. A page that fails twice is deleted and its entry marked as
  removed in the map by hand, and Claude says so aloud. It is never
  mended by hand.
- An input the map names is missing on disk: the page is regenerated
  and its writer reports the gap in the run's report.

## A release and the documentation

A release never runs `/document` on its own judgement. When you release
by hand, it reports the age of the index against the intent's version
and offers the command in one sentence. On your word it runs, before
the renders; on no word, nothing runs. With `--auto` the release asks
once before anything runs, and the default is yes. See
[Release a version](release-a-version.md).

## A worked example

A generic closing report of a run for a project `my-project`:

```
Documentation of my-project
  pages: 2 new, 3 regenerated, 11 kept, 1 removed
  check: passed
  ledger: remade, the index is in its Renders table
Report of the run: reviews/<date>-check-documentation.md
  1 medium: a fact no file owns (how a draft is archived)
  1 low: a reason wanted on the page "Why a thread is closed",
         the reason is not recorded
```

The medium finding waits for a home: you give the fact to the file that
should own it, and the page is regenerated on the next run. The low
finding is settled the same way, by recording the reason in its owner.

## See also

- [The documentation](../about/the-documentation.md): what the documentation is, for whom, and why it is generated.
- [Change a documentation page](../extend/change-a-documentation-page.md): how a page is changed through its owners.
- [Check conformance](check-conformance.md): how a report's findings are settled by walkthrough.
- [Release a version](release-a-version.md): the release that reports the documentation's age and offers the run.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` the run leaves alone.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own that whoever develops the engine clones beside it.
- [Scripts](../reference/scripts.md): the three documentation scripts with their options.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
