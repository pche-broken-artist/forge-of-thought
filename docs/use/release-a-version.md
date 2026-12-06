---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: faa8c637864dca3e
inputs:
  - .claude/skills/release/SKILL.md
  - scripts/forge-github.py
  - .claude/reference/development.md#GitHub
---

# Release a version

`/release` releases one repository: it runs the checks, regenerates the README and the release notes, saves the result with a release message and a tag, and for the engine ends with a release on GitHub. This page is for you, the one who decides when a version goes out. You are the principal, the person whose thinking the forge is there to forge and who has the last word on every release.

## When to use it

Use it when the sources of a repository are settled and you want them published as one version. A release is always one repository, never a sweep over several. It is a heavier step than [a save](save-your-work.md), which it ends with.

## The command

```
/release [slug] [-m "message"] [--tag name] [--auto]
```

A typed example for the engine and the forge's own project together:

```
/release forge
```

A typed example for one project:

```
/release <project-slug>
```

- `slug` names the repository. Without it Claude asks which one. `forge` means the whole: the engine and the forge's own project cloned beside it, saved as two commits (see [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"` supplies the commit message in place of the drafted one.
- `--tag name` asks for another tag than the release's own. It is your request, as it is for a save.
- `--auto` runs the release through and stops only at a serious thing (see below).

## What happens

The order is the same for every release.

1. **Claude reads the state of the repository.** A release runs from `main` only. On any other branch Claude stops and tells you which branch the repository is on and how to get back to `main`. A repository behind its origin or diverged from it is refused with the offer of `/pull`. A repository whose origin could not be reached is refused as well, because a release cannot finish without the origin. The same read reports how the run of GitHub's on the origin's head ended. A failing run stops the release, which goes on only on your word. A running one is waited for. See [Persistence in git](../about/persistence-in-git.md) for why a release is made on `main` only, and [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md) for why a failing head matters. You should now see the branch and the state of the origin said, or the reason the release stops.

2. **For the engine, the tests run first.** They run through `/test` (see [Run the tests](run-the-tests.md)), before any check or agent runs. A red test stops the release, with the failures as `/test` reports them. Where pytest is missing, Claude says that the tests did not run, and the release goes on only on your word. A project's release runs no tests. You should now see the tests passed, or the failures.

3. **The checks run and are settled by walkthrough.** For a project they are `light` and `project`. For the engine they are `engine` on the engine root, and `light` and `project` on the forge's own project. The result is reported even when clean. Findings are settled one by one as [Check conformance](check-conformance.md) describes. A finding you have not settled when you order the release to go on is parked by that word, because the check is advisory. You should now see either "the checks passed" or the findings put to you.

4. **Claude offers `/critique essence` once.** It is the review lens that guards what a release publishes. It runs on your word. On your no, or silence, nothing runs. You should now see one sentence offering it.

5. **Claude reports the age of the documentation and offers `/document`.** The age is the version of the documentation against the version of the intent. A repository without documentation has no age, and that is no finding. If you agree, the documentation is generated before the renders, so that the README reads the current index (see [Generate the documentation](generate-the-documentation.md)). On your no, or silence, nothing runs. A release never regenerates the documentation on its own judgement. You should now see the age reported and the offer made.

6. **The README and the release notes are regenerated.** Both go through `/render`, launched together, with a summary of what materially changed in them (see [Renders and recipes](../about/renders-and-recipes.md)). You rule on that summary before the commit. Other renders are never regenerated here. You should now see the summary of the changes.

7. **The state render is written.** The ledger, the table of state the forge makes from its documents, is written as the tracked file `renders/state.md` of the project. You should now see that file made.

8. **One proposition is put to you, then the save runs.** Claude runs `/save --quick` (see [Save your work](save-your-work.md)), without a second `light` check, since step 3 ran it. The proposition carries:
   - the commit message, whose subject is `release <intent version>: <what the release brings>` and whose body is the rounds since the last release (see [The commit message](../about/the-commit-message.md));
   - the tag `v<intent version>`, at every release, a major alike. A major is told by its zero after the dot (`v8.0`). See [Versioning and history](../about/versioning-and-history.md) for what a major approves and why every release has a tag;
   - for the engine, a summary of the release for the people who use the forge, drafted by Claude in a few plain sentences: what the release brings them and what they have to do.

   A library's release carries no version and no tag. Before a major of the forge's own intent, Claude names what that intent asks a major to pass. It is a reminder, never a gate. You should now see the proposition and, after your word, the commit, the tag and the push.

