---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: e738049b57dbb220
inputs:
  - .claude/skills/release/SKILL.md
---

# Release a version

`/release` releases one repository from `main`: it runs the tests and
the checks, offers the documentation, regenerates the README and the
release notes, writes the state render and ends with a save. This page
is for you, the principal (the person whose thinking is forged and who
decides what is released), when a repository is ready to be published
as a version. A walkthrough is the way Claude puts a list of items to
you, one item per message, each closed with a verdict line. A
subagent is an isolated Claude run that sees nothing of the
conversation.

## When to use it

Use it when the work of a repository is settled and you want it
released: the sources checked, the README and the release notes
current, everything committed and pushed. A release is always one
repository and never a sweep over several.

## The command

```
/release [slug] [-m "message"] [--tag name] [--auto]
```

- `slug` names the repository. Without it, Claude asks which
  repository. `forge` means the whole: the engine and the forge's own
  project cloned beside it, saved as two commits (see
  [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"` gives the commit message yourself. Without it Claude
  drafts one.
- `--tag name` asks for a tag of your own choosing.
- `--auto` runs the release through and stops only at a serious thing.

A typical line:

```
/release my-project
```

## What happens

1. **The state of the repository.** Claude reads the state of the
   repository against its origin. A release runs on `main` only. On
   any other branch it stops, says which branch the repository is on
   and how to get back. A repository behind or diverged from its
   origin is refused with the offer of `/pull`. A repository whose
   origin could not be reached is refused as well, because a release
   cannot finish without the origin. The same run reports how GitHub's
   run on the origin's head ended (see
   [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md)).
   A failing run stops the release, and it goes on only on your word.
   A run still going is waited for. Merging a branch into `main` is
   never done by this command. You should now see the state of the
   repository reported, with no refusal.
2. **The tests, for the engine only.** When the repository is the
   engine, Claude runs the tests through `/test` before any check or
   subagent runs (see [Run the tests](run-the-tests.md)). A red test
   stops the release, with the failures as `/test` reports them. If
   pytest is not installed, Claude says the tests did not run and goes
   on only on your word. A project's release runs no tests. You should
   now see the tests pass, or the failures that stopped the release.
3. **The checks.** Claude runs the checks and reports the result even
   when it is clean (see [Check conformance](check-conformance.md)).
   For a project they are `light` and `project`. For the engine they
   are `engine` on the engine root, plus `light` and `project` on the
   forge's own project. Findings are settled by walkthrough. A finding
   you have not settled when you order the release to go on is parked
   by that word, said aloud. The checks run before the renders so that
   a fix made in the walkthrough is already in what the renders read.
   You should now see either a statement that the checks passed or
   the first finding put to you.
4. **The critique, offered once.** Claude offers `critique essence` in
   one sentence. It is the lens that guards what a release publishes,
   the drift of the chain. On your word it runs and its findings are
   settled by walkthrough. On your no, or silence, nothing runs. You
   should now see the offer, or the critique's findings.
5. **The documentation, offered.** Claude reports the age of the
   documentation: the version in the front-matter of the repository's
   `docs/README.md` against the version of the intent. A repository
   without `docs/` has none, and that is no finding. Claude offers
   `/document` in one sentence (see
   [Generate the documentation](generate-the-documentation.md)). On
   your word it runs before the renders, so that the README reads the
   current index. On your no, or silence, nothing runs. A release by
   hand never regenerates the documentation on its own. You should
   now see the age reported and the offer made.
6. **The README and the release notes.** Claude regenerates both from
   their recipes through `/render`, unconditionally, the two launched
   at once (see [Renders and recipes](../about/renders-and-recipes.md)).
   It reports a short summary of what materially changed in them, and
   you rule on the change before the commit. Other renders are never
   regenerated here. A project whose recipe is missing is released
   without that render, and the gap is reported. You should now see
   the summary of what changed.
7. **The state render.** Claude writes the ledger (the single record
   of a repository's state, made from its documents when read) as the
   tracked file `renders/state.md`, so that the state is on the
   remote. For the engine the file lies in the forge's own project.
   You should now see the file written.
8. **The save.** Claude runs `/save --quick` for the repository, with
   no second light check, since the checks of step 3 already ran
   (see [Save your work](save-your-work.md)). The message is yours
   when you gave `-m`. Otherwise it is drafted:
   - the subject is `release <intent version>: <what the release
     brings>`
   - the body holds the rounds since the last release
   - a library carries no version in the subject, which says what
     changed

   See [The commit message](../about/the-commit-message.md) for what
   subject and body hold. You should now see the commit made and
   pushed.
9. **The tag, at an integer version.** When the intent's version is an
   integer, an approved major, Claude proposes the tag `v<major>` and
   takes it on your word. For the forge's own intent it first names
   what the intent asks a major to pass, as a reminder and never a
   gate (see [Versioning and history](../about/versioning-and-history.md)).
   Any other tag is your request, through `--tag`. You should now see
   the tag proposed, and after your word, taken.

## With --auto

`--auto` runs the whole release through and stops only at a serious
thing.

- Before anything runs, Claude asks once whether the documentation
  runs. The default is yes. On yes it runs as a part of the release,
  the models and the number of pages said before the writers are
  launched.
- The checks and every run of subagents go on without asking. The
  model and the size are said as information.
- A finding whose fix lies in the operating layer or in bookkeeping,
  and that changes no position and no rule's meaning, is fixed and
  recorded by Claude. A finding of severity high, one that would
  change a position or a rule's meaning, or one the report calls a
  decision, stops the release. Nothing is parked on your behalf.
- `critique essence` is neither offered nor run.
- The delta of the regenerated files is not ruled on at the renders.
  The one stop there is a hit of the instance-fact scan that the
  released version did not already carry.
- It stops at a failing head, at a red test and at a missing pytest.
- Before the save it stops once with one proposition. The proposition
  carries what it fixed on its own, what materially changed in the
  regenerated files and the drafted message. The push waits for your
  word.
- The tag of a major is never taken by `--auto`. The release stops
  before it and asks.

## What you have afterwards

- A commit of the repository with the release message, pushed on your
  word. For `forge` there are two commits, one in the engine and one
  in the forge's own project.
- The README and the release notes regenerated, and the state render
  in `renders/state.md`.
- The documentation current, when you let it run.
- The tag `v<major>`, when the version is an integer and you agreed.

## If something goes wrong

- **Not on `main`.** The release stops and names the branch. Save,
  then return with `python scripts/forge-branch.py <slug> main`.
- **Behind or diverged from the origin.** The release is refused with
  the offer of `/pull`. The reason is that the renders a release makes
  are taken as the local side at a merge, and that turns round in the
  rebase of the save (see
  [Persistence in git](../about/persistence-in-git.md)).
- **Origin unreachable.** The release is refused, since it cannot
  finish without the origin.
- **A failing run on the head.** The release stops with the state as
  the script printed it. It goes on only on your word. A running one
  is waited for.
- **A red test.** The release stops with the failures as `/test`
  reports them. Fix them and release again.
- **pytest missing.** Claude says the tests did not run. The release
  goes on only on your word.
- **Unsettled findings.** The check is advisory, so you may order the
  release to go on at any moment. The findings you have not settled
  are parked by that word.
- **A hit of the instance-fact scan under `--auto`.** The release
  stops at the renders and puts the hit to you.

## A worked example

You have finished a round of work on a project `my-project` and want
to release it by hand.

```
/release my-project
```

Claude finds the repository on `main`, level with its origin, with a
passing run on the head. It runs the `light` and `project` checks and
reports them clean. It offers `critique essence`, and you decline. It
reports that the documentation is older than the intent and offers
`/document`, and you accept. After the pages are made, Claude
regenerates the README and the release notes and tells you what
materially changed. You rule that it is right. It writes
`renders/state.md`, drafts the message with the subject
`release <intent version>: <what the release brings>` and the rounds
since the last release in the body, and saves with `/save --quick`.
The intent's version is not an integer, so no tag is proposed.

The same release unattended is `/release my-project --auto`. Claude
asks once whether the documentation runs, and you answer yes. It runs
everything else, and stops once before the save with its fixes, the
delta of the renders and the drafted message. Your word lets the push
go.

## See also

- [Save your work](save-your-work.md): the save the release ends with.
- [Run the tests](run-the-tests.md): the tests a release of the
  engine runs first.
- [The commit message](../about/the-commit-message.md): what the
  subject and the body of a commit hold, and why a release's subject
  has its fixed opening.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md):
  why a release does not start from a failing head.
- [Check conformance](check-conformance.md): the checks and how their
  findings are settled.
- [Renders and recipes](../about/renders-and-recipes.md): why the
  README and the release notes are renders.
- [Generate the documentation](generate-the-documentation.md): the
  command the release offers and, with `--auto`, asks about once.
- [Versioning and history](../about/versioning-and-history.md): what
  a major approves.
- [Persistence in git](../about/persistence-in-git.md): why there are
  two doors and two speeds, and why a release is made on `main` only.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  a release of the engine lands in two commits.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
