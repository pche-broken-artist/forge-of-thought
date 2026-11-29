---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 9fad48e27f92a931
inputs:
  - .claude/skills/release/SKILL.md
---

# Release a version

This page shows how to release one repository with `/release`: what
the command runs, renders and tags, in what order, and what `--auto`
decides on its own. It is for you, the principal (the person whose
thinking is forged and who alone publishes), when a project or the
engine is ready to go out. Terms of the forge are explained in the
[Glossary](../reference/glossary.md).

## When to use it

Use it when the work of a repository is settled and you want it
released from `main`. A release is always one repository, never a
sweep. The slug `forge` means the whole: the engine and the forge's
own project cloned beside it, saved as two commits (see
[Projects and the engine](../about/projects-and-the-engine.md)).

## The command

```
/release my-project -m "what this release brings" --tag v2 --auto
```

Every part after the slug is optional:

- `slug`: the repository to release. Without it Claude asks which
  repository, because a release is one repository.
- `-m "message"`: the commit message. Without it Claude drafts one.
- `--tag name`: a tag you ask for.
- `--auto`: run the release through and stop only at a serious
  thing (see below).

The shortest form, which Claude then guides step by step, is:

```
/release my-project
```

## What happens

1. Claude reads the state of the repository and of its origin (the
   copy on the remote). A release runs on `main` only.
   - On another branch it stops and names the branch the repository
     is on, with the way back to `main`.
   - If the repository is behind or diverged from its origin, it
     refuses and offers `/pull`.
   - If the origin could not be reached, it refuses as well, because
     a release cannot finish without the origin.
   - If GitHub's run on the origin's head has failed, it stops and
     says so as the script printed it. The release goes on only on
     your word. A run still in progress is waited for.

   You should now see that the repository is on `main`, level with
   its origin, and that the head of the origin is not failing. For
   why a failing head is not released, see
   [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md);
   for why only `main`, see
   [Persistence in git](../about/persistence-in-git.md).

2. For the engine only, the tests run first through `/test`, before
   any check or agent runs. A red test stops the release, with the
   failures as `/test` reports them. If pytest is not installed,
   Claude says the tests did not run and goes on only on your word.
   A project's release runs no tests. See
   [Run the tests](run-the-tests.md).

   You should now see the tests pass, or the failures that stop the
   release.

3. The checks run, are reported even when clean, and their findings
   are settled by walkthrough (one item per message, each closed
   with your verdict).
   - For a project: `light` and `project`.
   - For the engine: `engine` on the engine root, and `light` and
     `project` on the forge's own project.

   A finding may be parked and the release goes on. A finding you
   have not settled when you order the release to go on is parked by
   that word, said aloud, because the check is advisory. Nothing is
   fixed silently. See [Check conformance](check-conformance.md).

   You should now see either that the checks passed or each finding
   settled or parked.

4. Claude offers `/critique essence` once, in one sentence. It runs
   only on your word and its findings are settled by walkthrough. On
   your no, or silence, nothing runs.

   You should now see the offer, and a critique only if you
   accepted.

5. Claude reports the age of the documentation, the version in
   `docs/README.md` against the version of the intent, and offers
   `/document`. A repository without `docs/` has no age, and that is
   no finding. The documentation runs on your word, before the
   renders, so that the README reads the current index. A release by
   hand never regenerates the documentation on its own judgement.
   See [Generate the documentation](generate-the-documentation.md).

   You should now see the age reported, and fresh pages only if you
   said yes.

6. The README and the release notes are regenerated through
   `/render`, both every time, with no test of staleness. Claude
   reports a short summary of what materially changed in them, and
   you rule on that change before the commit. Other renders are never
   regenerated here. See
   [Renders and recipes](../about/renders-and-recipes.md).

   Then the state render is written: the ledger (the state of the
   repository, made from its documents when it is read) as the
   tracked file `renders/state.md`.

   You should now see the two renders, the summary of what changed
   and the file `renders/state.md`.

