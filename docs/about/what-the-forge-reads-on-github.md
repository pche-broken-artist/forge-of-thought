---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: c10f7a027c2aa46d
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
  - .claude/skills/github/SKILL.md
---

# What the forge reads on GitHub, and what it posts

Where a repository has its origin on GitHub, the forge reads from
there what git does not carry: what waits for an answer, and how the
runs GitHub started on a commit ended. This page explains what is
read, when it is said, what the forge posts back and why it posts
nothing else. It is for anyone who uses the forge, extends it or
weighs whether to adopt it.

## What it is

Git tells the forge how a branch stands against its origin (see
[Persistence in git](persistence-in-git.md)). Two things lie on
GitHub outside git:

- what waits: the open pull requests, the open issues and the open
  discussions that nobody of the repository has answered;
- what GitHub ran: the jobs and statuses GitHub ran on a commit, such
  as the tests in CI (see [The tests](the-tests.md)), a deployment,
  or whatever else a repository has set up.

The forge reads both and says them as facts. On GitHub it posts only
two kinds of thing:

- a reply to one issue, discussion or pull request, on the word of
  the principal (the person whose thinking is being forged, the final
  authority on every content);
- the release of the engine, at every release of the engine.

It edits, closes, deletes and merges nothing there.

## How it works

### What waits

When the state of a project is shown with its remote, each
repository that has an origin gets a `github:` line. Under it stands
one line per waiting item:

- an open pull request, with its number, title, author and date, the
  count of files it changes and the state of what ran on it;
- an open issue, with its number, title, author and date;
- an open discussion nobody of the repository has answered, with its
  number, title, author and date.

The pull requests come first, then the issues, then the discussions.
The counts of the pull requests and of the issues are the true ones.
Where there are more items than the line lists or reads, it says how
much it leaves out.

An issue stays listed for as long as it is open, answered or not. It
leaves the list when it is closed, and closing it is done by hand on
GitHub.

The state map (what `/forge` shows, see
[See where a project stands](../use/see-where-a-project-stands.md))
and the pull (see [Pull from the remote](../use/pull-from-the-remote.md))
both say this line beside the state of the branch. They say it as a
fact, with one offer: look at it before anything is written into the
project. The reading changes nothing on GitHub.

### What GitHub ran

After every push, a save's and a release's alike, the forge waits
for what runs on the pushed commit and says how it ended (see
[Save your work](../use/save-your-work.md)). It says passing or
failing. A failed job is said with three things:

- its workflow;
- the step it stopped at;
- what says why it failed.

A job that was cancelled, skipped or neutral is no failure.

The state map and the pull say the same of the commit the origin's
branch stands at, as a `ci:` line under the `github:` line. Each
open pull request's line ends with the state of its own last commit.
A red run is therefore seen by whoever opens the state map, whoever
caused it.

A failing run is said again at every state map and after every push
until it is green. It refuses no save. Nothing is fixed unasked: the
fix is a round of its own (a round is one working conversation,
written once at its end). A release does not start from a failing
head but on the principal's word (see
[Release a version](../use/release-a-version.md)). A repository on
which GitHub runs nothing gets no `ci:` line.

### What it posts

One issue, discussion or pull request is taken up through one
command, `/github` with its number (see
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)).
The command reads the item with its comments and says what it asks.
Of a pull request it also brings the change here, under a ref that
is no branch, so that the change is read with git. It says how the
change stands against the base as it stands here.

Then, each on the principal's word alone:

- the item is registered as a source (an external input kept
  unchanged in the project; see the [Glossary](../reference/glossary.md));
- a thread (an open question of the intent) is opened from it;
- a reply is posted.

A reply is the principal's act. Claude drafts it and shows the text
whole, and it goes out on his word: one reply, one word. It is posted
under the login the principal is signed in with on GitHub's own
command-line tool, `gh`. The forge keeps no credential.

