---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 4d8bb856919003b0
inputs:
  - CLAUDE.md#Persistence (git)
  - CLAUDE.md#What this workspace is
  - .claude/skills/save/SKILL.md#The step of a conflict
  - .claude/reference/development.md#Portability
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

Persistence in git is the way Forge of Thought keeps its files in git:
Claude reads git freely, but writes to it only through the forge's own
scripts. This page explains how that line is held, why there are two
doors outward (a quick save and a full release) and one door inward (a
pull), and why the rules are as they are. It is for anyone who uses
the forge, extends it or weighs it up.

## What it is

The forge runs in Claude Code, Anthropic's agent for the command line.
The slash commands, the skills, the agents and the hooks of Claude Code
are the forge's mechanisms. Claude is the machine that does the work;
the principal is the person whose thinking is forged and who has the
final word on everything.

Every repository the forge works with is plain git. The engine is one
repository with a remote, and every project is a repository of its
own. `main` is the released line. Branches are voluntary and left to
git.

The rule at the centre is short:

- **Writing git goes through the scripts.** The scripts in `scripts/`
  are the door to a write of git: a commit, a push, a pull, a branch, a
  tag and the like.
- **Reading git is open.** Claude may read git directly.
- **The step of a conflict is the one exception.** The few git commands
  that finish a conflict are put to the principal and run on his yes.

The rule binds the forge, not the principal. His own git, typed in
his own shell, is his.

## How it works

### The wall

A hook is a script Claude Code runs at a fixed moment, here before
every shell command Claude sends. The engine's settings file,
`.claude/settings.json`, registers the hook `scripts/hook-git.py` on
the Bash tool. The hook reads the command and gives one of three
answers for every part of it that calls git:

- **Allow:** a reading command.
- **Ask:** one of the few commands that finish the step of a conflict.
  Claude Code puts the command to the principal and runs it on his yes.
  The ask holds in every permission mode.
- **Deny:** everything else. The answer names the script of the forge
  to use instead, where one exists. What the hook cannot read, it
  denies.

A part of a command that is not git is left to Claude Code's ordinary
permissions. A deny rule in the same settings file closes the other
shell tool to git whole. So there is one door and one judge of it.

```mermaid
flowchart LR
    C[Claude sends a shell command] --> H{hook-git}
    H -->|reads git| A[allow]
    H -->|finishes a conflict| Q[ask the principal]
    H -->|writes git, or cannot be read| D[deny, and name the script]
    D --> S[the forge's script does the write]
```

### The commit

A commit carries the message the principal confirmed, word for word.
The settings switch Claude Code's attribution off, so it adds and
proposes no co-author or session line in the message. What the subject
and the body of a commit message hold is set out in
[The commit message](the-commit-message.md).

The commit identity (the name and address a commit is signed with)
belongs to git, not to the forge. It is resolved per git host by the
principal's own git configuration, and the forge sets no identity
anywhere. `/setup` offers to write that configuration and one global
guard. With the guard, a commit in a repository on a host with no
identity fails aloud instead of silently taking a default. A save
commits nothing until git resolves an identity for the repository.

### Two doors, two speeds

There are two commands that write outward.

**`/save`** is the quick door. It runs the light check, commits and
pushes on whatever branch is checked out. It renders nothing and takes
seconds. The step-by-step use is described in
[Save your work](../use/save-your-work.md).

**`/release`** is the full door, and it runs from `main` only. Inside
every release the order is fixed:

