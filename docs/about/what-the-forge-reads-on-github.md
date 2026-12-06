---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 0de5fa932d63c408
inputs:
  - projects/forge/10-intent.md#POS.1970
  - projects/forge/10-intent.md#POS.2060
  - projects/forge/10-intent.md#POS.2070
  - projects/forge/40-solution-design.md#SOL.0910
  - projects/forge/40-solution-design.md#SOL.1000
  - projects/forge/40-solution-design.md#SOL.1010
  - scripts/forge-status.py
---

# What the forge reads on GitHub, and what it posts

Beside the state of a branch, the forge reads from GitHub what git
does not carry: what waits there for the project and how the runs
GitHub started on a commit ended. This page explains what it reads,
when it says it, the one thing it posts, and why it stops there. It
is for anyone who uses the forge with a repository on GitHub, for
whoever extends the forge, and for whoever weighs whether to adopt
it. The terms of the forge are each explained in one line in the
[Glossary](../reference/glossary.md).

## What it is

A repository of the forge may have an origin, that is the remote
copy it pushes to and pulls from. How a branch stands against its
origin is explained in
[Persistence in git](persistence-in-git.md). Where that origin is on
GitHub, two things lie there that git itself does not show:

- what waits: pull requests, issues and discussions opened by
  others;
- what GitHub ran on a commit: the tests in CI (see
  [The tests](the-tests.md)), a deployment, or whatever else the
  repository has set up.

The forge reads both and says them as facts. It writes nothing on
GitHub but one kind of thing: a reply to one issue or discussion,
posted on the word of the principal (the person whose thinking the
forge serves, and who decides).

## How it works

### What waits

The forge reads three kinds of item from the origin:

- the open pull requests;
- the open issues;
- the open discussions nobody of the repository has answered.

Each item is shown with its number, title, author and date. A pull
request also shows the count of files it changes and the state of
what GitHub ran on it.

The counts of the pull requests and of the issues are GitHub's own,
so they are the true ones. Where there are more items than the
forge lists or reads, it says how many it leaves out. It says
nothing untrue of what it did not read.

An issue stays listed for as long as it is open, answered or not.
It leaves the list when it is closed, and closing it is done by hand
on GitHub.

The map of `/forge` (the overview of where a project stands, see
[See where a project stands](../use/see-where-a-project-stands.md))
and `/pull` (see [Pull from the remote](../use/pull-from-the-remote.md))
say what waits as a fact, beside the state of the branch against its
origin. They make one offer with it: look at it before anything is
written into the project.

### How what GitHub ran ended

A push starts runs that the forge does not see end. So after every
push, a save's and a release's alike, the forge waits for what runs
on the pushed commit and says how it ended (see
[Save your work](../use/save-your-work.md)). The result is one word:

- passing;
- failing;
- running;
- none;
- unread.

With the word come the commit and the count of jobs. Under it stands
every failed job with:

- its workflow;
- the step it stopped at;
- what says why it failed.

What says why is the note GitHub made at the job, where that note is
more than the exit code of a command. Otherwise it is the part of
the job's log that says it, such as the short summary of the tests
or the lines GitHub marks as errors. Failing that, it is the note of
the exit code. A job that was cancelled, skipped or neutral is no
failure.

The forge reads everything GitHub ran on the commit, not the runs of
one workflow alone. A deployment and a status reported by another
service are read in the same way as the tests.

The map and `/pull` say the same of the commit the origin's branch
stands at, under the line of what waits. Each open pull request
shows the same state for its own last commit. A repository on which
GitHub runs nothing says nothing.

A failing run has these consequences:

- it is said again at every map and after every push until it is
  green;
- it refuses no save;
- nothing is fixed without being asked, and the fix is a round of
  its own (a round is one working conversation, written once at its
  end);
- a release does not start from a failing head, unless the
  principal gives his word (see
  [Release a version](../use/release-a-version.md)).

### What it posts

One issue or discussion is taken up through one command, `/github`
with its number (see
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)).
Claude reads the item with its comments and says what it asks.
Then, each on the principal's word:

1. the item is registered as a source (an external input kept as it
   arrived) of the project the repository belongs to;
2. a thread (a matter of the project set aside to be taken up later)
   is opened from it;
3. a reply is posted.

A reply is the principal's act. Claude drafts it, the principal sees
the text whole, and it goes out on his word. One reply takes one
word. It is posted under the login he is signed in with on GitHub,
and the forge keeps no credential of its own.

On GitHub the forge reads, and posts that one comment, and nothing
else:

- it edits nothing;
- it closes nothing, so closing an issue stays the principal's own
  act on GitHub;
- it deletes nothing;
- it merges nothing, because a pull request is merged with git.

It reaches no repository but one cloned here. The command takes no
address, only a number, so the repository is always the origin of a
clone on this machine.

### When it cannot read

Whatever keeps the forge from reading, one line says that it could
not read, and why, in the words of whatever stopped it. The causes
include:

- GitHub's command-line tool `gh` is not installed;
- the origin is not on GitHub;
- nobody is logged in;
- there is no network.

Nothing is blocked: the map goes on. A project whose origin is on
another host gets that one line. Where the result of a run cannot be
read, the line says so and why in the same way.

## Why

What waits is read because timing changes its cost. A contribution
seen on the morning it arrives costs nothing. The same contribution
seen after a week of one's own rounds costs renumbered items,
re-dated versions and a conflict at the merge.

How a run ended is read because a run nobody reads tests nothing.
A run left red also hides the next real failure. The map says it
so that a failing run is seen by whoever opens the map, whoever
caused it.

The reading covers everything GitHub ran on the commit so that a
deployment and a status of another service are read by the same
request as the tests.

An issue is taken up through one command because, done by hand, the
way was composed anew each time. That is a second description of one
mechanism, which the forge does not allow.

The posting runs through a script that can do two things only: read
an item and post one reply. An act that leaves the forge is safe to
run without the principal watching each command only through a door
that can do nothing else. A rule that permits GitHub's tool as a
whole was set aside, because such a rule cannot tell a reading from
a deletion. The price is one more script, and `gh` needed for it.
Closing an issue was left out of that script, and the price is that
an issue is closed by hand on GitHub.

The forge reads GitHub through `gh`, GitHub's own command-line tool,
rather than by requests of its own. The login and the token are the
tool's own, and so the forge keeps no credential.

Why a failing run refuses no save and why its fix is a round of its
own: the reason is not recorded.

## A worked example

A generic map of one repository, read with the state against its
origin, shows the lines below. The parts in angle brackets stand
for what a real repository fills in.

```
== <slug>
   clean - nothing to save
   branch:      main
   last commit: <commit> <message>
   origin:      <origin>
   remote:      up to date
   github:      <the counts of what waits>
                <one line per pull request: number, title, author, date, files changed, state of its run>
                <one line per open issue: number, title, author, date>
                <one line per unanswered discussion: number, title, author, date>
                <how many items are left out>
   ci:          <passing | failing | running> <commit> <count of jobs>
                <per failed job: its workflow, the step it stopped at, what says why>
```

Where the forge could not read GitHub, the `github:` line says that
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

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