The command edits, closes, deletes and merges nothing. A pull request
is read and answered through it and merged with git by the integrator
(whoever merges, on his own clone). The command takes no address, so
it reaches no repository but one cloned here.

The same door posts one other thing: the release of the engine on
GitHub. At every release of the engine, once the save has pushed and
the run GitHub started on the pushed commit has passed, a release is
made on the release's tag. Its body is a summary in plain speech for
the people who use the forge: what the release brings them and what
they have to do, if anything. The principal saw that summary in the
release's one proposition, before the push. Below the summary stand
the sections of the release notes since the release before. The
release is announced in the Discussions. A project's release has no
release on GitHub.

Text posted to GitHub is not hard-wrapped. The forge wraps its prose
in its files, and GitHub keeps every line break inside a paragraph.
The door therefore joins the lines of every paragraph, list item and
quoted paragraph before it posts, a reply and a release alike. Code,
tables, headings and hard breaks stay as they are. The rule is kept
by the one thing that posts, so that no post depends on its being
remembered.

### Where it cannot read

Whatever keeps the forge from reading, one line says so and why, and
nothing is blocked. The causes include no `gh` installed, no login,
no network, and an origin that is not on GitHub. The line uses the
words of whatever kept it from reading, where it has them. A project
on another host gets that one line.

What calls GitHub alone belongs to the forge's development, not to
the framework. Git, as against it, serves any remote. The scripts
that call GitHub are `scripts/forge-status.py` (what waits, and how
a run ended), `scripts/forge-ci.py` (the waiting after a push) and
`scripts/forge-github.py` (the item read and answered, the release
of the engine).

## Why

- What waits is said at once because of cost. A contribution seen on
  the morning it arrives costs nothing. The same contribution seen
  after a week of one's own rounds costs renumbered items, re-dated
  versions and a conflict at the merge.
- What GitHub ran is read, never assumed, because a run nobody reads
  tests nothing. A run left red hides the next real failure, which is
  why it is said again until it is green.
- A failing run refuses no save because the fix is a round of its
  own. No further reason is recorded.
- Taking up an item goes through one command because the way was
  composed anew each time before. An issue was read, registered and
  answered by hand, and a pull request was read by commands composed
  anew. A way composed anew each time is a second description of one
  mechanism.
- The release of the engine is posted by the forge because a release
  otherwise left no trace on GitHub but its commit. The releases made
  there by hand were made seldom and went up broken into short lines.
- Everything posted goes through one door because an act that leaves
  the forge is safe to run without the principal watching each
  command only through a door that can do nothing else. A permission
  rule for `gh` was set aside because it cannot tell a reading from a
  deletion.
- GitHub is called through `gh` rather than directly because the
  login and the token are `gh`'s own, and the forge keeps no
  credential.
- The summary above the release notes is there because the notes
  alone say in no sentence what a user has to do.

## A worked example

The lines below show the shape of what the state map says of one
repository whose origin is on GitHub. Everything in angle brackets
is a placeholder; the exact wording of each line is the script's.

```
== <project-slug>
   branch:      main
   remote:      up to date
   github:      <counts of the open pull requests, issues and unanswered discussions>
                <pull request number, title, author, date, files changed, state of its run>
                <issue number, title, author, date>
                <discussion number, title, author, date>
   ci:          failing <commit> <count of jobs>
                <workflow> / <job>: stopped at <step>
                <what says why>
```

Where the forge could not read, the `github:` line instead says that
it could not read and why, and no `ci:` line follows.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md): `/github`, done.
- [See where a project stands](../use/see-where-a-project-stands.md): the map that says what waits.
- [Pull from the remote](../use/pull-from-the-remote.md): the pull, which says the same.
- [Save your work](../use/save-your-work.md): the save, which reads the result after its push.
- [Release a version](../use/release-a-version.md): the release, which does not start from a failing head.
- [The tests](the-tests.md): the tests that run in CI.
- [Persistence in git](persistence-in-git.md): the state of a branch against its origin.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
