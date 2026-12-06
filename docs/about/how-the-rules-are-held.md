---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: abf383156a3d9eef
inputs:
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Prime directives
  - CLAUDE.md#Working methods
  - CLAUDE.md#Isolated reviewers
  - CLAUDE.md#Commands
  - CLAUDE.md#ID scheme
  - CLAUDE.md#Repository layout
  - .claude/settings.json
  - scripts/hook-walkthrough.py
  - scripts/hook-git.py
  - projects/forge/10-intent.md#POS.0930
  - projects/forge/10-intent.md#POS.0950
  - projects/forge/10-intent.md#POS.1030
  - projects/forge/10-intent.md#POS.1070
  - projects/forge/10-intent.md#POS.1090
  - projects/forge/10-intent.md#POS.1170
  - projects/forge/10-intent.md#POS.1190
  - projects/forge/10-intent.md#REJ.0500
  - projects/forge/10-intent.md#POS.1200
  - projects/forge/10-intent.md#POS.2100
  - projects/forge/40-solution-design.md#The instruction layer
  - projects/forge/40-solution-design.md#SOL.0110
  - projects/forge/40-solution-design.md#SOL.0520
  - projects/forge/40-solution-design.md#SOL.1050
---

# How the rules are held

The forge keeps its rules in force through a small always-loaded
core, a hook that repeats the rules that fade, files that are read
when their situation arises, and the permission rules of the tool
it runs in. This page explains how these parts work together, in a
long conversation and inside a subagent, and why each part is
there. It is written for the extender, who changes the forge, and
for the evaluator, who wants to know what the forge can promise.

## What it is

The forge is a set of files that tell Claude how to work. Those
files are the operating layer, described in
[What the forge is made of](../extend/what-it-is-made-of.md). The
forge runs in a harness: Claude Code, Anthropic's agent for the
command line, whose slash commands, skills, agents and hooks are
the forge's mechanisms. The engine's settings configure the
harness's hooks and permission rules. Every term of the forge is
given in one line in the [Glossary](../reference/glossary.md).

The rules are held in four ways:

- one always-on core, `CLAUDE.md`, loaded into every session (one
  run of Claude Code) and into every subagent (an agent Claude
  launches to do one job in its own context);
- files read on demand, which the core names but does not carry;
- a hook that repeats, at every prompt, the rules that must hold
  through a long conversation;
- the harness's permission rules and a second hook, which enforce
  what they can.

Behind all four stands one rule: one mechanism lives in one place.
Whatever the forge has a procedure for (a command, a skill, a
script, an agent) is used through its own definition and cited by
path everywhere else. A procedure stated in two places is a defect.

## How it works

### The core and the files read on demand

`CLAUDE.md` holds what must hold in every session and for every
subagent. Everything else is a file read when its situation arises.
The core names such a file and does not carry its content:

- the table of the commands is `.claude/reference/commands.md`,
  read when a command is looked for;
- the table of the ID prefixes is `.claude/reference/id-prefixes.md`,
  read when a prefix is looked for;
- the layout of the engine's root is
  `.claude/reference/repository-layout.md`, read when a file of the
  engine is looked for;
- the layout of a project and of a library is
  `.claude/reference/project-layout.md`, read when a file of a
  project is made, placed, named or looked for.

The pattern is the same throughout. What is always on is one
sentence and a pointer. The detail is a file read when its
situation arises.

### The hook at every prompt

A per-prompt hook, `scripts/hook-walkthrough.py`, is configured in
`.claude/settings.json`. The harness runs it at every prompt of the
principal (the person whose thinking is being forged, final
authority on all content) and adds what it prints to the context of
that turn. It prints:

- the one-item rule of the walkthrough (a list of decisions worked
  one item per message), with the verdict line
  `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark` that closes
  every proposition;
- the pointer to the full shape of the walkthrough,
  `.claude/skills/walkthrough/SKILL.md`, for when a walkthrough or
  an interview runs;
- the line on tools: where the forge has a script, the script is
  used and never the raw tool, and the scripts are found through
  their index, `.claude/reference/scripts.md`, read once in a
  conversation before anything else is done;
- the line on skills: where the forge has a skill for what is
  asked, the skill is run at once and its work is never done by
  hand;
- the line on own commands: before running anything of its own that
  is not plain reading, Claude says what it does and why, and waits
  for the principal's yes;
- the line on consent: nothing is written, run or changed that was
  not agreed and approved;
- the line on decisions: every question that asks the principal to
  decide is one proposition, closed with the verdict line.

A hook of this kind adds context. It does not enforce anything.
Whether a repeated rule is acted on is judged by how Claude behaves
in use.

### The index of the scripts

What a script is for is written once, in the script's own header.
The index, listed in [Scripts](../reference/scripts.md), is made
from those headers by a script, and nobody keeps it by hand. The
hook's line on tools points at the index. The core carries nothing
of the listing. The index is read on demand, so it adds nothing to
what is always loaded.

### What the harness enforces

The engine's settings file, `.claude/settings.json`, holds three
deny rules and two hooks:

- a deny rule keeps Claude from reading `~/.ssh`;
- a deny rule keeps Claude from reading `~/.aws`;
- a deny rule closes the PowerShell tool to git entirely, so that
  every git command Claude sends goes through one tool;
- the per-prompt hook described above;
- a second hook, `scripts/hook-git.py`, run before every command
  Claude sends to the Bash tool.

