---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: c8cf009b5710161a
inputs:
  - CLAUDE.md#Persistence (git)
  - CLAUDE.md#What this workspace is
  - .claude/settings.json
  - scripts/hook-git.py
  - projects/forge/10-intent.md#POS.0550
  - projects/forge/10-intent.md#POS.0830
  - projects/forge/10-intent.md#POS.0950
  - projects/forge/10-intent.md#POS.1100
  - projects/forge/10-intent.md#POS.1200
  - projects/forge/10-intent.md#POS.1490
  - projects/forge/10-intent.md#POS.1560
  - projects/forge/10-intent.md#POS.1600
  - projects/forge/10-intent.md#POS.1710
  - projects/forge/10-intent.md#POS.1740
  - projects/forge/10-intent.md#POS.1970
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/10-intent.md#POS.2070
  - projects/forge/40-solution-design.md#SOL.0520
  - projects/forge/40-solution-design.md#SOL.0530
  - projects/forge/40-solution-design.md#SOL.0740
  - projects/forge/10-intent.md#REJ.0160
  - projects/forge/10-intent.md#REJ.0170
---

# Persistence in git

Persistence in git is how the forge keeps its files in git: Claude
reads git freely, but writes to it only through the scripts in
`scripts/`, and it saves and releases through two separate commands.
This page explains how that works and why, for anyone who uses the
forge, extends it or weighs whether to adopt it. It covers the one
door to a write, the two speeds of saving, the way inward from the
remote, the rules for `main` and branches, and what the scripts need
to run.

## What it is

The engine is one git repository with a remote. Every project under
`projects/` is a git repository of its own.

The scripts in `scripts/` are the door to a write of git. Nothing of
Claude's own commits, pushes, pulls, merges, rebases, creates
branches or tags, or touches a remote or a configuration except
through a script. Reading git directly is open to Claude. How many
scripts there are is whatever the door needs, never a rule.

`main` is the released line. Branches are voluntary and belong to
git (see [Work on a branch](../use/work-on-a-branch.md)). Merging is
git's as well: the integrator (the person who merges a branch) merges
on his own clone with git itself, outside the forge's scripts.

The forge itself never pulls or merges on its own judgement. It looks
at the remote, says what it sees and offers the next step.

## How it works

### The wall between reading and writing

The forge runs in Claude Code, Anthropic's agent for the command line.
Its slash commands, skills, agents and hooks are the mechanisms the
forge is built from. Where this page says "the harness", it means
Claude Code in that role: the agent the forge runs in, whose hooks and
permission rules the engine's settings (`.claude/settings.json`)
configure.

The line between reading git and writing it is held by a hook of the
harness, `scripts/hook-git.py`. Claude Code runs it before every
command Claude sends to its shell tool. The hook gives one of three
answers to each call of git in the command:

- allow: a command that only reads git runs as it stands.
- deny: every write is refused, and the reason names the script of
  the forge to use instead, where one exists.
- ask: the few commands that finish the step of a conflict are put
  to the principal (the person whose thinking is forged), and they run
  on his yes.

The ask holds in every permission mode of the harness. A command the
hook cannot read, and that names git, is refused.

Claude has a second shell, the other shell tool. It is closed to git
whole by a deny rule in the same settings file, so that there is one
parser and one door.

The rule binds the forge, not the principal. His own git, typed in
his own shell, is his.

A commit carries the message the principal confirmed, word for word.
The settings switch off the attribution line that Claude Code would
otherwise add or propose. The reason for leaving out the attribution
line is not recorded. What the subject and the body of the message
hold is explained in [The commit message](the-commit-message.md).

### Two doors, two speeds

Saving and releasing are two commands.

`/save` is the fast one. It runs the light check (the quick check of
bookkeeping a save carries; every term is in the
[Glossary](../reference/glossary.md)), commits and pushes on whatever
branch is checked out. It makes no render and takes seconds. See
[Save your work](../use/save-your-work.md).

`/release` is the slow one. It runs on `main` only and refuses
elsewhere, naming the branch. Inside every release the order is:

1. For the engine, the tests first. A red test stops the release.
   Where the tests cannot run, the release says so and goes on only
   on the principal's word.