1. For the engine, the tests first. A red test stops the release.
2. The checks, with their findings settled with the principal in a
   walkthrough (the forge's way of working a list one item per
   message, each closed with the principal's verdict).
3. The documentation: the release does not regenerate it, it says how
   old it is and offers `/document`.
4. The README and the release notes, regenerated every time.
5. The state render.
6. The save, with the release message and, at an approved major
   version, the major's tag. This closing save runs without a second
   light check, since the release ran its checks already.

The step-by-step use is described in
[Release a version](../use/release-a-version.md).

In the commands of git (`/save`, `/pull`, the branch script and
`/release`) the word `forge` names the whole: the engine and the
forge's own project cloned beside it, each its own commit. Why is said
in [Projects and the engine](projects-and-the-engine.md).

### The door inward

`/pull` is the door inward. The forge looks at the remote and says the
state of the branch against its origin as a fact:

- up to date;
- behind;
- ahead;
- diverged;
- no upstream (the origin was reached and has no such branch);
- unreachable (git could not reach the origin, said with git's own
  reason);
- no origin.

A state is said only of an origin the forge has just seen. Where the
origin could not be reached, nothing is said of the branch against it.
`/pull` pulls only a clean repository that is behind. Behind with
unsaved work, it offers `/save` first. Diverged, the principal merges
by his own hand or lets `/save` rebase his own commits onto the remote.
The forge never pulls or merges on its own judgement.

Beside the state, `/pull` says what waits on GitHub outside git and
how the runs at the origin's head ended. After a push, a save says how
what GitHub ran on the pushed commit ended. Both are explained in
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md).
The step-by-step use is described in
[Pull from the remote](../use/pull-from-the-remote.md).

### Branches and merging

Branches are voluntary; how to use one is described in
[Work on a branch](../use/work-on-a-branch.md). Merging belongs to
git, by hand or by merge request. The integrator (whoever brings a
branch into `main`) merges on his own clone with git itself, outside
the forge's scripts.

What git leaves standing in conflict is settled in the step of a
conflict. The conflict is left standing, not aborted. Claude lays both
sides out as a walkthrough, the principal decides, Claude writes the
wording, and the finishing commands of git run on the hook's ask. Then
`/save` runs again. The step-by-step use is described in
[Settle a conflict](../use/settle-a-conflict.md).

### Ways of merging, and the main-only rule

Every file has one of three ways of merging, and the forge tells git
which one. The three ways and what the forge promises two people on
one project are set out in
[Working together on one project](working-together.md).

The files made for a reader (the renders, the README, the release
notes, the documentation and the like) are made only on `main`. At a
merge they are taken as `ours` and made again. Therefore whatever
makes a derived file or migrates a project runs on `main` only:

- `/release`;
- `/publish`;
- `/document`;
- `/migrate`.

Each of them refuses a repository that is behind or diverged from its
origin, and offers `/pull`. Each also refuses a repository whose
origin could not be reached. `/publish` is the exception: there it
says so, with git's reason, and goes on only on the principal's word.

`ours` is a merge driver that is not built into git. `/setup`
registers it once per machine, with the git settings it needs. The
status script says when the registration is missing.

### What git does not hold

The ledger (the one table of a project's state, built from its
documents) is not in git at all. It is made whenever it is read; why
is said in [The ledger, made from the records](the-ledger.md).

The immutability of documents such as reviews, sources and research is
a process rule, not a mechanism of git.

### The scripts and where they run

The scripts are Python, and `python` on PATH is their one
prerequisite. A system that has only `python3` gives it that name. The
scripts are written to run unchanged on Linux and macOS, and
`scripts/` is the only layer bound to a platform. What each script
does is listed in [Scripts](../reference/scripts.md).

How far that is proved differs:

- **Linux and Windows:** the engine's tests run in CI on both at every
  push, the git scripts and the hook's judgement among them.
- **The document conversions:** tested only for how they fail when the
  conversion tool is missing.
- **The per-prompt hook:** a writing rule, not a claim, until a run
  says otherwise.
- **macOS:** nothing has run there. For macOS the whole set is the
  writing rule alone.

The tests themselves are described in [The tests](the-tests.md).

## Why

**Why the scripts are the door to a write.** Reading changes nothing,
so reading stays open. A script for every reading command would only
copy git verb by verb.

**Why a wall and not conduct alone.** The wall makes a write of git
outside the scripts refused, not merely discouraged, on every way
Claude can reach git, so that there is one door.

**Why a hook and not the settings' deny rules.** A deny rule on git as
a prefix matches only the text usually typed, and a git with options
before its verb passes it. A deny rule cannot be carved open by an
allow rule, and a hook does not override it, so the step of a conflict
could not be let through. Two walls with one hole read worse than one.
The price is that the hook's reading of the shell is a heuristic, and
therefore what it cannot read it denies. A sandbox of the operating
system was not taken, because it is unavailable on Windows, where
enforcing it meant no shell at all.