The second hook holds the line between reading git and writing it:
reading is open, and a write outside the forge's scripts is refused
with the name of the script to use instead. How that line runs is
explained in [Persistence in git](persistence-in-git.md).

This protection is the harness's permission system. It is not a
sandbox of the operating system. The exact settings are listed in
[Configuration](../reference/configuration.md).

### Commands that change files at once

A command that changes files the moment it runs, with no round of
conversation and no word to write in between, starts on the
principal's word. It never starts on Claude's judgement. The
principal invokes it by slash, or asks in his own words and Claude
invokes the skill itself. Claude never replays the command's steps
by hand.

No field of the harness blocks the model from these commands. Every
skill can be invoked by the model. The guard is conduct: the
step-by-step method (any action needing consent arrives as one
step, with its operation, target and reason, and runs on the
principal's word), described in
[The working methods](working-methods.md), together with the wall
on git.

A command that writes only at the end of a round on the principal's
word, or files the record of a run he asked for, needs no guard.
The word is already in its procedure.

### Inside a subagent

A subagent sees nothing of the conversation. It receives what the
session loaded at its start, `CLAUDE.md` among it, and may take that
copy for the file on disk. So every isolated subagent of the forge
reads its inputs from disk in its own run. It also lets no fact of
one installation into what it returns, and the files it generates
are scanned mechanically before they are kept.

The per-prompt hook does not reach an isolated subagent. What holds
there is what the subagent's own definition and the core say.

### One model

The whole forge runs on one model, the one the session runs on.
There are three exceptions, named by kind:

- the headless conversions behind `/publish`;
- the writer of a mirrored page of the documentation;
- the light check.

### Behaviour lives in the engine

Claude Code keeps a memory of its own per directory, outside the
repository. Whatever it learns there about how the forge should
work is written into the engine's files and removed from memory.
Memory keeps only what is personal to one principal.

### One door for help

The forge explains itself through one command, `/man`. It is a
reader with no text of its own. It reads the definitions and the
documentation in the run and never answers from memory. A need said
in free words is answered with the way the forge has for it. How
you use it is shown in
[Look up a command, or ask how to do something](../use/look-up-a-command.md).
There is no second help command.

## Why

**Why one core and files read on demand.** The core is the file
Claude Code loads into every session. What it costs is its size,
because every session and every subagent carries it. So the core
carries the rule and the pointer, and the detail waits in a file.

**Why one mechanism in one place.** Two copies of a procedure
drift. The copy that lacks a rule silently loses it.

**Why a hook repeats rules.** Text loaded once dissolves as the
conversation grows. A rule that must hold in a long conversation is
therefore not trusted to `CLAUDE.md` alone.

**Why the scripts are found through one page made from them.** That
Claude uses the forge's script holds only as far as Claude knows a
script exists for the job. There are three reasons for the page:

- a list kept by hand goes stale;
- a tool named nowhere in what the model has read is almost never
  used;
- a file pointed at in words is opened only if the model decides to.

Because of the third reason, the hook's pointer is worded as an
order and not as an offer. Whether the page, once read, is acted on
late in a long conversation is judged by behaviour.

**Why the PowerShell tool is closed to git whole.** So that there is
one parser of git commands and one door.

**Why a permission system and not a sandbox.** A sandbox of the
operating system is unavailable on Windows. Enforcing one there
meant having no shell at all.

**Why no harness field blocks the commands.** Such a field did not
make Claude wait for the principal's word. It made Claude mimic the
command outside the skill, where the principal could not see it.

**Why subagents read from disk.** A subagent's copy of a file may be
older than the file on disk.

**Why one model.** So that the strongest model the forge runs on is
a decision, and never the accident of a setting that has aged. The
reasons for the exceptions:

- a headless run has no session model, so each conversion needs an
  explicit default of its own;
- a mirrored page leaves the model no room, so a faster model can
  write it;
- the light check verifies bookkeeping and runs at every save.

**Why behaviour never lives in memory.** So that every installation
of the forge behaves the same, and a new principal meets the same
forge as the one before.

**Why only one help command.** A second name for a question is one
more thing to learn.

## A worked example

Late in a long conversation on a project called `<slug>`, the
principal writes in his own words that the work should be saved.

1. The hook has added its lines to this turn, as to every turn. The
   line on tools tells Claude to read `.claude/reference/scripts.md`
   if it is not yet in the conversation. The line on skills tells it
   to run the forge's skill for what is asked.
2. Claude invokes the skill for saving itself. It does not type the
   git commands of that skill by hand.
3. Suppose Claude did reach for a raw `git commit` in the Bash tool.
   The git hook refuses it and names the forge's script to use
   instead. The same command in the PowerShell tool is refused by a
   deny rule.
4. The light check runs at every save, in an isolated subagent. The
   hook's lines do not reach it. It reads its inputs from disk,
   because its copy of `CLAUDE.md` may be older than the file.

At each step the rules were held by a different means: the hook's
repeated lines, the skill as the one place of the procedure, the
permission rules, and the subagent's own reading from disk.

## See also

- [What the forge is made of](../extend/what-it-is-made-of.md): the
  files of the operating layer.
- [Scripts](../reference/scripts.md): the index of the scripts, made
  from their headers.
- [Persistence in git](persistence-in-git.md): the hook that holds
  the line between reading and writing git.
- [The working methods](working-methods.md): the step-by-step method
  the guard rests on.
- [Look up a command, or ask how to do something](../use/look-up-a-command.md):
  the manual, `/man`, as you use it.
- [Configuration](../reference/configuration.md): the settings,
  exactly.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
