---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: ad7f617758638202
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

The forge reads from GitHub what git does not carry: what waits on a
repository there, and how the runs GitHub started on a commit ended.
This page explains what is read, when it is said, what the forge
posts back and why it posts nothing else. It is written for anyone
who uses the forge, extends it or weighs whether to adopt it.

## What it is

A repository may have an origin on GitHub (the remote copy it is
pushed to and pulled from). Beside the state of the branch against
that origin (see [Persistence in git](persistence-in-git.md)), the
forge reads two more things from GitHub:

- What waits there outside git: open pull requests, open issues and
  unanswered discussions.
- How what GitHub ran on a commit ended: the tests in CI (see
  [The tests](the-tests.md)), a deployment, or whatever else a
  repository has set up.

It reads both and says them as facts. On GitHub it posts one thing
only: a reply to an issue or a discussion, on the word of the
principal (the person whose thinking is forged and who decides).

## How it works

### What waits

The forge reads, for each repository with an origin on GitHub:

- the open pull requests, each with its number, title, author, date,
  the count of files it changes and the state of what ran on its
  last commit;
- the open issues, each with its number, title, author and date;
- the open discussions nobody of the repository has answered, each
  with its number, title, author and date.

The counts of the pull requests and of the issues are GitHub's own,
so they are the true ones. Where there are more of anything than the
forge lists or reads, it says how much it leaves out. An unanswered
discussion with more comments than were read says so on its line.
An issue stays listed for as long as it is open, answered or not. It
leaves the list when it is closed, and closing it is done by hand on
GitHub.

The [`/forge` map](../use/see-where-a-project-stands.md) (the
overview of where a project stands) and the
[pull](../use/pull-from-the-remote.md) say this as a fact beside the
state of the branch. They make one offer with it: look at what waits
before anything is written into the project. The reading is done by
`scripts/forge-status.py` with its `--remote` flag, which prints it
as a `github:` line under the `remote:` line. Without that flag
nothing is asked of GitHub.

### What GitHub ran

After every push, a save's and a release's alike, the forge waits for
what runs on the pushed commit. It then says passing or failing. For
each failed job it says:

- the workflow the job belongs to;
- the step it stopped at;
- what says why it failed.

What says why is the note GitHub made at the job, where that note
says more than the exit code of a command. Otherwise it is the part
of the job's log that says it, or else the note of the exit code. A
job that was cancelled, skipped or neutral is not counted as a
failure. The waiting after a push is done by `scripts/forge-ci.py`.
It reads again until no job runs. After a time limit it says that
jobs still run, and ends.

The `/forge` map and the pull say the same of the commit the origin's
branch stands at, as a `ci:` line under the `github:` line. Each open
pull request's line ends with the state of its own last commit. A
repository GitHub runs nothing on gets no such line.

A failing run has these consequences:

- It is said again at every map and after every push until it is
  green.
- It refuses no save.
- Nothing is fixed without being asked; the fix is a round of its
  own (a round is one working conversation, written once at its
  end).
- A [release](../use/release-a-version.md) does not start from a
  failing head, unless the principal says so.

The [save](../use/save-your-work.md) relays what the reading after
its push printed.

### What it posts

One issue or discussion is taken up through one command,
[`/github`](../use/take-up-what-a-visitor-wrote.md). It reads the
item with its comments and says what it asks. Then, each on the
principal's word:

- it is registered as a source (an external input kept as it
  arrived) of the project the repository belongs to;
- a thread (one matter set aside to be taken up later) is opened
  from it;
- a reply is posted.

A reply is the principal's act. Claude drafts it and the principal
sees the text whole first. It goes out on his word, one reply for one
word. It is posted under the login he is signed in with on GitHub's
own command-line tool, `gh`, and the forge keeps no credential.

On GitHub the forge reads, and posts that one comment, and nothing
else. It edits, closes, deletes and merges nothing. Closing an issue
stays the principal's own act on GitHub, and a pull request is merged
with git. It reaches no repository but one cloned on this machine,
because the posting takes no address as an argument. Reading and
posting are done by `scripts/forge-github.py`, which has exactly two
operations: read and reply.

### When it cannot read

Whatever keeps the forge from reading prints one line saying that it
could not read, and why. The causes are such as no `gh`, an origin
that is not on GitHub, no login, or no network. Nothing is blocked
and the rest of the report goes on. A project whose origin is on
another host gets that one line.

## Why

Each part has its reason:

- **What waits is read at every map.** A contribution seen on the
  morning it arrives costs nothing. The same contribution seen after a
  week of one's own rounds costs renumbered items, re-dated versions
  and a conflict at the merge.
- **What GitHub ran is read, never assumed.** A run nobody reads tests
  nothing. A run left red hides the next real failure. The `/forge`
  map says it so that a red run is seen by whoever opens the map,
  whoever caused it.
- **A failing run refuses no save.** The fix is a round of its own.
  Beyond that, the reason is not recorded.
- **The waiting has a script of its own.** The work of a save ends
  when the commit is safe on the origin.
- **One command takes up an issue.** Before it, an issue was read,
  registered and answered by hand each time, the way composed anew.
  A way composed anew each time is a second description of one
  mechanism, which the forge does not allow.
- **The posting is a script of two operations.** An act that leaves
  the forge is safe to run without the principal watching each
  command only through a door that can do nothing else. A permission
  rule for `gh` would not do, because it cannot tell a reading from a
  deletion. The price is one more script, and `gh` is needed for it.
- **Closing is left out.** The price is that an issue is closed by
  hand on GitHub.
- **The reading goes through GitHub's own tool.** The login and the
  token are `gh`'s own, so the forge keeps no credential.

## A worked example

A generic `/forge` map, for a repository with an origin on GitHub,
shows lines of this shape. The placeholders in angle brackets stand
for what GitHub returns; the exact wording of each item line is the
script's.

```
== <slug>
   clean - nothing to save
   branch:      main
   last commit: <commit> <message>
   origin:      <origin>
   remote:      up to date
   github:      <counts of the pull requests, issues and discussions>
                <pull request: number, title, author, date, files changed, state of its run>
                <issue: number, title, author, date>
                <discussion: number, title, author, date>
   ci:          failing <commit>, <count of jobs>
                <failed job: its workflow, the step it stopped at, what says why>
```

Where `gh` is missing, the `github:` line says instead that it could
not read and why, and no `ci:` line follows.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md): `/github`, done.
- [See where a project stands](../use/see-where-a-project-stands.md): the map that says what waits.
- [Pull from the remote](../use/pull-from-the-remote.md): the pull, which says the same.
- [Save your work](../use/save-your-work.md): the save, which reads the result after its push.
- [Release a version](../use/release-a-version.md): the release, which does not start from a failing head.
- [The tests](the-tests.md): the tests that run in CI.
- [Persistence in git](persistence-in-git.md): the state of a branch against its origin.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
