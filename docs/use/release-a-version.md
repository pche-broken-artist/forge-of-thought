---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 25ea57eb1d5df4b8
inputs:
  - .claude/skills/release/SKILL.md
---

# Release a version

`/release` releases one repository from `main`: it runs the checks, regenerates the README and the release notes, writes the state render and ends with a save, and at an approved major version it offers the tag. This page is for you as the principal (the person whose thinking is being forged) when a repository is ready to go out.

## When to use it

Use it when a repository stands on `main` and the work in it is ready to be published. A release is always one repository and never a sweep. Merging a branch into `main` is not part of it: that is done with git, by hand or by merge request.

## The command

```
/release [slug] [-m "message"] [--tag name] [--auto]
```

- `slug` names the repository. Without it, Claude asks which one. The slug `forge` means the whole: the engine and the forge's own project cloned beside it, saved as two commits (see [Projects and the engine](../about/projects-and-the-engine.md)).
- `-m "message"` supplies the commit message. Without it Claude drafts one.
- `--tag name` asks for a tag other than the major tag the release proposes.
- `--auto` runs the release through and stops only at a serious thing (see below).

A line that can be typed as it stands:

```
/release my-project
```

## What happens

1. **The state is read.** The release runs on `main` only. On any other branch it stops and tells you which branch the repository is on and how to get back to `main`, after you have saved. A repository behind its origin or diverged from it is refused with the offer of `/pull`. A repository whose origin could not be reached is refused too, because a release cannot finish without the origin. The same read shows how GitHub's run on the origin's head ended: a failing run stops the release, which goes on only on your word, and a run still going is waited for (see [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md) and [Persistence in git](../about/persistence-in-git.md)). You should now see the repository on `main`, in step with its origin, with a head that is not failing.

2. **The tests, for the engine only.** When the repository is the engine, the tests run first through `/test`, before any check or agent, so that a broken script stops the release before it costs anything. A red test stops the release, with the failures as `/test` reports them. When pytest is not installed, Claude says the tests did not run and goes on only on your word. A project's release runs no tests (see [Run the tests](run-the-tests.md)). You should now see the tests passed, or the failures listed.

3. **The checks.** For a project the checks `light` and `project` run on it. For the engine, `engine` runs on the engine root and `light` and `project` on the forge's own project. They are launched at once and awaited together, and the result is reported even when clean. Findings are settled by walkthrough, that is, one item per message, each closed with a verdict (see [Check conformance](check-conformance.md)). A finding you have not settled when you order the release to go on is parked by that word. You should now see either a statement that the checks passed or the findings, settled one by one.

4. **A critique of the essence, offered once.** Claude offers `critique essence` in one sentence. On your word it runs and its findings are settled by walkthrough. On your no, or silence, nothing runs. You should now see the offer, and a run only if you said yes.

5. **The age of the documentation.** Claude reports the version in the front-matter of `docs/README.md` against the intent's version. A repository without `docs/` has none, and that is no finding. Claude then offers `/document` in one sentence. On your word it runs before the renders, so that the README reads the current index. On your no, or silence, nothing runs: a release you start by hand never regenerates the documentation on its own judgement (see [Generate the documentation](generate-the-documentation.md)). You should now see the age reported and the documentation current if you said yes.

6. **The README and the release notes.** Both are regenerated through `/render`, launched at once and awaited together, with no test of staleness. Claude reports a short summary of what materially changed in them, and you rule on that change before the commit. Other renders are never regenerated here (see [Renders and recipes](../about/renders-and-recipes.md)). A project whose recipe is missing is reported and released without that render. You should now see the two files regenerated and a summary of what changed.

7. **The state render.** The ledger (the file that holds the state of a project, built from its documents when read) is written as the tracked file `renders/state.md`, so that the state is on the remote. You should now see `renders/state.md` written.

8. **The save.** Claude runs `/save --quick`: the same save as [Save your work](save-your-work.md), without a second light check, because step 3 ran one and nothing since changes what it reads. The commit message has a fixed subject, `release <intent version>: <what the release brings>`, and a body that lists the rounds since the last release. A library's subject carries no version, and says what changed. At an integer version, an approved major, the tag `v<major>` is proposed and taken on your word. For a major of the forge's own intent, Claude first names what that intent asks a major to pass. This is a reminder and never a gate (see [Versioning and history](../about/versioning-and-history.md) and [The commit message](../about/the-commit-message.md)). You should now see the commit made, and the tag if you agreed to it.