**Why the rule binds the forge and not the principal.** The reason is
not recorded.

**Why a commit carries no attribution line.** The commit message is to
be the one the principal confirmed, word for word. Beyond that, the
reason is not recorded.

**Why the identity is git's.** An identity kept by the forge would
duplicate what the principal's own git configuration already resolves.
One host serving two identities is accepted as a risk the principal
resolves by hand.

**Why two doors.** The renders cost minutes and tokens beyond reason at
every save. With the renders made at the release only, the README on
`main` is current at every release. In between it is stale visibly,
in the `/forge` map, never silently.

**Why not one door that renders only what is stale.** One `/save` that
regenerated only the renders whose recipe or input moved was weighed
and rejected. It would have saved perhaps a third of the engine's
saves. It would have added a state of staleness that `/save`, the
`/forge` map and `/check` must all read alike. The two-command shape
saves everything and adds nothing.

**Why merging stays git's.** A fixed working branch that the forge
switched to and merged at release was rejected. It was the first step
towards a wrapper of git: merge and conflict logic in the forge's
hands, and two branches a non-developer must understand. It also
forced a branch on those who do not need one.

**Why a state only of an origin just seen.** The principal may work on
more than one machine, so a clone behind its origin is the normal case.
The `/forge` map drawn from such a clone shows the wrong state. An
origin that was not seen and is read as up to date gives that same
wrong state, invisible exactly when the rest of the machine is online.
A pull or a merge made on Claude's judgement would be work done without
the principal's word.

**Why the files for a reader are made on `main` only, and the
refusals.** The rebase of a save turns `ours` round. A fresh README
would then silently lose to an older one, and a major's tag would mark
a wrong state. A release refuses an unreachable origin because it ends
with the push and the tag and cannot finish without the origin, and
what it made meanwhile would stand on a `main` nobody compared. The
documentation refuses it because its pages, made on a `main` nobody
compared, would silently lose to older ones at a merge. A migration
refuses it because it is one large change that runs once, on one
clone, and a clone that cannot see the origin cannot know it is the
one. A publish goes on, on the principal's word, because a published
file is made to be handed over now. The published file is binary: it
conflicts aloud and is never merged silently. A file made from an
older render is shown as stale once the origin is seen again.

**Why the driver's registration is reported.** An unregistered clone
silently falls back to a conflict on the derived files.

**Why immutability is not enforced by git.** Git protects nothing from
a commit that rewrites a file. The rule costs nothing. A mechanism
would be one more layer to maintain, and it still would not stop an
edit by hand.

**Why portability is proved by a run.** The reason is not recorded.

## A worked example

A principal has worked a round on a project with the placeholder slug
`my-project`, and Claude is to save it.

1. Claude reads the state with a reading git command. The hook allows
   it.
2. Claude tries a commit with git directly. The hook denies it and
   names `/save` as the door.
3. Claude runs `/save my-project`. The light check runs, and the save
   commits with the message the principal confirmed. The branch has
   diverged from its origin, and the principal lets the save rebase his
   own commits onto the remote.
4. The rebase stands in conflict in one file. The save leaves it
   standing and says which file is in conflict.
5. Claude lays both sides out as a walkthrough. The principal chooses
   one wording, and Claude writes it into the file.
6. Claude sends `git add` for that file, then `git rebase --continue`.
   The hook answers ask for each, and each runs on the principal's yes.
7. Claude runs `/save my-project` again. The repository is now ahead of
   its origin, and the save pushes it. It then says how what GitHub
   ran on the pushed commit ended.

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
- [The ledger, made from the records](the-ledger.md): why the ledger is
  made at read time and kept out of git.
- [The commit message](the-commit-message.md): what the subject and the
  body of a commit hold, and why.
- [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md):
  what waits on GitHub and how what it ran ended, read and said.
- [Projects and the engine](projects-and-the-engine.md): why `forge`
  names the engine and the forge's own project beside it.
- [The tests](the-tests.md): the tests that make the portability rule a
  run.
- [Scripts](../reference/scripts.md): the scripts themselves.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
