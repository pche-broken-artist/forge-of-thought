---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 29dbb31468810ba1
inputs:
  - CLAUDE.md#Persistence (git)
  - CLAUDE.md#What this workspace is
  - .claude/skills/save/SKILL.md#The step of a conflict
  - .claude/reference/development.md#Portability
  - .claude/reference/development.md#GitHub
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

Persistence in git is the way the forge keeps its work in git: the
scripts of the forge are the one door through which Claude writes to
git, and two commands, the save and the release, carry work to the
remote at two speeds. This page explains how that door is held, how
work travels out and in, how branches and merging fit, and why it is
built so. It is for anyone who uses the forge, extends it or weighs
it up.

## What it is

The engine (the repository that holds the forge's commands, skills,
agents and scripts) is one git repository with a remote. Every
project under `projects/` is a repository of its own. `main` is the
released line.

The forge runs in Claude Code, Anthropic's agent for the command
line. The slash commands, the skills, the agents and the hooks of
Claude Code are the forge's mechanisms. A hook is a small program
that Claude Code runs before a tool of Claude's does its work.

The rule of persistence has two halves:

- Writing git goes through the scripts in `scripts/`. Nothing of
  Claude's own commits, pushes, pulls, merges, tags or changes a
  configuration except through a script.
- Reading git is open. Claude may look at the status, the log or a
  difference with git itself.

There is one exception to the first half. The few commands that
finish the step of a conflict are put to the principal (the person
whose thinking is forged, and the final authority on its content)
and run on his yes.

The rule binds the forge, not the principal. His own git from his
own shell is his.

## How it works

### The wall between reading and writing

The line between reading and writing is held for Claude by a hook,
`scripts/hook-git.py`, configured in the engine's settings
(`.claude/settings.json`). Claude Code runs it before every command
Claude sends to the Bash tool or to the PowerShell tool. It gives
one of three answers to every part of a command that calls git:

- **Allow:** a reading command runs.
- **Ask:** one of the few commands that finish the step of a
  conflict is put to the principal and runs on his yes. The ask
  holds in every permission mode.
- **Deny:** everything else is refused. The refusal names the
  rule and the script of the forge to use instead, where one exists.

What the hook cannot read, it refuses.

git runs through the Bash tool alone. On the PowerShell tool any
command that calls git is refused, a reading one included. The
refusal says that git runs through the Bash tool. So there is one
parser and one door, and the next try goes to the right place
instead of guessing.

The same settings switch the attribution of Claude Code off.
Claude Code therefore adds and proposes no `Co-Authored-By` or
`Claude-Session` line to a commit. A commit carries the message the
principal confirmed, word for word. What the subject and the body
of that message hold is explained in
[The commit message](the-commit-message.md).

### Two doors, two speeds

Work leaves for the remote through two commands:

- **`/save`** runs the `light` check (its meaning is in the
  [Glossary](../reference/glossary.md)), commits and pushes, on
  whatever branch is checked out. It makes no render and takes
  seconds. See [Save your work](../use/save-your-work.md).
- **`/release`** runs from `main` only and refuses on any other
  branch, naming it. It runs its checks and settles their findings
  with the principal. For the engine it runs the tests first. It
  offers the documentation, makes the README and the release notes,
  and ends with a save carrying the release message and the tag
  `v<intent version>`, which every release gets, a major alike. That
  closing save runs without a second `light` check, since the
  release ran its checks already. For the engine, the release on
  GitHub follows once the push has passed. See
  [Release a version](../use/release-a-version.md).

After every push, a save's and a release's alike, Claude waits for
what GitHub runs on the pushed commit and says how it ended.

In the commands of git (`/save`, `/pull`, `forge-branch` and
`/release`) the word `forge` names the whole: the engine and the
forge's own project cloned beside it, each with its own commit. Why
it does is explained in
[Projects and the engine](projects-and-the-engine.md).

### The door inward

`/pull` is the door inward. The forge looks at the remote and says
the state of the branch against it as a fact:

- up to date;
- behind;
- ahead;
- diverged;
- no upstream (the origin was reached and has no such branch);
- unreachable (the origin itself could not be reached, said with
  git's own reason);
- no origin.

A state is said only of an origin the forge has just seen. Where git
could not reach it, nothing is said of the branch against it.

Beside the state, the forge says what waits on GitHub outside git
and how the last run on the origin's head ended. What it reads there
is explained in
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md).

