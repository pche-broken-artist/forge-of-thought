---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: abad5b8b0c5db5c8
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

Persistence in git is how the forge keeps its documents in git: Claude
reads git freely, but writes to it only through the forge's own
scripts. This page explains that rule, the hook that holds it, the two
ways a change reaches the remote (a save and a release), how the forge
looks at the remote and why files made for a reader are made on `main`
only. It is written for whoever uses the forge, extends it or
evaluates it. The principal (the person whose thinking is forged, and
the final authority on what is written) meets the rule only where
Claude asks him to finish a conflict.

## What it is

The forge runs in Claude Code, Anthropic's agent for the command line.
Its slash commands, skills, agents and hooks are mechanisms of Claude
Code. A hook is a program Claude Code runs before a tool of Claude's
is used, and which may allow, refuse or put to the principal what
Claude is about to run.

The engine (the forge's own repository of scripts, skills and
templates) is one git repository with a remote. Every project under
`projects/` is a repository of its own. `main` is the released line.

The rule is one sentence: the scripts in `scripts/` are the door to a
write of git. Nothing of Claude's own commits, pushes, pulls, merges,
rebases, makes branches or tags, or touches a remote or a
configuration except through a script. Reading git directly is open
to Claude. A few commands that finish a conflict are the one
exception: they run on the principal's yes.

## How it works

### The hook that holds the line

The line between reading and writing is held for Claude by a hook,
`scripts/hook-git.py`, configured in the engine's settings
(`.claude/settings.json`) on the Bash tool and on the PowerShell tool.
Claude Code runs it before every command Claude sends to either tool.
It gives one of three answers to a command that calls git:

- allow: a reading command, which changes nothing.
- deny: every write, and anything the hook cannot read. The refusal
  names the rule and the script of the forge to use instead, where
  one exists.
- ask: the few commands that finish the step of a conflict. Claude
  Code puts the command to the principal, and it runs on his yes. The
  ask holds in every permission mode of Claude Code.

A command that is not git is left to Claude Code's own permission
rules.

On the PowerShell tool the hook refuses any git, a reading one
included. The refusal says that git runs through the Bash tool, so
the next try goes there. git thus runs through the Bash tool alone.
The Bash tool is the one the forge has on every system, Git Bash on
Windows.

The rule binds the forge, not the principal. The hook is for Claude's
tools alone. The principal's own git, typed in his own shell, is his.

### The commit

A commit carries the message the principal confirmed, word for word.
The settings switch Claude Code's attribution off, so Claude Code
adds and proposes no `Co-Authored-By` or `Claude-Session` trailer.
What the subject and the body of the message hold is said in
[The commit message](the-commit-message.md).

The commit identity (the name and address a commit is signed with)
is git's, not the forge's. It is resolved per git host by the
principal's own git configuration, and the forge sets no identity
anywhere. `/setup` offers to write that configuration and one global
guard. With the guard, a commit in a repository on a host with no
identity fails aloud instead of silently taking a default. A save
commits nothing until git resolves an identity for the repository.

### Two doors, two speeds

A change reaches the remote through one of two commands.

- `/save` runs the light check, commits and pushes, on whatever branch
  is checked out. It makes no render and takes seconds. After the
  push it says how what GitHub ran on the pushed commit ended. See
  [Save your work](../use/save-your-work.md).
- `/release` runs on `main` only and refuses elsewhere, naming the
  branch. See [Release a version](../use/release-a-version.md).

A release runs in a fixed order, by hand or run through:

