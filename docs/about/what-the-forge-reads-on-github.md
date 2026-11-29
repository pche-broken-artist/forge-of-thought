---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 2cc8ced918c31cb8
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

The forge reads from GitHub two things git does not carry: what waits
there for an answer, and how what GitHub ran on a commit ended. It posts
there one thing only: a reply, on the word of the principal (the person
whose thinking is forged). This page is for whoever uses the forge,
extends it or judges whether it is safe to let it act outside itself.

## What it is

Every repository of the forge that has an origin (the remote repository
it is pushed to) has a state against that origin, described in
[Persistence in git](persistence-in-git.md). Git gives that state, and
git alone does not see what people write on GitHub or what GitHub runs.
Where the origin is on GitHub, the forge therefore reads two more
things:

- What waits: what visitors and contributors have opened.
- What GitHub ran: the result of whatever was started by a commit.

Beside the two readings stands one command, `/github`, for what a
visitor wrote. The terms of the forge are in the
[Glossary](../reference/glossary.md).

## How it works

### What waits

The forge reads three kinds of item:

- Open pull requests: each with the count of files it changes and the
  state of what ran on it.
- Open issues: answered or not.
- Open discussions: only those nobody of the repository has answered.

Each item is shown with its number, title, author and date. An issue
stays listed until it is closed by hand on GitHub.

The forge says nothing untrue of what it did not read. The counts of the
pull requests and of the issues are the true ones. Where there is more
than the forge lists or reads, it says how much it leaves out.

Two places say what waits: the state map, described in
[See where a project stands](../use/see-where-a-project-stands.md), and
`/pull`, described in
[Pull from the remote](../use/pull-from-the-remote.md). Both say it as a
fact beside the state of the branch. Both make one offer: look at it
before anything is written into the project.

### What GitHub ran

A push starts runs on GitHub whose end the forge does not see by itself.
They are whatever a repository has set up:

- the tests in CI (tests that run on GitHub, not on the principal's
  machine), described in [The tests](the-tests.md)
- a deployment
- a status that another service reports

After every push, the forge waits for what runs on the pushed commit and
says how it ended. This holds for a save
([Save your work](../use/save-your-work.md)) and for a release
([Release a version](../use/release-a-version.md)) alike. The result is
passing or failing. If jobs still run when the waiting ends, it says
that instead.

A failed job is shown with three things:

- its workflow
- the step it stopped at
- what says why: the note GitHub made at the job, or the part of the
  job's log that tells it

A job that was cancelled or skipped is no failure. The state map and
`/pull` say the same of the origin's head, that is, of the commit the
origin's branch stands at. So a failing run is seen by whoever opens the
state map, whoever caused it.

A failing run has these consequences:

- It is said again at every state map and after every push until it is
  green.
- It refuses no save.
- It is not fixed unasked: the fix is a round of work of its own.
- A release does not start from a failing head but on the principal's
  word.

### What it posts

What a visitor wrote in an issue or a discussion is taken up through one
command, `/github`. How it is used is described in
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md).
The command reads the item with its comments, and Claude says what it
asks. Three things can follow, each on the principal's word:

- A source is registered: the item is kept as external input of the
  project the repository belongs to.
- A thread is opened from it: a matter set aside to be taken up later.
- A reply is posted.

A reply is the principal's act. Claude drafts it, and the principal sees
the text whole before it goes out. One reply takes one word. It is
posted under the login the principal is signed in with on GitHub's own
tool, `gh`, and the forge keeps no credential.

Beyond reading and that one comment, the forge does nothing on GitHub:

- It edits, closes and deletes nothing there.
- It merges nothing there: a pull request is merged with git.
- It reaches no repository but one cloned in this instance (this
  installation of the forge). The posting takes no address, so none can
  be given to it.

### When it cannot read

Whatever keeps the forge from reading, one line says that it could not
read and why, and nothing is blocked. Such causes are:

- `gh` is not installed
- nobody is signed in to it
- the network is not there
- the origin is on another host

A project on another host gets that one line and no more. A repository on
which GitHub runs nothing shows no line about runs at all.

### A worked example

A project with one pull request and one issue open, and a failed run on
its origin's head, would show lines of this shape. Everything in angle
brackets is a placeholder, and the layout is a sketch:

```
remote:  up to date
github:  <count of pull requests>, <count of issues>, <count of discussions>
         pull request <number> <title>, <author>, <date>, <count> files, <state of its run>
         issue <number> <title>, <author>, <date>
ci:      failing, <commit>, <count of jobs>
         <failed job>, <its workflow>, <the step it stopped at>
         <what says why>
```

The first line is the state of the branch, the second what waits, and the
last block what GitHub ran. The forge then offers to look at what waits
before anything is written.

## Why

- Why what waits is said at the state map: a contribution seen on the
  morning it arrives costs nothing. Seen after a week of one's own work,
  it costs renumbered items, versions dated again and a conflict at the
  merge.
- Why the result of a run is read: a run nobody reads tests nothing.
- Why a failing run is said until it is green: a run left red hides the
  next real failure.
- Why everything GitHub ran on a commit is read, not one workflow alone:
  a deployment and the status of another service then come with the same
  reading.
- Why taking up an issue is one command: composed anew by hand each time,
  the way is a second description of one mechanism, which the forge does
  not allow.
- Why posting has a script of two operations, reading and replying: an
  act that leaves the forge is safe to run, without the principal
  watching each command, only through a door that can do nothing else. A
  permission for GitHub's tool as a whole cannot tell a reading from a
  deletion. The price is one more script.
- Why closing is left to the principal: closing an issue is the
  principal's own act on GitHub. The price is that an issue is closed
  there by hand.
- Why everything goes through GitHub's own tool: the login and the token
  belong to that tool, so the forge keeps no credential. The price is
  that the tool is needed.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md): `/github`, done.
- [See where a project stands](../use/see-where-a-project-stands.md): the map that says what waits.
- [Pull from the remote](../use/pull-from-the-remote.md): the pull, which says the same.
- [Save your work](../use/save-your-work.md): the save, which reads the result after its push.
- [Release a version](../use/release-a-version.md): the release, which does not start from a failing head.
- [The tests](the-tests.md): the tests that run in CI.
- [Persistence in git](persistence-in-git.md): the state of a branch against its origin.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
