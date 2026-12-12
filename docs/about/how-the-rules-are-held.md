---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 54b51c8a2febbcec
inputs:
  - CLAUDE.md#Prime directives
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Isolated reviewers
  - .claude/settings.json
  - scripts/hook-walkthrough.py
  - scripts/hook-git.py
  - scripts/hook-scripts.py
  - scripts/hook-shell.py
  - .claude/agents/renderer.md
  - .claude/agents/researcher.md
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
  - projects/forge/10-intent.md#POS.2220
  - projects/forge/40-solution-design.md#SOL.0030
  - projects/forge/40-solution-design.md#SOL.0110
  - projects/forge/40-solution-design.md#SOL.0520
  - projects/forge/40-solution-design.md#SOL.1050
  - projects/forge/40-solution-design.md#SOL.1080
  - projects/forge/40-solution-design.md#SOL.1090
---

# How the rules are held

The forge's rules are held in force by a small set of mechanisms,
each with its own job. Some are text that Claude reads. Some are
hooks and permission rules of Claude Code that act on what Claude
does. This page explains each mechanism, how it works and why it is
built that way. It is for the extender who changes the forge and for
the evaluator who wants to know how far its rules can be relied on.
The terms of the forge are each given in one line in the
[Glossary](../reference/glossary.md).

## What it is

The forge runs in Claude Code, Anthropic's agent for the command
line. Its slash commands, skills, agents and hooks are Claude Code's
mechanisms, and the forge is what they are told. A rule of the forge
is therefore held in one of two ways:

- by conduct: text Claude reads and follows, such as `CLAUDE.md`, a
  skill or a line a hook adds to the conversation;
- by what Claude Code lets Claude do: permission rules in the
  engine's settings, and hooks that answer a shell command before it
  runs.

The principal is the person whose thinking is being forged and who
has the final word on all content. Many of the mechanisms below exist
so that the principal's word is what starts a change, and so that he
is not asked about what the forge has already seen.

None of these mechanisms is offered as a guarantee. A hook that adds
text to the conversation is context, not enforcement. A hook that
judges a command answers what it can read. The protection as a whole
is Claude Code's permission system, not a sandbox of the operating
system.

## How it works

### One core, the rest read when its moment comes

`CLAUDE.md` is the core that is always loaded, and the rest of the
forge's text is read when its moment comes; how that split is made is
described in
[The core and what is read on demand](the-core-and-what-is-read-on-demand.md).

### One mechanism in one place

Whatever the forge has a procedure for (a command, a skill, a script,
an agent) is used through its own definition whenever its situation
arises. It is never described again elsewhere or improvised. A
command that needs another command's mechanism cites it by path. A
procedure stated in two places is a defect. The reason is that two
copies drift, and the copy without a rule silently loses it. A
one-line reminder at the point of action that names its owner is not
a second copy. The files the forge is made of are listed in
[What the forge is made of](../extend/what-it-is-made-of.md).

### A rule repeated at every prompt

A rule that must hold through a long conversation is not left to
`CLAUDE.md` alone. A hook configured in the engine's
`.claude/settings.json` runs `scripts/hook-walkthrough.py` at every
prompt the principal sends, and Claude Code adds what it prints to
the context of that turn. A walkthrough is the way a list of
decisions is worked with the principal, one item per message. The
hook prints:

- the walkthrough rule: one item per reply, each proposition closed
  with the verdict line `(a)ccept / (m)odify / (q)uestion / (r)eject /
  (p)ark`;
- a pointer to `.claude/skills/walkthrough/SKILL.md`, the full shape,
  for when a walkthrough or an interview runs;
- on tools: where the forge has a script, the script is used and not
  the raw tool; the scripts are found through their index,
  `.claude/reference/scripts.md`, read once in a conversation before
  anything else is done; git goes through the Bash tool alone, never
  PowerShell, read directly and written through the forge's scripts;
- on skills: where the forge has a skill for what is asked, the skill
  is run at once, never its work by hand;