2. The checks, with their walkthrough (one finding per message, each
   closed by the principal's verdict).
3. The documentation, offered and made on the principal's word.
4. The README and the release notes.
5. The state render.
6. The save, with the release message "release <intent version>" and,
   at an approved major version, the tag `v<major>`.

The closing save runs without a second light check, because the
release ran its checks already. The documentation comes before the
README because the README reads the documentation's index. See
[Release a version](../use/release-a-version.md).

A save never runs the tests. Every push runs them in CI instead.

In the commands of git, the word `forge` names the whole: the engine
and the forge's own project cloned beside it, each with its own
commit. Why is explained in
[Projects and the engine](projects-and-the-engine.md).

### The door inward

`/pull` is the door inward. The forge looks at the remote and says
the state of the branch against its origin (the remote it is compared
with), as one of these:

- up to date
- behind
- ahead
- diverged
- no upstream: the origin was reached and has no such branch, a
  branch never pushed.
- unreachable: the origin itself could not be reached, said with
  git's own reason.
- no origin

A state is said only of an origin the forge has just seen. Where git
could not reach the origin, nothing is said of the branch against it.

Each state comes with one offer. `/pull` pulls only a repository that
is clean and behind. It never merges on its own. At the state
diverged, the principal merges by his own hand or lets `/save` rebase
his own commits onto the remote. See
[Pull from the remote](../use/pull-from-the-remote.md).

Beside the state, the forge says what waits on GitHub outside git and
how what GitHub last ran on the commit ended; both are explained in
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md).
After a push, a save says how what GitHub ran on the pushed commit
ended.

### A conflict

A rebase of `/save` that conflicts is left standing, not aborted. The
commit is made and nothing is lost. The conflict is then settled in
the step of a conflict:

1. Claude lays both sides out as a walkthrough.
2. The principal decides.
3. Claude writes the chosen wording into the file.
4. The finishing commands of git run on the hook's ask.
5. `/save` runs again.

The step is the one place where Claude's git asks the principal. See
[Settle a conflict](../use/settle-a-conflict.md).

### How each file merges

Every file of a project has one of three ways of merging, and the
forge tells git which one: text, derived or immutable. What each
means, and what the forge promises two people on one project, is in
[Working together on one project](working-together.md).

The files made for a reader are made only on `main` and taken as
`ours` at a merge. They include the renders, the README, the release
notes and the documentation. This is why whatever makes a derived file
or migrates a project runs on `main` only:

- `/release`
- `/publish`
- `/document`
- `/migrate`

Each of them refuses a repository that is behind or diverged from its
origin, and offers `/pull`. Each refuses, too, a repository whose
origin could not be reached, except `/publish`, which then goes on
only on the principal's word. `/migrate` also refuses a repository
that is not clean.

### The driver `ours`

`ours` is a merge driver that is not built into git. `/setup`
registers it once per machine in the global git configuration, with
the git settings it needs, on the principal's word. The status script
says when the registration is missing.

### What is not in git, and what git owns

