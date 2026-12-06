---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: d814219e78077df2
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

`/document` is the command that generates the documentation of the engine or of a project: pages of one topic each and an index, made in one run that asks you nothing. This page is for the user who wants to generate the documentation of a project and for the extender who regenerates the engine's own. What the documentation is and why it is generated is on [The documentation](../about/the-documentation.md).

## When to use it

Use it when the documentation is missing or older than the intent it describes. A release reports that age and offers the command (see below), so you can also wait for the offer.

A page is never edited by hand. Where a page is wrong, the matter is mended in the file that owns it and the page is regenerated; how that goes is on [Change a documentation page](../extend/change-a-documentation-page.md).

## The command

```
/document
```

Bare, the target is the engine. The pages land in `docs/` at the engine root, and the map the pages are made from lies beside the ledger of `projects/forge`, the forge's own project. The ledger is the file that holds the state of every document of a project. That project must therefore be cloned beside the engine, as it is on the machine of whoever develops the engine and on no user's. Why it is a repository of its own is on [Projects and the engine](../about/projects-and-the-engine.md).

```
/document my-project
```

With a slug, the target is that project. The pages land in `projects/my-project/docs/` and the map lies beside that project's ledger. The planner (the agent that writes the map) reads what its definition names for a project: the project's briefs, intent, threads, the layers below the intent, its ledger, the indexes of its sources and research, its recipes and whatever its documents point to on disk. It reads nothing a project would set for itself.

The pages are written in the project's language, as its artefacts are.

The command runs on `main` only. It refuses a repository that is behind or diverged from its origin, and one whose origin could not be reached. The folders `docs/videos/` and `docs/articles/` of the engine are not the documentation's and the run leaves them alone; the index lists the articles. Both are described on [The public folders of the engine](../about/the-public-folders.md).

## What happens

Claude is the machine that runs the steps. A writer is a subagent, an agent that Claude launches and that sees nothing of the conversation.

1. **The previous map is taken.** The map as git last committed it is written into the engine's working folder `tmp/`, so that the planner can bring its entries forward.
   You should now see the path of that file, or `none` where the map was never committed.
2. **The planner writes the map.** A planner reads the target on disk and writes the map. Its task names the open findings of the last documentation report that concern the map, so that it brings those entries to their owners' wording instead of carrying them over. It writes its report to a file of the run.
   You should now see the map beside the ledger and the planner's report.
3. **A script computes the state of every page.** It reads the content of each page's inputs and of the rule the pages are made by, and sets one of four states.
   - new: no page exists at the path
   - regenerate: the page exists and its inputs or the rule changed
   - keep: the page exists and nothing changed
   - remove: the page lost its entry
   It writes one task per page to be made and counts the mirrored and the derived pages. A mirrored page restates what its inputs say. A derived page puts together what no single file says.
   You should now see the counts of the pages to make and of the two kinds.
4. **Pages that lost their entry are deleted.** Claude says which.
   You should now see those files gone.
5. **The writers are launched.** Before it launches them, Claude says how many pages it is about to make and on which models. Then one writer per page makes the page from its entry and its inputs alone and writes its report to the file its task names.
   You should now see the pages in the documentation folder.
6. **A script derives the index.** It makes `README.md` of the documentation folder from the map, one line per page and the articles listed.
   You should now see the index.
7. **A script checks every page.** It writes the failures of a failing page into that page's task. The page is regenerated once from that task. A page that fails twice is left out of the documentation and said aloud; it is never mended by hand.
   You should now see the check's result.
8. **The run is recorded and reported.** Claude remakes the ledger of the owning project, so that its Renders table carries the index. It reports the counts and the check's result. Then it files what the run could not place.
   You should now see the closing report.

## What you have afterwards

- The pages and the index in the documentation folder, minus the pages left out.
- The counts: pages new, regenerated, kept and removed.
- The check's result.
- The ledger remade, its Renders table carrying the index.
- Where the run could not place something, a report of the run in `reviews/`, named `YYYY-MM-DD-check-documentation.md` as a check's report is. It is made from the agents' reports as `python scripts/docs-state.py --reports tmp/docs-tasks` prints them. It holds one finding per matter:
  - a fact no file owns
  - a matter on which the map and an owner disagree
  - a claim the map asked for and no input carried
  - every place where a writer wanted a reason and none is recorded

A run that leaves nothing files nothing.

The findings are settled by walkthrough as a check's findings are, which is described on [Check conformance](check-conformance.md). A mend lands in the file that owns the matter and never on a page. Nothing is invented to fill a gap: a fact without an owner waits for the principal to give it a home. The principal is whoever's thinking is being forged.

## How a release uses it

A release never runs the command on its own judgement. Run by hand, it reports the age of the documentation, the version in the front-matter of `docs/README.md` against the intent's version, and offers `/document` in one sentence. On your word it runs the command before the renders, and on your no or silence it runs nothing. A repository without `docs/` has no age, and that is no finding.

With `--auto`, the release asks once before anything runs whether the documentation runs, and the default is yes. On yes it runs the command as a part of the release and says the models and the number of pages before the writers are launched. The release itself is on [Release a version](release-a-version.md).

## If something goes wrong

- The repository is not on `main`: the command stops. Get back to `main` after saving.
- The repository is behind or diverged from its origin, or the origin could not be reached: the command refuses. Pull first, then run it again.
- The bare command finds no `projects/forge`: the forge's own project is not cloned beside the engine. It is cloned by whoever develops the engine, so a user runs the command with the slug of his own project.
- A page fails the check twice: it is left out of the documentation and said aloud, never mended by hand. Mend the file that owns the matter, then run the command again.

## A worked example

You run `/document my-project` on `main`, with the repository level with its origin.

1. Claude prints `none`: the project's map was never committed.
2. The planner writes `projects/my-project/docs-map.md` beside the ledger.
3. The state script reports every page as new. Claude says that it is about to make the pages, how many of them are mirrored and how many derived, and on which models, and launches the writers.
4. The index is derived and the check passes.
5. Claude remakes the ledger and closes with a report of this shape:

```
Documentation of my-project
  pages: 12 new, 0 regenerated, 0 kept, 0 removed
  check: passed
  ledger: remade, Renders table carries docs/README.md
  filed: reviews/<date>-check-documentation.md, 2 findings
    1. medium: the deadline of the review cycle is named by the map
       and no file owns it
    2. low: a writer wanted a reason for the order of two phases
       and none is recorded
```

The two findings are settled by walkthrough. The first is mended by giving the fact a home in the file that should own it, the second by recording the reason there, and a later run regenerates the pages those files feed.

## See also

- [The documentation](../about/the-documentation.md): what the documentation is, for whom, and why it is generated.
- [Change a documentation page](../extend/change-a-documentation-page.md): how a page is changed through its owners.
- [Check conformance](check-conformance.md): how a report's findings are settled by walkthrough.
- [Release a version](release-a-version.md): the release that reports the documentation's age and offers the run.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` the run leaves alone.
- [Projects and the engine](../about/projects-and-the-engine.md): why the forge's own project is a repository of its own that whoever develops the engine clones beside it.
- [Scripts](../reference/scripts.md): the three documentation scripts with their options.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
