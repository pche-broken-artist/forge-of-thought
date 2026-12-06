---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 8672130647ffc85c
inputs:
  - CLAUDE.md#Prime directives
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Isolated reviewers
  - .claude/settings.json
  - scripts/hook-walkthrough.py
  - scripts/hook-git.py
  - scripts/hook-scripts.py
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
  - projects/forge/10-intent.md#POS.2140
  - projects/forge/40-solution-design.md#SOL.0030
  - projects/forge/40-solution-design.md#SOL.0110
  - projects/forge/40-solution-design.md#SOL.0520
  - projects/forge/40-solution-design.md#SOL.1050
  - projects/forge/40-solution-design.md#SOL.1080
---

# How the rules are held

The rules of the forge are held in force by a small set of
mechanisms: text Claude reads, a hook that repeats the rules at every
prompt, and the permission rules of Claude Code. This page explains
them one by one: what each does, where it stops and why it is so. It
is written for the extender who changes the forge and for the
evaluator who judges it.

## What it is

The forge runs in Claude Code, Anthropic's agent for the command
line. Its slash commands, skills, agents and hooks are Claude Code's
mechanisms, and the forge is what they are told. The files that tell
them are listed in
[What the forge is made of](../extend/what-it-is-made-of.md).

A few words recur below:

- the principal: the person whose thinking is forged, with the final
  say on all content;
- a walkthrough: a list of items needing the principal's decision,
  worked one item per message, each proposition closed by the verdict
  line `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`;
- a subagent: an agent Claude launches for one job, which runs on its
  own and sees nothing of the conversation;
- a hook: a program Claude Code runs at a set moment, as the engine's
  settings configure it.

Every term of the forge has its line in the
[Glossary](../reference/glossary.md). The settings themselves, key by
key, are in [Configuration](../reference/configuration.md).

Most rules are held by text alone: Claude reads them and keeps them.
Some are repeated at every prompt to keep them in view. A few are
enforced by Claude Code's permission system, where its rules can
reach. None of these is a guarantee of behaviour. Each is judged by
what Claude does in use.

## How it works

### One core, the rest read when its moment comes

A small core of rules is always loaded, and the rest is read when its
moment comes, as
[The core and what is read on demand](the-core-and-what-is-read-on-demand.md)
explains.

### One mechanism in one place

Whatever the forge has a procedure for (a command, a skill, a script,
an agent) is used through its own definition whenever its situation
arises. It is never re-described or improvised. A command that needs
another's mechanism cites it by path and adds nothing of its own to
how it runs. A procedure stated in two places is a defect. A one-line
reminder at the point of action that names its owner is not a
restatement.

The principal's request in free words counts as the command. What he
asks for runs through its definition as if he had typed it.

### The rules repeated at every prompt

The engine's settings, `.claude/settings.json`, register one hook on
the submission of every prompt: `scripts/hook-walkthrough.py`. Claude
Code runs it at every prompt and adds what it prints to the context of
that turn. It prints:

- the walkthrough rule: one item per reply, the last verdict
  acknowledged, one item put forward, a proposition closed with the
  verdict line, then a stop; a question from the principal keeps the
  item open;
- the pointer to the full shape: when a walkthrough or an interview
  runs, Claude works by `.claude/skills/walkthrough/SKILL.md`;
- tools: where the forge has a script, Claude uses the script and not
  the raw tool; the scripts are found through their index,
  `.claude/reference/scripts.md`, read once in a conversation before
  anything else is done; git runs through the Bash tool alone, read
  directly and written through the forge's scripts;
- skills: where the forge has a skill for what is asked, Claude runs
  the skill at once and never does its work by hand;
- own commands: before running anything of its own that is not plain
  reading, Claude says what it does and why and waits for the
  principal's yes;
- consent: Claude writes, runs and changes nothing that was not agreed
  and approved, and a yes covers exactly what was asked;
- decisions: every question that asks the principal to decide is one
  proposition, with Claude's recommendation as what accept means,
  closed by the verdict line; a yes that carries a question is `q`.

The hook adds context. It does not enforce anything.

### Scripts found through one page

What a script is for is written once, in its own header. The index
`.claude/reference/scripts.md` is made from those headers by a script
and is never kept by hand. Its rendering for the reader is
[Scripts](../reference/scripts.md). The per-prompt hook tells Claude
to read the index where it is not in the conversation yet, before
anything else. Whether the page, once read, is acted on late in a long
conversation is judged by behaviour.

An isolated subagent is not reached by the hook. The reviewers and the
documentation agents have no tool that runs a script.

### What Claude Code enforces

Claude Code enforces what its permission rules can, as
`.claude/settings.json` configures them:

- two deny rules keep Claude from reading two sensitive paths,
  `~/.ssh` and `~/.aws`;
- a hook on both shell tools (Bash and PowerShell),
  `scripts/hook-git.py`, holds the line between reading git and
  writing it and keeps git to the Bash tool, as
  [Persistence in git](persistence-in-git.md) explains.

The protection is Claude Code's permission system. It is not a sandbox
of the operating system.

### What runs without asking

Two allow rules of the shared settings let the forge's own scripts run
without a prompt: `python scripts/*` in the Bash tool and in the
PowerShell tool. A release then runs through, and every other command
of the forge draws no prompt for a script the forge defines.

A third hook, `scripts/hook-scripts.py`, runs before every command of
either shell tool. It puts the command to the principal first where a
script given as `scripts/...`:

- lies outside the engine's `scripts/` folder;
- is not as the last commit has it, being new or changed.

Committed content has been seen. A new or changed script has not. The
price is known: a script being changed is asked at every run until it
is saved.