- on Claude's own commands: what one does and why is said first, and
  Claude waits for the principal's yes;
- on consent: nothing is written, run or changed that was not agreed
  and approved;
- on decisions: every question that asks the principal to decide is
  one proposition with Claude's recommendation, closed with the
  verdict line.

The reason is that text loaded once dissolves as the conversation
grows. Whether these rules hold is judged by behaviour in use.

### The scripts found through one page

What a script is for is written once, in the script's own header. A
script gathers those headers into one page, the index of the scripts
([Scripts](../reference/scripts.md)), which nobody keeps by hand. The
per-prompt hook tells Claude to read that page before anything else
is done, where it is not in the conversation yet.

There are three reasons for this:

- a list kept by hand goes stale;
- a tool named nowhere in what the model has read is almost never
  used;
- a file pointed at in words is opened only if the model decides to
  open it.

So the hook's pointer is worded as an order, not as an offer.
Whether the page, once read, is still acted on late in a long
conversation is judged by behaviour.

An isolated subagent is not reached by the hook. A subagent is an
agent Claude launches for one job, in a run of its own that sees
nothing of the conversation.

### What Claude Code's permission rules enforce

Claude Code enforces what its permission rules can, as the engine's
`.claude/settings.json` configures them:

- two deny rules keep Claude from reading two sensitive paths,
  `~/.ssh` and `~/.aws`;
- a hook on both shell tools (Bash and PowerShell),
  `scripts/hook-git.py`, holds the line between reading git and
  writing it and keeps git to the Bash tool; how is described in
  [Persistence in git](persistence-in-git.md).

That hook lets a reading of git through, and puts to the principal
the few commands that finish a conflict. It refuses everything else,
naming the forge's script to use instead where one exists. The
protection is Claude Code's permission system, not a sandbox of the
operating system. The exact settings are listed in
[Configuration](../reference/configuration.md).

### Files through Claude Code's own tools, a shell for the scripts

Claude and every agent of the forge read a file with Read, Glob and
Grep, and write one with Write and Edit. A shell runs a script of the
forge, reads git or runs the tests. It never reads, searches or
writes a file in their place.

A further hook on both shell tools, `scripts/hook-shell.py`, holds
this for Claude's own shell. It gives one of three answers:

- it says nothing for a script of the forge, a call of git and the
  tests, and leaves them to the other two hooks and to Claude Code;
- it asks the principal for removing, moving and copying a file,
  which no tool of Claude Code does, and for code run from the
  engine's working folder;
- it refuses everything else, naming the tool or the script to use
  instead, or the principal, who may run a command of his own from
  the prompt.

It never answers allow. This is so that what the hooks of git and of
the scripts answer stands.

An agent the forge runs is given the tools its job needs and no
shell. The renderer reads with Read, Glob and Grep and writes with
Write. The research agent reads with Read, Glob and Grep and reaches
the web with its two web tools. This is so that the rule holds by
what an agent can do, not by what it is told.

The reasons for the rule are two:

- the limits of Claude Code's permission system (the folders Claude
  may read and the paths it may not) hold for its own tools and not
  for a shell;
- every command of a shell that is not a script of the forge puts a
  prompt to the principal.

### What runs without asking

What runs without asking is what has been seen. Two allow rules of
the shared settings, `Bash(python scripts/*)` and
`PowerShell(python scripts/*)`, let the forge's own scripts run
without a prompt. This is so that a release runs through, and every
other command of the forge draws no prompt for a script the forge
defines.

A third hook on both shell tools, `scripts/hook-scripts.py`, puts a
command to the principal first where its script:

- lies outside the engine's `scripts/` folder, or
- is not as the last commit has it, being new or changed.

The price is known: a script being changed is asked at every run
until it is saved.

The folder `.claude/`, which Claude Code reads its skills, agents
and settings from, holds text and settings alone:

- no code;
- no command run from a text;
- no hooks, tools or permissions brought by a skill or an agent
  beyond what the forge knows.