## What `--auto` decides on its own

With `--auto` the release runs through and stops only at a serious thing.

- **One question first.** Before anything runs it asks once whether the documentation runs. The default is yes. The models and the number of pages are said before the writers are launched.
- **Runs without asking.** The checks and every run of agents (subagents, that is, isolated Claude runs that see nothing of your conversation) go on without asking. The model and the size are said as information.
- **Findings.** A finding whose fix lies in the operating layer or in bookkeeping and changes no position and no rule's meaning is fixed and recorded by Claude. A finding of high severity, one that would change a position or a rule's meaning, or one the report calls a decision stops the release and is put to you. Nothing is parked on your behalf.
- **No critique.** `critique essence` is neither offered nor run.
- **The renders.** The one stop is a hit of the instance-fact scan that the released version did not already carry. A hit the released version carried stands as before.
- **Stops that stay.** It stops at a failing head, at a red test and at a missing pytest alike, and on a branch other than `main`, on a repository behind or diverged, and on an origin it could not reach.
- **One proposition before the save.** It stops once and puts one proposition: what it fixed on its own, one line each; what materially changed in the regenerated files; and the drafted message. The push waits for your word.
- **The tag.** The tag of a major is never taken by `--auto`. The release stops before it and asks.

## What you have afterwards

- The README and the release notes regenerated from the settled sources.
- The state render `renders/state.md`, tracked.
- One commit of the release for the repository, two for `forge`, with the message described above, and the tag if you agreed to it.
- Documentation current, if you let it run.

## If something goes wrong

- On a branch other than `main`: the release stops and names the way back. Save first, then return to `main`.
- Behind or diverged from the origin: the release is refused with the offer of `/pull`.
- Origin not reachable: the release is refused with the offer for that state.
- A failing run on the origin's head: the release stops with the state as the script printed it. It goes on only on your word. A run still going is waited for.
- A red test: the release stops with the failures as `/test` reports them. Fix them, then release again.
- pytest missing: Claude says the tests did not run. The release goes on only on your word.
- Findings you do not settle: ordering the release to go on parks them, because the check is advisory.

## A worked example

You have finished a round of work in a project named `my-project` and want to release it.

1. You type `/release my-project`.
2. Claude reads the state: `main`, in step with the origin, the head not failing. You should now see no refusal.
3. The project's `light` and `project` checks run together and come back with one finding. You settle it by walkthrough, accepting the proposed fix.
4. Claude offers `critique essence`. You answer no, and nothing runs.
5. Claude reports that the documentation is older than the intent and offers `/document`. You say yes, and the pages are regenerated.
6. The README and the release notes are regenerated, with a summary of what changed. You accept it.
7. The ledger is written to `renders/state.md`.
8. Claude drafts the message with the subject `release <intent version>: <what the release brings>` and the rounds since the last release in the body, runs the save and pushes. The version is an integer, so Claude proposes the tag `v<major>`, and you accept it. You should now see the commit and the tag.

## See also

- [Save your work](save-your-work.md): the save the release ends with.
- [Run the tests](run-the-tests.md): the tests a release of the engine runs first.
- [The commit message](../about/the-commit-message.md): what the subject and the body of a commit hold, and why a release's subject has its fixed opening.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): why a release does not start from a failing head.
- [Check conformance](check-conformance.md): the checks and how their findings are settled.
- [Renders and recipes](../about/renders-and-recipes.md): why the README and the release notes are renders.
- [Generate the documentation](generate-the-documentation.md): the command the release offers and, with `--auto`, asks about once.
- [Versioning and history](../about/versioning-and-history.md): what a major approves.
- [Persistence in git](../about/persistence-in-git.md): why there are two doors and two speeds, and why a release is made on `main` only.
- [Projects and the engine](../about/projects-and-the-engine.md): why a release of the engine lands in two commits.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
