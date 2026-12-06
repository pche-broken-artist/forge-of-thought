---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 485437c3c0a93bca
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
engine or of a project: one page per topic and an index, made in one
run that asks you nothing. This page is for the user who documents a
project of their own and for the extender who regenerates the pages of
the engine. Here the principal, the person whose thinking is being
forged, is the one who runs it. For what the documentation is and why
it is generated, see [The documentation](../about/the-documentation.md).

## When to use it

Use it when the pages are missing or out of date: after the owners of
a page (the intent, a definition, a script) have changed, or when a
release reports that the index is older than the intent. A page is
never edited by hand. A wrong page is mended in the file that owns the
matter, and the page is regenerated; see
[Change a documentation page](../extend/change-a-documentation-page.md).

## The command

```
/document [slug]
```

Bare, the command documents the engine:

- The pages land in `docs/` at the engine root.
- The documentation map lies beside the ledger of `projects/forge`.
  The map is the file that lists every page with what it is made
  from, and it is never shown to the reader. The ledger is the file
  that holds the state of a project, made when it is read.
- `projects/forge` is the forge's own project. It must be cloned
  beside the engine, as it is on the machine of whoever develops the
  engine. A user who has cloned the engine alone has no such project,
  so the bare command is not theirs to run. See
  [Projects and the engine](../about/projects-and-the-engine.md).

With a slug, for example `/document my-project`, the command documents
that project:

- The pages land in `projects/<slug>/docs/`.
- The map lies beside the project's own ledger.
- The planner reads what a project has: its briefs, intent, threads,
  the layers below the intent, its ledger, the indexes of `sources/`
  and `research/`, its recipes, and whatever its documents point to on
  disk. It reads nothing a project would set for itself.

The pages are written in the project's language, as its artefacts are.

The command runs on `main` only. It refuses a repository that is
behind or diverged from its origin, and one whose origin could not be
reached.

`docs/videos/` and `docs/articles/` of the engine are not the
documentation's, and the run leaves them alone. The index lists the
articles. See
[The public folders of the engine](../about/the-public-folders.md).

## What happens

1. The previous map is taken from git into the engine's working folder
   `tmp/`. You should now see a path printed, or `none` where the map
   was never committed.
2. A planner, an agent that runs in isolation and sees nothing of the
   conversation, reads the target on disk and writes the map. Its
   task names the open findings of the last documentation report that
   concern the map, so that it brings those entries to their owners'
   wording. You should now see the map written beside the ledger.
3. A script computes the state of every page from the content of its
   inputs and of the rule the pages are made by. The state is one of
   four words:
   - `new`: there is no page yet.
   - `regenerate`: a page exists and an input or the rule changed.
   - `keep`: a page exists and nothing changed.
   - `remove`: a page exists that no entry names, or its entry is
     marked for removal.

   The script writes one task per page that is new or to regenerate.
   You should now see a summary of the four counts.
4. Pages that lost their entry are deleted. You should now see which
   pages were removed.
5. Claude says how many pages it is about to make and on which models,
   then launches the writers. A writer is an isolated agent, one per
   page, that makes its page from its entry and its inputs alone.
   Mirrored pages and derived pages may run on different models, which
   is why Claude names them. You should now see the writers' reports
   come back.
6. A script derives the index from the map, deterministically and
   without a model. You should now see `docs/README.md` rewritten.
7. A script checks every page. It verifies these things:
   - Every entry has its page, and no page lacks an entry.
   - Every relative link to a Markdown file resolves.
   - No long dash stands in the prose.
   - Every page opens with front-matter.
   - No instance fact appears: no value of the local instance file,
     no e-mail address but a placeholder, no absolute path of a
     machine.

   A failing page is regenerated once with the failure named. A page
   that fails twice is left out of the documentation: it is deleted
   and its entry is marked for removal in the map. You should now see
   the check's result.
8. The ledger of the owning project is remade, so that its Renders
   table carries the index. Claude then reports the counts and files
   what the run could not place. You should now see the closing
   report.

## What you have afterwards

- The pages in `docs/` (or `projects/<slug>/docs/`) and the index
  `docs/README.md`.
- The counts of pages new, regenerated, kept and removed, and the
  result of the check.
- The ledger remade, with the index in its Renders table.
- A report of the run in `reviews/`, named
  `reviews/YYYY-MM-DD-check-documentation.md`, under the name of a
  check. It holds one finding per matter the run could not place:
  - a fact that no file owns;
  - a matter on which the map and an owner disagree;
  - a claim the map asked for and no input carried;
  - every place where a writer wanted a reason and none is recorded.

A run that leaves nothing files nothing.

The findings are settled by walkthrough, as a check's are; see
[Check conformance](check-conformance.md). A mend lands in the file
that owns the matter, never on a page. A fact without an owner waits
until the principal gives it a home.

## Releases and the documentation

A release never runs the documentation on its own judgement. A release
by hand reports the age of the index against the intent's version and
offers `/document`. With `--auto` the release asks once, before
anything runs, whether the documentation runs, and the default is yes.
See [Release a version](release-a-version.md).

## If something goes wrong

- The repository is not on `main`: the command stops. Return to `main`
  and run it again.
- The repository is behind or diverged from its origin, or the origin
  could not be reached: the command refuses.
- A page fails the check twice: it is left out and said aloud. Mend
  the owner of the matter, then run the command again.
- A writer reports an input that is missing: the page is made without
  it and the gap is filed in the report of the run.

The scripts behind the three steps and their options are in
[Scripts](../reference/scripts.md). The terms of the forge are in the
[Glossary](../reference/glossary.md).

## A worked example

The closing report of a run on a project with the slug `my-project`.
The numbers are placeholders.

```
Documentation of my-project, written into projects/my-project/docs/
Pages: <n> new, <n> regenerated, <n> kept, <n> removed
Check: passed
Ledger remade; its Renders table carries docs/README.md
Filed: projects/my-project/reviews/YYYY-MM-DD-check-documentation.md
  1 finding, medium: a fact no file owns
  1 finding, low: a reason wanted by a writer and not recorded
```

Each filed finding is then settled by walkthrough, and the mend goes
to the file that owns the matter.

## See also

- [The documentation](../about/the-documentation.md): what the documentation is, for whom, and why it is generated.
- [Change a documentation page](../extend/change-a-documentation-page.md): how a page is changed through its owners.
- [Check conformance](check-conformance.md): how a report's findings are settled by walkthrough.
- [Release a version](release-a-version.md): the release that reports the documentation's age and offers the run.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` the run leaves alone.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own that whoever develops the engine clones beside it.
- [Scripts](../reference/scripts.md): the three documentation scripts with their options.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