1. For the engine, the tests. A red test stops the release.
2. Its checks, with their walkthrough (one finding per message, each
   settled by the principal's verdict).
3. The documentation, which a release offers and never makes on its
   own.
4. The README and the release notes.
5. The state render.
6. The save, with the release message and the tag
   `v<intent version>`, at every release. This closing save runs
   without a second light check, since the release ran its checks
   already.
7. For the engine, its release on GitHub, once the push and what
   GitHub ran on it have passed (see
   [What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md)).

In the commands of git (`/save`, `/pull`, the branch script and
`/release`) the word `forge` names the whole: the engine and the
forge's own project cloned beside it, each its own commit. See
[Projects and the engine](projects-and-the-engine.md).

### The door inward

`/pull` is the door inward. The forge looks at the remote and says
the state of the branch against its origin as a fact:

- up to date
- behind
- ahead
- diverged
- no upstream (the origin was reached and has no such branch)
- unreachable (the origin itself could not be reached, said with
  git's own reason)
- no origin

A state is said only of an origin the forge has just seen. Beside
the state the forge says what waits on GitHub outside git, and after
a push a save says how what GitHub ran ended (see
[What the forge reads on GitHub, and what it posts](what-the-forge-reads-on-github.md)).
`/pull` pulls only a clean repository that is behind. The forge never
pulls or merges on its own judgement. See
[Pull from the remote](../use/pull-from-the-remote.md).

### Branches and merging

Branches are voluntary. Whoever does not use them works on `main`
and sees none of this; see [Work on a branch](../use/work-on-a-branch.md).
A merge is git's. The integrator (whoever merges a branch) makes it
on his own clone with git itself, by hand or by a merge request,
outside the forge's scripts. What git leaves standing is settled in
the step of a conflict: Claude lays both sides out, the principal
decides, and the finishing commands run on the hook's ask (see
[Settle a conflict](../use/settle-a-conflict.md)).

Every file of a project has one of three ways of merging, and the
forge tells git which one; see
[Working together on one project](working-together.md).

### Files made for a reader, made on `main`

The files made for a reader (the renders, the README, the release
notes, the documentation, the state render, the published
companions) are made only on `main`. At a merge they are taken as
`ours` and made again. So whatever makes such a file or migrates a
project runs on `main` only:

- `/release`
- `/publish`
- `/document`
- `/migrate`

Each refuses a repository that is behind or diverged and offers
`/pull`. Each also refuses one whose origin could not be reached.
`/publish` is the exception: there it says so, with git's reason, and
goes on only on the principal's word.

`ours` is a merge driver that git does not have built in. `/setup`
registers it once per machine, with the settings of git it needs.
The status script says when the registration is missing.

### What is not in git, and what git does not guard

The ledger (the one source of truth for state, built from the
documents by a script) is not in git at all. It is made whenever it
is read; see [The ledger, made from the records](the-ledger.md).

Immutability of documents (reviews, challenges, sources, research) is
a process rule, kept by convention. Git does not enforce it.

### The scripts and where they run

The scripts are Python, and `python` on PATH is their one
prerequisite. A system that has only `python3` gives it that name.
They are written to run unchanged on Linux and macOS, `scripts/` being
the only part of the forge bound to a platform. What has been proved
by a run, and what is a writing rule only:

- The engine's tests run in CI on Linux and Windows at every push.
  The git scripts, the ledger, the light check and the git hook's
  judgement are among them.
- The conversions are tested only for how they fail without their
  tool.
- The per-prompt hook stays a writing rule until a run says
  otherwise.
- Nothing has run on macOS. There the whole set is the writing rule
  alone.

The tests themselves are described in [The tests](the-tests.md), and
the scripts in [Scripts](../reference/scripts.md).

## Why

**One door for writing.** Reading stays open. This is because reading
changes nothing, and the scripts would otherwise have had to copy git
verb by verb to serve it. A write outside the scripts is refused, not
merely discouraged, on every way Claude can reach git, so that there
is one door.

**A hook, not deny rules.** Claude Code's permission system offers
deny rules, but a prefix rule matches only the text usually typed,
and a write spelled another way passes it. A deny rule cannot be
carved out by an allow rule and is not overridden by a hook. Two
walls with one hole read worse than one. The cost of the hook is a
parser of the shell that is a heuristic. So what it cannot read, it
refuses. A sandbox of the operating system was set aside, because it
is unavailable on Windows, where enforcing it meant no shell at all.

**One shell for git.** git runs through the Bash tool alone so that
there is one parser and one door. One shell is also the same
experience on every system. A refusal on the PowerShell tool names
the way to go, so that it never leaves the next try to guess.

**The rule binds the forge, not the principal.** The reason is not
recorded.

**No attribution line.** A commit carries no trailer because its
message is the one the principal confirmed, word for word.

**The identity is git's.** An identity kept by the forge would
duplicate what the principal's own git configuration already
resolves. The guard is there so that a missing identity fails aloud
instead of silently taking a default.

**Two doors, not one.** The renders cost minutes and tokens beyond
reason at every save. With the renders made at the release only, the
README on `main` is current at every release. In between it is stale
visibly, on the map, never silently. A single save that would
regenerate only the renders whose inputs moved was rejected. It would
add a staleness state that `/save`, `/forge` and `/check` must all
read alike, while the two commands save everything and add nothing.

**Merging is git's.** A fixed working branch with a switch of the
forge that merges was rejected. It would put merge and conflict logic
in the forge's hands, as a first step towards a wrapper of git the
principal does not want. It would also force a branch on those who
do not need one.

**A state only of an origin just seen.** The principal works on more
than one machine, so a clone behind its origin is the normal case. A
map drawn from it is a map of the wrong state. An origin that was not
seen and is read as up to date is that same map of the wrong state.
The forge never pulls or merges on its own, because a pull or a merge
made on Claude's judgement would be work done without the principal's
word.

**Files for a reader on `main` only.** In the rebase of a save,
`ours` turns round. A fresh README would then silently lose to an
older one, and a major's tag would mark a wrong state. A release
refuses an unreachable origin as well. It ends with the push and the
tag and cannot finish without the origin, and what it made meanwhile
would stand on a `main` nobody compared. The documentation refuses it
too, because its pages made on a `main` nobody compared would
silently lose to older ones at a merge. A migration refuses it,
because it is one large change that runs once, on one clone, and a
clone that cannot see the origin cannot know it is the one.

**`/publish` goes on.** A published file is made to be handed over
now. Its binary conflicts aloud and is never merged silently. A file
made from an older render is shown as stale once the origin is seen
again.

**The registration of `ours`.** The status script says when it is
missing, because an unregistered clone silently falls back to a
conflict.

**The ledger out of git.** The ledger was the one file present at
every collision of two people or two windows on one project, since
every operation wrote it. Made at read time, it stops existing as a
thing to merge.

**Immutability as a process rule.** Git protects nothing from a
commit that rewrites a file. The rule costs nothing, and a mechanism
would be one more layer to maintain that still would not stop a hand
edit.

**Portability proved by a run.** That portability is verified by a
run is stated. The reason for it is not recorded.

## A worked example

The principal works on a project `my-project` on two machines.

1. On the second machine, `/pull` looks at the origin and says the
   branch is behind. The repository is clean, so it pulls.
2. The principal and Claude work a round, and Claude is about to
   commit through git directly. The hook refuses the command and
   names `/save` as the door.
3. `/save my-project` runs the light check, commits with the message
   the principal confirmed, and pushes. It then says that what GitHub
   ran on the commit passed.
4. Later, on `main`, `/release my-project` runs its checks, makes the
   README and the release notes, and closes with a save that tags the
   release `v<intent version>`.
5. Had the origin been unreachable at step 4, the release would have
   refused and said so, and nothing would have been made.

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

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
