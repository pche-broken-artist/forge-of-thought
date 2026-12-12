---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: d9a9e23c1a3c64c1
inputs:
  - .claude/skills/release/SKILL.md
  - scripts/forge-github.py
  - .claude/reference/development.md#GitHub
---

# Release a version

`/release` publishes one repository from its `main` branch: it runs the checks, regenerates the README and the release notes, saves the result with a release message and a tag, and for the engine posts the release on GitHub. This page is for the principal (the person whose thinking is forged, and who alone decides what is published) who wants to cut a release and see what it runs, in what order.

## When to use it

Use it when the settled state of a repository is to be published as a version. A release is always one repository, never a sweep over several.

## The command

```
/release [slug] [-m "message"] [--tag name] [--auto]
```

A line you can type as it stands, for the forge's own engine and its project:

```
/release forge
```

For a project, give its slug in place of `forge`: `/release <slug>`.

- `slug` names the repository. Without it Claude asks which repository.
- `forge` means the whole: the engine and the forge's own project, which is cloned beside it. They are saved as two commits (see [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"` supplies the commit message yourself instead of the one Claude drafts.
- `--tag name` asks for a tag other than the usual one.
- `--auto` runs the release through and stops only at a serious thing (see below).

## What happens

The order is the same at every release. A step that does not apply to the repository is skipped.

1. **The state is read.** A release runs on `main` only. On any other branch it stops and tells you which branch the repository is on and how to get back. A repository behind its origin or diverged from it is refused, with the offer of `/pull`. A repository whose origin could not be reached is refused as well. The same run reports how GitHub's own run on the origin's head ended: a failing run stops the release, and it goes on only on your word. A run still going is waited for. You should now see the branch and the state of the repository, and no stop.
2. **The tests, for the engine only.** The engine's tests run first, through `/test` (see [Run the tests](run-the-tests.md)), before any check or agent runs. A red test stops the release, with the failures as `/test` reports them. If pytest is not installed, Claude says the tests did not run, and the release goes on only on your word. A project's release runs no tests. You should now see the tests pass.
3. **The checks.** For a project: `light` and `project`. For the engine: `engine` on the engine root, and `light` and `project` on the forge's own project. They run together, and their result is reported even when clean. Findings are settled by walkthrough (a list worked one item per message, each answered by a verdict letter; see [Check conformance](check-conformance.md)). A finding you have not settled when you order the release to go on is parked by that word, said aloud, because the check is advisory. You should now see either "the checks passed" or the findings, settled or parked.
4. **`critique essence`, offered once.** Claude offers this critic's lens, which guards the drift of what a release publishes, in one sentence. It runs on your word and not otherwise.
5. **The documentation.** Claude reports the age of the documentation against the intent's version and offers `/document` (see [Generate the documentation](generate-the-documentation.md)). On your word it runs before the renders, so that the README reads the current index. The release never regenerates the documentation on its own judgement. You should now see the age of the documentation and, if you said yes, the pages regenerated.
6. **The renders.** The README and the release notes are regenerated through `/render`, each from its recipe (see [Renders and recipes](../about/renders-and-recipes.md)). Claude reports a short summary of what materially changed in them, and you rule on that change before the commit. Other renders are never regenerated here. You should now see the two files regenerated and the summary of their change.
7. **The state render.** The ledger (the file that holds the state of every document, made from the documents themselves) is written as the tracked file `renders/state.md`, so that the state is on the remote. You should now see that file written.
8. **The save.** Claude runs `/save --quick` (see [Save your work](save-your-work.md)) without a second light check, since step 3 ran it. Two things are decided here:
   - The message. Its subject is `release <intent version>: <what the release brings>`, and its body holds the rounds since the last release (see [The commit message](../about/the-commit-message.md)). With `-m` your message is used instead. A library has no version, so its subject says only what changed.
   - The tag. It is `v<intent version>` at every release, a major as well. A major is told by its zero after the dot (`v8.0`). A library's release carries no version and no tag. Before a major of the forge's own intent, Claude names what that intent asks a major to pass: a reminder and never a gate (see [Versioning and history](../about/versioning-and-history.md)).

   You should now see the commit, the tag and the push.
