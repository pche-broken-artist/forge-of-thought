---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 554af7d93dd95a73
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

This page tells you how `/document` makes the pages of the documentation and their index, and what you have at the end. It is for a user who runs the command on a project and for an extender who runs it on the engine. The documentation is described in [The documentation](../about/the-documentation.md).

## When to use it

Use it when the pages are missing or out of date: after the intent or any owner of a page has changed, or when a release has reported the index's age. Claude never runs it on its own judgement. A release by hand reports the index's age against the intent's version and offers the command. A release with `--auto` asks once, before anything runs, and the default is yes. How a release does this is described in [Release a version](release-a-version.md).

## The command

```
/document [slug]
```

The run asks you nothing. Two forms exist:

- Bare, `/document` generates the documentation of the engine into `docs/`. The documentation map (the file that holds one entry per page and everything a page is made from) lies beside the ledger of `projects/forge`, the forge's own project.
- With a slug, for example `/document my-project`, it generates that project's documentation into `projects/my-project/docs/`. The map lies beside that project's ledger.

The bare form needs `projects/forge` cloned beside the engine. Whoever develops the engine has it cloned, and no user has it. Why this is so is described in [Projects and the engine](../about/projects-and-the-engine.md).

The run goes on `main` only. It refuses a repository that is behind its origin or diverged from it, and one whose origin could not be reached. The pages are written in the project's language, as its artefacts are.

For a project, the planner (the agent that writes the map) reads these things:

- the project's briefs, intent and threads
- the layers below the intent
- its ledger
- the indexes of `sources/` and `research/`
- its recipes
- whatever its documents point to on disk

A project has no setting of its own for what else to document.

## What happens

1. The previous map is taken from git into the engine's working folder `tmp/`. You should now see the path of the previous map, or `none` where the map was never committed.
2. A planner reads the target on disk and writes the map. Its task names the open findings of the last documentation report that concern the map. You should now see the planner's counts and its list of what did not fit.
3. A script computes the state of every page from the content of its inputs and of the rule the pages are made by, and writes one task per page. The states are:
   - `new`: no page exists at the path.
   - `regenerate`: a page exists and its inputs or its entry changed.
   - `keep`: a page exists and nothing changed.
   - `remove`: a page no entry names, or one whose entry the planner marked for removal.

   You should now see a summary of the states.
4. Pages that lost their entry are deleted. You should now see which pages were removed.
5. Claude says how many pages it is about to make and on which models, before it launches the writers. One writer per page then makes it from its entry and its inputs alone. You should now see each writer return.
6. A script derives the index from the map. You should now see `README.md` in the documentation folder.
7. A script checks every page. A page that fails is regenerated once, and a page that fails twice is left out of the documentation. You should now see the check's result.

`docs/videos/` and `docs/articles/` of the engine are not part of the documentation, and the run leaves them alone. The index lists the articles. These folders are described in [The public folders of the engine](../about/the-public-folders.md).

## What you have afterwards

- the counts of pages new, regenerated, kept and removed
- the check's result
- the ledger remade, so that its Renders table carries the index
- a report of the run in `reviews/`, named `YYYY-MM-DD-check-documentation.md`, which holds what the run could not place

The report has one finding per matter:

- a fact no file owns
- a matter on which the map and an owner disagree
- a claim the map asked for and no input carried
- a place where a writer wanted a reason and none is recorded

A run that leaves nothing files no report.

The findings are settled by walkthrough, as a check's are (see [Check conformance](check-conformance.md)). A mend lands in the file that owns the matter, never on a page. How to change a page through its owners is described in [Change a documentation page](../extend/change-a-documentation-page.md).

## If something goes wrong

- The run refuses to start when the repository is not on `main`, is behind or diverged from its origin, or its origin could not be reached. Bring the repository level with its origin first.
- A bare run needs `projects/forge` beside the engine. Without it the run has no map to write.
- A page that fails the check twice is left out: it is deleted and its entry is marked `remove` in the map. Claude says so aloud and does not mend the page by hand. Mend the owner of the matter instead and run the command again.

The three scripts and their options are in [Scripts](../reference/scripts.md). Terms of the forge are in the [Glossary](../reference/glossary.md).

## A worked example

The closing report of a run on a project with the placeholder slug `my-project`:

```
Pages: <n> new, <n> regenerated, <n> kept, <n> removed.
Check: all pages pass.
Ledger of my-project remade; its Renders table carries the index.
Report filed: reviews/<date>-check-documentation.md, 2 findings.
  1. (medium) A fact no file owns: the support hours are on no
     document of the project.
  2. (low) A writer wanted a reason for the choice of the
     second supplier and none is recorded.
```

You settle the two findings by walkthrough. For the first you give the fact a home in the file that should own it. For the second you record the reason in the owner. The page is then regenerated by the next run.

## See also

- [The documentation](../about/the-documentation.md): what the documentation is, for whom, and why it is generated.
- [Change a documentation page](../extend/change-a-documentation-page.md): how a page is changed through its owners.
- [Check conformance](check-conformance.md): how a report's findings are settled by walkthrough.
- [Release a version](release-a-version.md): the release that reports the documentation's age and offers the run.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` the run leaves alone.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own that whoever develops the engine clones beside it.
- [Scripts](../reference/scripts.md): the three documentation scripts with their options.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