7. Claude runs `/save --quick`, which does not repeat the `light`
   check. See [Save your work](save-your-work.md).
   - The subject of the message is `release <intent version>: <what
     the release brings>`. The body holds the rounds since the last
     release. A library has no version, so its subject says only what
     changed. See [The commit message](../about/the-commit-message.md).
   - When the intent's version is an integer, Claude proposes the tag
     `v<major>`, which is taken on your word. Before it, Claude
     names what the forge's own intent asks a major to pass. See
     [Versioning and history](../about/versioning-and-history.md).

   You should now see the commit, and the tag if you agreed to it.

## What `--auto` decides on its own

With `--auto` the release runs through and stops only at a serious
thing. Nothing is parked on your behalf: what `--auto` cannot settle
stays open, and the release waits for your word.

- Before anything runs it asks once whether the documentation runs.
  The default is yes. The models and the number of pages are said
  before the writers start.
- It stops at a failing head, at a red test and at a missing pytest.
- The checks and every run of subagents (isolated helper agents that
  see nothing of the conversation) run without asking. The model and
  the size are said as information.
- A finding whose fix lies in the operating layer or in bookkeeping,
  and changes no position and no rule's meaning, is fixed and
  recorded by Claude. A finding of high severity, one that would
  change a position or a rule's meaning, or one the report calls a
  decision, stops the release.
- `critique essence` is neither offered nor run.
- At the renders it stops only at a hit of the instance-fact scan
  that the released version did not already carry. A hit the
  released version carried stands as before.
- Before the save it stops once, with one proposition. The
  proposition holds what it fixed on its own, one line each, what
  materially changed in the regenerated files and the drafted
  message. The push waits for your word.
- The tag of a major is never taken by `--auto`. The release stops
  before it and asks.

## What you have afterwards

- The README and the release notes regenerated from the settled
  sources.
- The state render `renders/state.md`.
- One commit with the release message, one repository at a time. For
  `forge` there are two commits, one in the engine and one in the
  forge's own project.
- A tag `v<major>` where the intent's version is an integer and you
  agreed to it.

## If something goes wrong

- Another branch: the release stops and names the branch. Save, then
  go back with `python scripts/forge-branch.py <slug> main`.
- Behind or diverged from the origin: take up `/pull` as offered,
  then release again. Merging a branch into `main` is git's business,
  by hand or by merge request, never this command's.
- Origin unreachable: the release is refused until it can be reached.
- Failing head: the release stops. Fix it, or tell Claude to go on.
  A running check is waited for.
- Red test: the release does not run. Fix the failures and release
  again.
- pytest missing: Claude says the tests did not run. Go on only if
  you say so.
- A hit of the instance-fact scan under `--auto`: the release stops
  for you.
- A project whose recipe for the README or the release notes is
  missing: this is reported as a finding and the project is released
  without that render.

## A worked example

You release a project called `my-project` by hand.

```
/release my-project
```

1. Claude finds the repository on `main`, level with its origin, with
   a passing head. No tests run, because it is a project.
2. The `light` and `project` checks report one finding. You accept
   its fix in the walkthrough and park a second finding.
3. Claude offers `critique essence`. You say no, and nothing runs.
4. Claude reports that the documentation is older than the intent and
   offers `/document`. You say yes, and the pages are regenerated.
5. The README and the release notes are regenerated and a summary of
   the change is shown. You accept it. The state render follows.
6. Claude drafts the message `release <intent version>: <what the
   release brings>`, saves with `/save --quick`, and the commit is
   made. The intent's version is not an integer, so no tag is
   proposed.

## See also

- [Save your work](save-your-work.md): the save the release ends
  with.
- [Run the tests](run-the-tests.md): the tests a release of the
  engine runs first.
- [The commit message](../about/the-commit-message.md): what the
  subject and the body of a commit hold, and why a release's subject
  has its fixed opening.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md):
  why a release does not start from a failing head.
- [Check conformance](check-conformance.md): the checks and how
  their findings are settled.
- [Renders and recipes](../about/renders-and-recipes.md): why the
  README and the release notes are renders.
- [Generate the documentation](generate-the-documentation.md): the
  command the release offers and, with `--auto`, asks about once.
- [Versioning and history](../about/versioning-and-history.md): what
  a major approves.
- [Persistence in git](../about/persistence-in-git.md): why there
  are two doors and two speeds, and why a release is made on `main`
  only.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  a release of the engine lands in two commits.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