9. **For the engine, the release on GitHub is made.** Once the save has pushed and the run GitHub started on the pushed commit has passed, Claude runs:

   ```
   python scripts/forge-github.py release v<version> -F <file> --announce
   ```

   It makes the release on GitHub. Its body is the summary above the sections of the release notes since the last release. With `--announce` its announcement is opened in the Discussions. The script prints the two addresses, and Claude tells you both. A failed run on GitHub stops the release before this step, and the step waits for your word. A project's release has no step on GitHub. You should now see the two addresses.

## With `--auto`

`--auto` runs the whole release through and stops only at a serious thing.

- **At the start**, before anything runs, Claude asks in one message:
  - whether the documentation runs, the default being yes;
  - where the intent's version is an integer, that the release is a major, with what a major is asked to pass.
- **It stops** at a failing head, at a red test and at a missing pytest alike.
- **The checks and every run of agents** go ahead without asking. The model and the size are said as information.
- **A finding** whose fix lies in the operating layer or in bookkeeping, and changes no position and no rule's meaning, is fixed and recorded by Claude. A finding of severity high, one that would change a position or a rule's meaning, or one the report calls a decision stops the release. Nothing is parked on your behalf.
- **`critique essence`** is neither offered nor run.
- **At the renders** the one stop is a hit of the instance-fact scan that the released version did not already carry.
- **Before the save** it stops once, with one proposition carrying what it fixed on its own, what materially changed in the regenerated files, the drafted message, the tag and, for the engine, the summary.
- **After your word** it runs to its end alone: the tag, the push, the wait for the run on GitHub and the release there.

## What you have afterwards

- The README, the release notes and the state render are regenerated and committed.
- The commit carries the release subject and the tag of the version (a library's release has neither a version nor a tag).
- For the engine, the release on GitHub and its announcement stand, and you have both addresses.

## If something goes wrong

- **Another branch than `main`:** the release stops and names the branch and the way back.
- **Behind or diverged from the origin:** the release is refused and `/pull` is offered.
- **Origin unreachable:** the release is refused, since it cannot finish without the origin.
- **A failing run on the origin's head:** the release stops, as the script printed it, and goes on only on your word. A running one is waited for.
- **A red test:** the release stops with the failures, and you go back to the fix.
- **Pytest missing:** Claude says the tests did not run. The release goes on only on your word.
- **A hit of the instance-fact scan under `--auto`:** the release stops at the renders.
- **A failed run on GitHub after the push:** the release on GitHub waits until the run is mended and you give your word.
- **The script refuses** (a tag that is not `v<version>`, a tag that already has a release, a version without a section in the release notes): it posts nothing and says the reason.

## A worked example

You have settled the sources of a project and type:

```
/release <project-slug>
```

Claude reads the state: the project is on `main`, level with its origin. It reports that the checks passed, with one finding put to you, which you accept. It offers `/critique essence`, and you decline. It reports that the documentation is older than the intent and offers `/document`, and you agree. The README and the release notes are regenerated, and Claude gives the summary of what changed in them. The state render is written. Claude then puts one proposition: the message `release <intent version>: <what the release brings>`, the body of rounds since the last release, and the tag `v<intent version>`. You give your word. The save commits, tags and pushes. A project's release ends there.

## See also

- [Save your work](save-your-work.md): the save the release ends with.
- [Run the tests](run-the-tests.md): the tests a release of the engine runs first.
- [The commit message](../about/the-commit-message.md): what the subject and the body of a commit hold, and why a release's subject has its fixed opening.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): why a release does not start from a failing head, and why the engine's release is posted on GitHub.
- [Check conformance](check-conformance.md): the checks and how their findings are settled.
- [Renders and recipes](../about/renders-and-recipes.md): why the README and the release notes are renders.
- [Generate the documentation](generate-the-documentation.md): the command the release offers and, with `--auto`, asks about once.
- [Versioning and history](../about/versioning-and-history.md): what a major approves and why every release carries a tag.
- [Persistence in git](../about/persistence-in-git.md): why there are two doors and two speeds, and why a release is made on `main` only.
- [Projects and the engine](../about/projects-and-the-engine.md): why a release of the engine lands in two commits.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