The folder Claude Code reads its skills, agents and settings from,
`.claude/`, holds text and settings alone. It holds no code and no
command run from a text. A skill or an agent brings no hooks, tools or
permissions beyond what the forge knows. A test of the engine says
when that is broken. The test is a tripwire for the review of a change
from outside, not a wall. A change from outside can rewrite the test
as well. An instruction written as prose is caught by reading alone.

### Commands that start only on the principal's word

A command that changes files the moment it runs, with no round and no
`write` in between, starts on the principal's word and never on
Claude's judgement. The principal invokes it by slash, or asks for it
in words and Claude invokes the skill itself. Its steps are never
replayed by hand.

A command that writes only at the end of a round on the principal's
word needs no such guard. The same holds for one that files the
immutable record of a run he asked for. The word is already in the
procedure.

The guard is conduct: the step-by-step method of
[The working methods](working-methods.md), and the wall on git. No
command carries the field of Claude Code that blocks the model from
invoking it (`disable-model-invocation`). Every skill can be invoked
by the model.

### Subagents read from disk

A subagent receives what was loaded when the conversation started:
`CLAUDE.md` as it was then read, the instance file, the assistant's
memory and the state of git. It may take that copy for the file on
disk. Every isolated subagent therefore reads its inputs from disk in
its own run. Files a subagent generates for the outside are scanned
mechanically before they are kept.

### One model

The whole forge runs on one model, the one the conversation runs on.
Every command, every state of the chain and every reviewer use it. The
exceptions are named by kind:

- the headless conversions behind `/publish`, which have no
  conversation model and take an explicit default of their own;
- the writer of a mirrored page of the documentation, a page that
  restates its inputs and leaves the model no room;
- the light check, which runs at every save.

### Behaviour never in the assistant's memory

Claude Code keeps a memory per directory, outside the repository.
Whatever it learns there about how the forge should work (a working
method, a rule of a command, a convention) is written into
`CLAUDE.md`, the commands or the templates and removed from the
memory. The memory keeps only what is personal to one principal.

### One door to explanation

The forge explains itself through one command, `/man`, with the alias
`/manual`. It is a reader with no text of its own. It reads the
definitions and the documentation in the run, answers in plain
sentences cited by path, and never answers from memory. How it is used
is in
[Look up a command, or ask how to do something](../use/look-up-a-command.md).
There is no second help command.

## Why

- One mechanism in one place: two copies of a procedure drift, and the
  copy without a rule silently loses it. A reminder that names its
  owner is what Claude reads when it acts, and the citation keeps it
  honest.
- Repetition at every prompt: text loaded once dissolves as the
  conversation grows.
- One page of scripts made from their headers: a list kept by hand
  goes stale. A tool named nowhere in what the model has read is
  almost never used. A file pointed at in words is opened only if the
  model decides to. The hook's pointer is therefore an order and not
  an offer.
- The permission system and not a sandbox: a sandbox of the operating
  system is unavailable on Windows, where enforcing it meant no shell
  at all.
- What runs without asking is what has been seen: an allowance on a
  folder trusts whatever lands in it, and Claude can write there. A
  skill slipped into a repository through a pull request runs on the
  next session (one run of Claude Code) of whoever pulls it.
- Asking, not refusing, a script not yet seen: changing a script is
  the forge's own daily work.
- No field that blocks the model from a command: the field did not
  make Claude wait for the principal's word. It made Claude mimic the
  command outside the skill, where the principal could not see it.
- Subagents read from disk: the copy of `CLAUDE.md` in a subagent's
  context may be older than the file.
- One model: the strongest model the forge runs on is then a decision,
  never an accident of a pinned model that has aged. Speed is bought
  with context, not with weaker models.
- Behaviour out of the memory: every instance of the forge then
  behaves the same, and a new user meets the same forge as the
  principal.
- One door to explanation: a second name for a question is one more
  thing to learn. The name `/man` follows the Unix manual. `/help` is
  a built-in of Claude Code.

## A worked example

The principal is deep in a long conversation over the project
`example-project` and types "save it".

1. The per-prompt hook prints its lines into that turn. The consent
   line and the skills line are in view, however long the conversation
   has grown.
2. The index of the scripts is already in the conversation, read at
   its start. Claude does not read it again.
3. Saving changes files the moment it runs. It starts only on the
   principal's word, and here the word is given. Claude invokes the
   save skill itself rather than replaying its steps.
4. The skill runs `python scripts/forge-save.py example-project`. The
   allow rule lets it run without a prompt. The scripts hook finds the
   script inside `scripts/` and as the last commit has it, and stays
   silent.
5. Had Claude edited that script earlier and not saved it, the
   scripts hook would have put the command to the principal first,
   naming the script as new or changed.
6. Had Claude typed `git commit` itself, the git hook would have
   refused it and named the door instead:
   `python scripts/forge-save.py <slug> -m "<message>" (/save)`.

## See also

- [The core and what is read on demand](the-core-and-what-is-read-on-demand.md):
  what is always loaded, what is read when its moment comes, and how
  the core is sorted into parts.
- [What the forge is made of](../extend/what-it-is-made-of.md): the
  files of the operating layer.
- [Scripts](../reference/scripts.md): the index of the scripts, made
  from their headers.
- [Persistence in git](persistence-in-git.md): the hook that holds the
  line between reading and writing git.
- [The working methods](working-methods.md): the step-by-step method
  the guard rests on.
- [Look up a command, or ask how to do something](../use/look-up-a-command.md):
  the manual, `/man`, as you use it.
- [Configuration](../reference/configuration.md): the settings,
  exactly.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