`/pull` pulls only a clean repository that is behind. Each other
state gets an offer, never an action: ahead or no upstream, a save;
behind with unsaved work, a save first; unreachable, to mend git's
way to the origin and look again. At diverged, the principal merges
the remote into his branch by his own hand or lets `/save` rebase
his own commits onto the remote. The forge never pulls or merges on
its own judgement. See
[Pull from the remote](../use/pull-from-the-remote.md).

### Branches and merging

Branches are voluntary and left to git. Whoever does not use them
works on `main` and sees none of this. See
[Work on a branch](../use/work-on-a-branch.md).

Merging belongs to git, by hand or by a merge request. The
integrator (the person who brings a branch into `main`) merges on
his own clone with git itself, outside the forge's scripts.

What git leaves standing in conflict is settled in the step of a
conflict. The conflict is left standing, not aborted. Claude lays
both sides out as a walkthrough (one item per message, each closed
by the principal's verdict), the principal decides, Claude writes the
chosen wording, and the finishing commands run on the hook's ask.
Then the save runs again. See
[Settle a conflict](../use/settle-a-conflict.md).

Every file of a project has one of three ways of merging, and the
forge tells git which one. The three ways, and what the forge
promises two people on one project, are explained in
[Working together on one project](working-together.md).

### Derived files are made on main

The files made for a reader (the renders, the README, the release
notes, the documentation and the like) are made only on `main`. At a
merge they are taken as `ours`: the local side wins, and the file is
made again.

Whatever makes a derived file or migrates a project (`/release`,
`/publish`, `/document` and `/migrate`) therefore runs on `main`
only. It refuses a repository that is behind or diverged from its
origin and offers `/pull`.

It also refuses a repository whose origin could not be reached. The
exception is `/publish`, which then says so, with git's reason, and
goes on only on the principal's word.

`ours` is a merge driver that git does not have built in. `/setup`
registers it once per machine, on the principal's word, together
with the git settings it needs. The status script says when the
registration is missing.

### What git does not carry

- **The ledger.** The ledger (the table of the state of every
  document of a project) is not in git at all. It is made from the
  documents whenever it is read. See
  [The ledger, made from the records](the-ledger.md).
- **The commit identity.** Who a commit is by is decided by git,
  resolved per git host by the principal's own git configuration.
  The forge sets no identity anywhere. `/setup` offers to write that
  configuration and one global guard. With the guard, a commit in a
  repository whose host has no identity fails aloud instead of
  taking a default. A save commits nothing until git resolves an
  identity for the repository.
- **Immutability.** That some documents are never edited is a rule
  of the process, kept by convention. git does not enforce it.

### Portability

The scripts are Python. `python` on PATH is their one prerequisite;
a system that has only `python3` gives it that name. They are
written to run unchanged on Linux and macOS, and `scripts/` is the
only layer bound to a platform.

How far that is proved differs:

- The engine's tests run in CI on Linux and Windows at every push.
  The git scripts, the ledger, the `light` check and the git hook's
  judgement are among them.
- The conversions of documents are tested only for their failure
  when the conversion tool is missing.
- The per-prompt hook is a writing rule, not a claim, until a run
  says otherwise.
- Nothing has run on macOS. There the whole set is the writing rule
  alone.

The tests themselves are explained in [The tests](the-tests.md). The
scripts are listed in [Scripts](../reference/scripts.md).

## Why

**Why reading is open.** Reading changes nothing. Serving it through
the scripts would have meant copying git verb by verb.

**Why a hook and not rules.** A write of git outside the scripts is
refused, not merely discouraged, on every way Claude can reach git.
The hook was chosen over deny rules in the settings for several
reasons:

- A rule on a prefix matches only the text usually typed, and a
  slightly different spelling of the same write passes it.
- A deny rule cannot be carved out by an allow rule and is not
  overridden by a hook.
- Two walls with one hole read worse than one.

The price is a parser of the shell that is a heuristic. That is why
what it cannot read, it refuses. A sandbox of the operating system
was dropped. It is not available on Windows, where enforcing it
meant no shell at all.

**Why git runs in one shell.** One shell gives the same experience on
every system. On the PowerShell tool, a refusal that names the way to
go replaced a deny rule whose refusal named none and left the next
try to guess.

**Why the rule binds the forge and not the principal.** The reason is
not recorded.

**Why a commit carries no attribution line.** The commit message is
the one the principal confirmed, word for word. No further reason is
recorded.

**Why two doors.** The renders cost minutes and tokens beyond reason
at every save. With the renders at the release only, the README on
`main` is current at every release. In between it is stale visibly,
in the `/forge` map, never silently.

**Why not one door that renders only what went stale.** A save that
regenerated only the renders whose recipe or input had moved was
considered and rejected. It would add a state of staleness that
`/save`, `/forge` and `/check` must all read alike. The two commands
save everything that shape would save and add nothing.

**Why branches stay voluntary.** A fixed working branch, with a
switch of the forge that merges it into `main` at the release, was
rejected. It would be the first step towards a wrapper of git that
the principal does not want: merge and conflict logic in the forge's
hands, and two branches a non-developer must understand. It would
also force a branch on those who do not need one.

**Why the forge looks but never pulls on its own.** The principal
works on more than one machine. A clone behind its origin is
therefore the normal case, and a map drawn from it is a map of the
wrong state. An origin that was not seen and is read as up to date is
the same map of the wrong state. A pull or a merge made on Claude's
judgement would be work done without the principal's word.

**Why derived files are made on main, and the refusals.** A save
rebases one's own commits onto the remote where both sides moved on,
and in that rebase `ours` turns round. A fresh README would then
silently lose to an older one, and the tag of a major would mark a
wrong state.

A release also refuses an unreachable origin. It ends with the push
and the tag and cannot finish without the origin. What it made
meanwhile would stand on a `main` nobody compared.

The documentation refuses it too. Its pages are taken as `ours` at a
merge. Made on a `main` nobody compared, they would silently lose to
older ones.

A migration refuses it as well. It is one large change that runs
once, on one clone. A clone that cannot see the origin cannot know it
is that clone.

A publish does not refuse it. A published file is made to be handed
over now. Its file conflicts aloud and is never merged silently. A
file made from an older render is shown as stale once the origin is
seen again.

**Why the registration is checked.** A clone where `ours` is not
registered silently falls back to a conflict on the derived files.
One registration per machine was chosen over one per repository,
which a migration must not touch.

**Why the ledger is out of git.** The ledger was the one file present
at every collision of two people or two windows on one project, since
every operation wrote it. Made at read time, it stops existing as a
thing to merge.

**Why the identity is left to git.** An identity kept by the forge
duplicated what the principal's own git configuration already
resolved, and every repository carried the same identity twice.

**Why immutability is a process rule.** git protects nothing from a
commit that rewrites a file. The rule costs nothing. A mechanism
would be one more layer to maintain, and it still would not stop an
edit by hand.

**Why portability is proved by a run.** The reason is not recorded.

## A worked example

A principal works on a project `<slug>` on a branch `<branch>`.

1. Claude reads the log of the project with git itself. The hook
   allows it.
2. Claude reaches for git to commit directly. The hook refuses and
   names `/save` as the door.
3. The principal runs `/save <slug>`. The `light` check runs, the
   principal confirms the drafted message, and the save commits and
   pushes the branch. It then says that the run GitHub started on
   the commit passed.
4. The integrator merges `<branch>` into `main` on his own clone,
   with git. Git leaves one sentence of the intent in conflict. In
   the step of a conflict, Claude lays both sides out, the
   principal picks one, Claude writes it, and the finishing commands
   run on the principal's yes. The save runs again.
5. On another machine, the principal opens the forge. `/pull` says
   that `main` is behind its origin and the repository is clean, and
   pulls.
6. The principal runs `/release <slug>` on `main`. The release runs
   its checks and settles their findings with him, makes the README
   and the release notes, and ends with a save carrying the release
   message and the tag `v<intent version>`.

Had the principal run `/release <slug>` on `<branch>`, it would have
refused and named the branch. Had `main` been behind, it would have
refused and offered `/pull`.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