9. **The release on GitHub, for the engine only.** The proposition before the save also carries a summary of the release, drafted by Claude in a few plain sentences for the people who use the forge: what the release brings them and what they have to do. Once the save has pushed and what GitHub ran on the pushed commit has passed, this is typed:

   ```
   python scripts/forge-github.py release v<version> -F <file> --announce
   ```

   It makes the release on GitHub. Its body is the summary above the sections of the release notes since the last release, and it comes with its announcement in the Discussions. The script prints two addresses, and Claude says them to you. A failed run stops the release before this step, and the step then waits for your word once the run is mended. A project's release has no step of this kind. You should now see the two addresses.

## What `--auto` decides on its own

`--auto` runs the release through and stops only at a serious thing.

What can be asked is asked at the start, before anything runs, in one message:

- whether the documentation runs (the default is yes);
- where the intent's version is an integer, that the release is a major, with the pointer to what a major is asked to pass.

After that:

- It stops at a failing run on the head, at a red test and at a missing pytest alike.
- The checks and every run of agents (separate Claude runs that see none of this conversation) go ahead without asking. The model and the size of each run are said as information.
- A finding whose fix lies in the operating layer or in bookkeeping, and changes no position and no rule's meaning, is fixed and recorded by Claude. A finding of severity high, one that would change a position or a rule's meaning, and one the report calls a decision, stop the release. Nothing is parked on your behalf.
- `critique essence` is neither offered nor run.
- At the renders it stops for one thing only: a hit of the scan for instance facts that the released version did not already carry.
- Before the save it stops once, with one proposition. It carries what Claude fixed on its own, what materially changed in the regenerated files, the drafted message, the tag and, for the engine, the summary.
- After your word it runs to its end alone: the tag, the push, the wait for the run on GitHub and the release there.

## What you have afterwards

- A commit on `main` whose subject opens with `release <intent version>:`, pushed to the origin. For the whole, two commits, one for the engine and one for the forge's own project.
- The tag `v<intent version>`, except for a library.
- The README, the release notes and `renders/state.md` regenerated.
- For the engine, a release on GitHub with its announcement.

## If something goes wrong

| What you see | What it means | What to do |
| --- | --- | --- |
| A branch other than `main` is named | A release runs on `main` only | Save, then go back with `python scripts/forge-branch.py <slug> main` |
| Behind or diverged from the origin | The renders of a release would turn round at the merge | Run `/pull`, then release again |
| The origin could not be reached | A release cannot finish without it | Mend the connection, then release again |
| A failing run on the head | GitHub's own run has failed | Mend it, or tell Claude to go on |
| A run still going | The release waits for it | Wait |
| A red test | A script of the engine broke | Fix it, then release again |
| pytest missing | The tests did not run | Install it, or tell Claude to go on without it |
| A finding you have not settled | The check is advisory | Settle it, or order the release on and it is parked |

Why a release does not start from a failing head, and why the engine's release is posted on GitHub, is explained in [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md). Why a release is made on `main` only is explained in [Persistence in git](../about/persistence-in-git.md).

## A worked example

You have settled a round of work on a project and want to publish it.

1. You type `/release <slug>`. Claude reads the state: the branch is `main`, the repository is level with its origin, and GitHub's run on the head has passed. No tests run, because this is a project.
2. The checks `light` and `project` run and report two findings. You settle one by walkthrough and park the other.
3. Claude offers `critique essence`. You decline. It reports that the documentation is older than the intent and offers `/document`. You agree, and the pages are regenerated.
4. The README and the release notes are regenerated, and Claude reports what materially changed. You rule on it. The state render follows.
5. Claude proposes the message `release <intent version>: <what the release brings>` and the tag `v<intent version>`. You agree. `/save --quick` commits, tags and pushes.
6. Because this is a project, the release ends here: there is no release on GitHub.

For the engine, `/release forge` runs the same steps with the tests first, the extra checks, two commits and, after the push and a passing run on GitHub, the release there.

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

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