A test says when that is broken. It is a tripwire for the review of a
change from outside, not a wall. A change from outside can rewrite
the test as well, and an instruction written as prose is caught by
reading alone.

The reasons are two. An allowance on a folder trusts whatever lands
in it, and Claude can write there. A skill slipped into a repository
through a pull request runs on the next session of whoever pulls it
(a session is one run of Claude Code, from its start to its end).

### Commands that change files start on the principal's word

A command that changes files the moment it runs, with no round and no
`write` in between, starts on the principal's word and never on
Claude's judgement. The principal invokes it by slash, or asks in
words and Claude invokes the skill itself. Its steps are never
replayed by hand.

The guard is conduct: the step-by-step method (described in
[The working methods](working-methods.md)) and the wall on git. No
command carries the field of Claude Code that blocks the model from
invoking it. That field did not make Claude wait for the word. It
made Claude mimic the command outside the skill, where the principal
could not see it.

A command that writes only at the end of a round on the principal's
word needs no guard. The reason is that the word is already in its
procedure.

### Subagents read from disk

Every isolated subagent reads its inputs from disk in its own run.
The reason is that a subagent receives `CLAUDE.md` as the session
read it at its start, and may take that copy for the file on disk.
No instance fact (such as who the principal is) may reach what an
agent writes, and the generated files are scanned mechanically before
they are kept.

### One model

The whole forge runs on one model, the one the session runs on. This
is so that the strongest model the forge runs on is a decision, never
an accident of a pinned model that has aged. Speed is bought with
context, not with weaker models. The exceptions are three, by kind:

- the headless conversions behind `/publish`, because a headless run
  has no session model and needs a default of its own;
- the writer of a mirrored page of the documentation, because a page
  that restates its inputs leaves the model no room;
- the light check, which verifies bookkeeping and runs at every save.

### Behaviour lives in the engine, not in memory

The forge's behaviour never lives in the assistant's memory. Claude
Code keeps a memory per directory outside the repository. Whatever it
learns there about how the forge should work is written into
`CLAUDE.md`, the commands or the templates, and removed from memory.
This is so that every instance of the forge behaves the same and a
new user meets the same forge.

### One door to explain the forge

The forge explains itself through one command, `/man`. It is a
reader with no text of its own. It reads the definitions and the
documentation in the run and never answers from memory. How you use
it is described in
[Look up a command, or ask how to do something](../use/look-up-a-command.md).

There is no second help command. The reason is that a second name for
a question is one more thing to learn.

## Why

Each mechanism above carries its own reason, given with it. Two
reasons recur:

- text loaded once is not trusted to hold, so what must hold is
  repeated, or held by what Claude Code lets Claude do;
- what has been seen runs without asking, and what has not is put to
  the principal.

## A worked example

The principal asks Claude, in a long conversation, what a certain
script of the forge does. The script is called `<name>` here as a
placeholder.

1. With the prompt, the per-prompt hook adds its lines to the turn.
   The index of the scripts is not in the conversation yet, so Claude
   reads `.claude/reference/scripts.md` first.
2. Suppose Claude reaches for `cat scripts/<name>.py` in the Bash
   tool. The shell hook refuses it and names Read as the tool for a
   file.
3. Claude runs `python scripts/forge-scripts.py <name>`, which prints
   the whole header of one script. The allow rule lets it through
   without a prompt, since the script lies in `scripts/` as the last
   commit has it.
4. Had that script been changed and not yet saved, the scripts hook
   would have put the command to the principal first.
5. Had Claude run `git commit` directly, the git hook would have
   refused it and named the forge's script to use.

The three hooks on a shell command, as the settings configure them:

```
command for Bash or PowerShell
   |
   +-- hook-git.py     git: reading through, conflict steps asked,
   |                   other writes refused; any git in PowerShell refused
   +-- hook-scripts.py python scripts/...: asked if outside scripts/
   |                   or not as last committed
   +-- hook-shell.py   scripts, git, tests: nothing said;
                       remove, move, copy, working-folder code: asked;
                       anything else: refused, the tool to use named
```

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