The ledger (the file of a project's state) is not in git at all. It
is made at read time whenever it is read. See
[The ledger, made from the records](the-ledger.md).

The commit identity belongs to git, not to the forge. It is resolved
per git host by the user's own git configuration, and the forge sets
no identity anywhere. `/setup` offers to write that configuration and
one global guard. With the guard, a commit in a repository on a host
with no identity fails aloud instead of silently taking a default. A
save commits nothing until git resolves an identity for the
repository.

Immutability of documents is a process rule, not a git mechanism.

### The scripts and where they run

The scripts are Python. `python` on PATH is their one prerequisite. A
system that has only `python3` gives it that name. The scripts are
written to run unchanged on Linux and macOS. See
[Scripts](../reference/scripts.md).

Portability is checked by a run:

- The engine's tests run in CI on Linux and Windows at every push.
- The conversions of documents are tested only for how they fail
  when their tool is missing.
- The per-prompt hook stays a writing rule, not a claim, until a run
  says otherwise.
- Nothing has run on macOS. For macOS the whole set is the writing
  rule alone.

The tests themselves are described in [The tests](the-tests.md).

## Why

**Why reading is open.** Reading changes nothing. The scripts would
otherwise have had to copy git verb by verb to serve it.

**Why a wall of the harness, not conduct alone.** A write of git
outside the scripts is refused, not merely discouraged. The wall
covers every way Claude can reach git, so that there is one door.

**Why a hook, and not deny rules.** A rule that matches the start of
a command catches only the text usually typed. A write with an option
placed before its verb passes such a rule. A deny rule cannot be
carved open by an allow rule, and a hook does not override it. Two
walls with one hole read worse than one. The cost of the hook is a
parser of the shell that is a heuristic. So what the hook cannot read,
it denies.

**Why not a sandbox of the operating system.** It is unavailable on
Windows. There, enforcing it meant no shell at all.

**Why the rule binds the forge and not the principal.** The
principal's own git from the shell is his. No further reason is
recorded.

**Why two commands.** The renders cost minutes and tokens beyond
reason at every save. A two-speed save had existed in practice before
it became a rule. With the renders made at the release only, the
README on `main` is current at every release. In between it is
visibly stale on the state map that `/forge` shows, never silently.

Two other shapes were rejected:

- Rendering at the save only what had gone stale. It would have saved
  perhaps a third of the engine's saves and nothing on projects. It
  also added a state of staleness that several commands would all have
  had to read alike.
- A fixed working branch with a switch of the forge that merges it
  into `main` at a release. It was the first step towards a wrapper
  of git that the principal does not want. It put merge and conflict
  logic in the forge's hands and made two branches something a
  non-developer must understand. It also forced a branch on those who
  do not need one. Its switching half survives as the voluntary
  branch command. Its merging half stays git's.

**Why the tests run first in a release and never in a save.** A red
test stops a release. Every push runs the tests in CI, so a save does
not need to.

**Why a state is said only of an origin just seen.** The principal
works on more than one machine. A clone behind its origin is therefore
the normal case, and a state map drawn from it shows the wrong state.
An origin that was not seen and is read as up to date gives that same
wrong state. It is invisible exactly when the rest of the machine is
online.

**Why the forge never pulls or merges on its own.** A pull or a merge
made on Claude's judgement would be work done without the principal's
word.

**Why derived files are made on `main` only.** At a merge, `ours`
turns round in the rebase of a save. A fresh README would silently
lose to an older one, and a major's tag would mark a wrong state.

**Why a repository whose origin could not be reached is refused.**

- A release ends with the push and the tag, and cannot finish without
  the origin. What it made meanwhile would stand on a `main` nobody
  compared.
- The documentation's pages are taken as `ours` at a merge. Made on a
  `main` nobody compared, they would silently lose to older ones.
- A migration is one large change and runs once, on one clone. A clone
  that cannot see the origin cannot know it is the one.

**Why `/publish` goes on, on the principal's word.** A published file
is made to be handed over now. Its binary file conflicts aloud and is
never merged silently. A file made from an older render is shown as
stale once the origin is seen again.

**Why the driver is registered once per machine.** A registration per
repository would be one the migration must not touch. The status
script reports a missing registration because an unregistered clone
silently falls back to a conflict on the derived files.

**Why the ledger is out of git.** The ledger was the one file present
at every collision of two people or two windows on one project,
because every operation wrote it. Made at read time, it stops existing
as a thing to merge.

**Why the commit identity is git's.** An identity kept by the forge
duplicated what the user's own configuration already resolved. Every
repository carried the same identity twice.

**Why immutability is a process rule.** Git protects nothing from a
commit that rewrites a file. The rule costs nothing. A mechanism would
be one more layer to maintain, and it still would not stop an edit by
hand.

**Why portability is proved by a run.** The reason is not recorded.

## A worked example

A principal works on a project `my-project` on two machines. Both
have saved since the last pull.

1. Claude reads the log of `my-project` with git directly. The hook
   allows it, because it only reads.
2. Claude tries to commit with git itself. The hook denies it and
   names the save script, `python scripts/forge-save.py <slug>`, as
   the door.
3. The principal runs `/save my-project`. The light check runs, the
   principal confirms the message and the commit is made. The
   histories have diverged, so the save rebases the principal's own
   commits onto the remote.
4. One file conflicts. The save leaves the rebase standing and names
   the file. Nothing is lost.
5. In the step of a conflict, Claude lays both sides out as a
   walkthrough. The principal decides, and Claude writes the chosen
   wording.
6. Claude proposes the finishing commands, staging the file and
   continuing the rebase. The hook puts each to the principal, and
   each runs on his yes.
7. `/save my-project` runs again and pushes. It then says how what
   GitHub ran on the pushed commit ended.

## See also

- [Save your work](../use/save-your-work.md): the save.
- [Release a version](../use/release-a-version.md): the release.
- [Pull from the remote](../use/pull-from-the-remote.md): the pull.
- [Work on a branch](../use/work-on-a-branch.md): branches.
- [Settle a conflict](../use/settle-a-conflict.md): the step of a
  conflict, the one place Claude's git asks the principal.
- [Working together on one project](working-together.md): the three
  ways of merging and what the forge promises two people on one
  project.
- [The ledger, made from the records](the-ledger.md): why the ledger
  is made at read time and kept out of git.
- [The commit message](the-commit-message.md): what the subject and
  the body of a commit hold, and why.
- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md):
  what waits on GitHub and how what it ran ended, read and said.
- [Projects and the engine](projects-and-the-engine.md): why `forge`
  names the engine and the forge's own project beside it.
- [The tests](the-tests.md): the tests that make the portability rule
  a run.
- [Scripts](../reference/scripts.md): the scripts themselves.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
