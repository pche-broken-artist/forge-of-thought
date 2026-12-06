---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 17f218fff872de42
inputs:
  - projects/forge/10-intent.md#POS.1970
  - projects/forge/10-intent.md#POS.2060
  - projects/forge/10-intent.md#POS.2070
  - projects/forge/40-solution-design.md#SOL.0910
  - projects/forge/40-solution-design.md#SOL.1000
  - projects/forge/40-solution-design.md#SOL.1010
  - scripts/forge-status.py
  - .claude/reference/development.md#GitHub
  - .claude/skills/release/SKILL.md
---

# What the forge reads on GitHub, and what it posts

The forge reads from GitHub what git does not carry: what waits on a
repository there, and how the runs GitHub started on a commit ended.
It posts only two things there: a reply to an issue or a discussion,
and the release of the engine. This page explains what is read, when,
what is posted, and why it is so. It is for anyone who uses the
forge, extends it or weighs it up.

## What it is

Where a repository has an origin on GitHub, the forge reads two
things beside the state of the branch against that origin (described
in [Persistence in git](persistence-in-git.md)):

- what waits: the open pull requests, the open issues and the open
  discussions nobody of the repository has answered;
- what GitHub ran: how the jobs GitHub started on a commit ended,
  such as the tests in CI (see [The tests](the-tests.md)).

Reading changes nothing on GitHub. Posting is narrower still: one
door posts a reply to an issue or a discussion, and the release of
the engine. Nothing else leaves the forge for GitHub.

The forge talks to GitHub through `gh`, GitHub's own command-line
tool. What calls `gh` serves GitHub alone and belongs to the forge's
development, not to the framework. Git, by contrast, serves any
remote.

## How it works

### What waits

The `/forge` map (the overview of where a project stands, see
[See where a project stands](../use/see-where-a-project-stands.md))
and `/pull` (see [Pull from the remote](../use/pull-from-the-remote.md))
read what waits on GitHub and print it as a `github:` line under the
`remote:` line. Each item comes with:

- its number;
- its title;
- its author;
- its date.

A pull request also carries the count of files it changes and the
state of what GitHub ran on its last commit.

The counts of the pull requests and of the issues are the true ones.
Where there is more of anything than the line lists or reads, it says
how much it leaves out. An issue stays listed while it is open,
answered or not. It leaves the list only when it is closed by hand on
GitHub.

The `/forge` map and `/pull` say all this as a fact, with one offer:
look at it before anything is written into the project. The forge
reads it only. It merges nothing and closes nothing there.

### What GitHub ran

After every push, a save's and a release's alike, the forge waits for
what GitHub runs on the pushed commit and says how it ended: passing
or failing. A failed job is named with:

- its workflow;
- the step it stopped at;
- what says why it failed.

The `/forge` map and `/pull` say the same of the commit the origin's
branch stands at, as a `ci:` line under the `github:` line, and of
each open pull request. A save does this after its push (see
[Save your work](../use/save-your-work.md)).

A failing run is said again at every map and after every push, until
it is green. A failing run refuses no save. Nothing is fixed unasked:
the fix is a round of its own (a working conversation written once at
its end; every such term is in the [Glossary](../reference/glossary.md)).
A release does not start from a failing head of the origin, unless
the principal (the person whose thinking is being forged) says so
(see [Release a version](../use/release-a-version.md)).

### What it posts: a reply

One issue or discussion is taken up through one command, `/github`
with its number (see
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)).
Claude reads the item with its comments and says what it asks. Then,
each on the principal's word:

1. the item is registered as a source (an external input of the
   project, kept unchanged once registered);
2. a thread (an open question of the project's intent) is opened from
   it;
3. a reply is posted.

A reply is the principal's act. Claude drafts it, and the principal
sees the text whole before it goes out. One reply needs one word of
his. The reply is posted under the GitHub login he is signed in with.
The forge keeps no credential of its own.

On GitHub the forge edits nothing, closes nothing, deletes nothing
and merges nothing. Closing an issue stays the principal's own act on
GitHub, and a pull request is merged with git. The door reaches no
repository but one cloned on this machine.

### What it posts: the release of the engine

The same door posts one other thing. At every release of the engine,
after the push and after the run GitHub started on it has passed, it
makes a release on GitHub on the release's tag. Its body has two
parts:

- above, a summary in plain speech for the people who use the forge,
  which the principal saw in the one proposition the release puts to
  him before its save;
- below, the sections of the release notes since the release before.

The release is announced in the Discussions. A failed run on GitHub
stops the release before this step. The release on GitHub is then
made on the principal's word once the run is mended. A project's
release has no release on GitHub.

### Lines joined before posting

Text posted to GitHub is not hard-wrapped. The forge's own prose is
wrapped at about 72 columns, and GitHub keeps every line break inside
a paragraph. So the door joins the lines of every paragraph it posts,
a reply and a release alike. Code, tables and headings stay as they
are.

### When it cannot read

Whatever keeps the forge from reading GitHub, one line says so and
why, and nothing is blocked. Such causes are:

- no `gh` installed;
- an origin that is not on GitHub;
- no login;
- no network.

A project on another host gets that one line. A repository GitHub
runs nothing on gets no `ci:` line.

## Why

- **What waits is read early.** A contribution seen on the morning it
  arrives costs nothing. The same contribution seen after a week of
  one's own rounds costs renumbered items, re-dated versions and a
  conflict at the merge.
- **What GitHub ran is read, never assumed.** A run nobody reads
  tests nothing. A run left red hides the next real failure.
- **A failing run refuses no save.** The reason is not recorded.
- **One door for what is posted.** An issue used to be read,
  registered and answered by hand each time, the way composed anew.
  A way composed anew each time is a second description of one
  mechanism, which the forge forbids.
- **The release of the engine is posted by the door.** A release
  left no trace on GitHub but its commit. The releases made there by
  hand were made seldom and went up broken into short lines.
- **A door that can do nothing else.** An act that leaves the forge
  is safe to run without the principal watching each command only
  through a door that can do nothing else.
- **The lines joined in the door.** The rule against wrapping lives in
  the one thing that posts, so that no post hangs on its being
  remembered.
- **Through GitHub's own tool.** The login and the token are `gh`'s,
  so the forge keeps no credential.

## A worked example

A generic `/forge` map of one repository on GitHub, with a failing
run at the origin's head, shows the lines in this order. The parts in
angle brackets stand for what the repository and GitHub return.

```
== <slug>
   clean - nothing to save
   branch:      main
   last commit: <commit> <subject>
   origin:      <the GitHub address of the origin>
   remote:      up to date
   github:      <the counts of the pull requests, issues and discussions>
                <one line per pull request: number, title, author, date, files changed, state of its run>
                <one line per issue: number, title, author, date>
                <one line per unanswered discussion: number, title, author, date>
   ci:          failing <the commit and the count of jobs>
                <the failed job with its workflow, the step it stopped at and what says why>
```

Read top down: the branch is up to date with its origin, contributions
wait on GitHub, and the last run there failed. The `/forge` map offers
to look at what waits before anything is written. It says the failing
run again at every map until a round of its own mends it.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md): `/github`, done.
- [See where a project stands](../use/see-where-a-project-stands.md): the map that says what waits.
- [Pull from the remote](../use/pull-from-the-remote.md): the pull, which says the same.
- [Save your work](../use/save-your-work.md): the save, which reads the result after its push.
- [Release a version](../use/release-a-version.md): the release, which does not start from a failing head.
- [The tests](the-tests.md): the tests that run in CI.
- [Persistence in git](persistence-in-git.md): the state of a branch against its origin.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
