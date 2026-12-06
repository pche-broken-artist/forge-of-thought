---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 3bc61b7526689c70
inputs:
  - CLAUDE.md#Prime directives
  - CLAUDE.md#What this workspace is
  - CLAUDE.md#Isolated reviewers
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
  - projects/forge/40-solution-design.md#SOL.0030
  - projects/forge/40-solution-design.md#SOL.0110
  - projects/forge/40-solution-design.md#SOL.0520
  - projects/forge/40-solution-design.md#SOL.1050
---

# How the rules are held

The forge's rules are held in force by a small set of mechanisms,
each with its own job: text that is always loaded, text that is
repeated at every prompt, permission rules of Claude Code, a hook on
git, and the habits of conduct that rest on them. This page explains
those mechanisms, how they fit together and why each is shaped as it
is. It is for the extender who changes the forge and the evaluator
who wants to know how far its rules can be trusted.

## What it is

The forge runs in Claude Code, Anthropic's agent for the command
line. Its slash commands, skills, agents and hooks are the mechanisms
of Claude Code, and the forge is what they are told. A rule of the
forge is therefore held in one of a few ways:

- by text Claude reads (the always-loaded core, the definitions, the
  pages read on demand);
- by text repeated at every prompt (a hook that adds lines to each
  turn);
- by the permission system of Claude Code (deny rules and a second
  hook that answers before a shell command runs);
- by conduct (the working methods Claude follows with the
  principal, that is, the person whose thinking is being forged).

None of these guarantees behaviour on its own. A hook and a deny rule
narrow what Claude can do. Whether a rule repeated in text is acted
on is judged by behaviour in use.

The files these mechanisms live in are listed on
[What the forge is made of](../extend/what-it-is-made-of.md), and the
settings exactly as configured on
[Configuration](../reference/configuration.md). Every term of the
forge has one line in the [Glossary](../reference/glossary.md).

## How it works

### One core, the rest read when its moment comes

`CLAUDE.md` is loaded always and holds what must hold in every
message; everything else is read when its moment comes, as
[The core and what is read on demand](the-core-and-what-is-read-on-demand.md)
explains.

### One mechanism in one place

Whatever the forge has a procedure for (a command, a skill, a script,
an agent) is used through its own definition whenever its situation
arises. It is never re-described or improvised. A command that needs
another command's mechanism cites it by path. A procedure stated in
two places is a defect. A one-line reminder at the point of action
that names its owner is not a restatement. The citation keeps it
honest.

The principal's request in free words counts as the command. What he
asks for runs through its definition as if he had typed it.

### A rule repeated at every prompt

A rule that must hold through a long conversation is not trusted to
`CLAUDE.md` alone. A hook configured in the engine's
`.claude/settings.json` runs `scripts/hook-walkthrough.py` at every
prompt (the `UserPromptSubmit` hook of Claude Code). Claude Code adds
what the script prints to that turn. It prints:

- the one-item rule of the walkthrough (a list of items needing the
  principal's decision is worked one item per reply), with the
  verdict line `(a)ccept / (m)odify / (q)uestion / (r)eject / (p)ark`
  that closes every proposition;
- a pointer to `.claude/skills/walkthrough/SKILL.md`, the full shape
  of a walkthrough, for when a walkthrough or an interview runs;
- a line on tools: where the forge has a script, the script is used,
  never the raw tool, and the scripts are found through their index,
  `.claude/reference/scripts.md`, which Claude reads once in a
  conversation before anything else is done;
- a line on skills: where the forge has a skill for what is asked,
  Claude runs the skill at once, never its work by hand;
- a line on commands of Claude's own: before running anything that is
  not plain reading, Claude says what it does and why, and waits for
  the principal's yes;
- a line on consent: nothing is written, run or changed that was not
  agreed and approved;
- a line on decisions: every question that asks the principal to
  decide is one proposition with Claude's recommendation, closed with
  the verdict line.

The hook carries the sentence and the pointer. The page it points at
carries the listing.

### The index of the scripts

What a script is for is written once, in the header of the script
itself. From there it is gathered into one page,
[Scripts](../reference/scripts.md), that nobody keeps by hand. The
hook's line on tools tells Claude to read that page where it is not
in the conversation yet.

An isolated subagent (an agent Claude launches that sees nothing of
the conversation) is not reached by this hook.

### The permission rules of Claude Code

Claude Code enforces what its permission rules can, as the engine's
`.claude/settings.json` configures them:

- two deny rules keep Claude from reading two sensitive paths,
  `~/.ssh` and `~/.aws`;
- one deny rule keeps the PowerShell tool from git whole, so that the
  Bash tool is the one way Claude reaches git;
- a second hook, `scripts/hook-git.py`, runs before every Bash
  command (the `PreToolUse` hook of Claude Code).

That second hook holds the line between reading git and writing it.
It allows reading, puts the few commands that finish a conflict to
the principal, and denies every other write with the forge's script
to use instead, as [Persistence in git](persistence-in-git.md)
explains.

The protection is the permission system of Claude Code. It is not a
sandbox of the operating system.

### Commands that start on the principal's word

A command that changes files the moment it runs, with no round of
conversation and no `write` in between, starts on the principal's
word and never on Claude's judgement. The principal either invokes it
by slash, or asks in words and Claude invokes the skill itself. The
steps of the skill are never replayed by hand.

A command that writes only at the end of a round on the principal's
word, or files the immutable record of a run he asked for, needs no
such guard. The word is already in its procedure.

The guard is conduct: the step-by-step method of
[The working methods](working-methods.md), together with the hook on
git. No command carries the field of Claude Code that blocks the
model from invoking it (`disable-model-invocation`).

### Isolated subagents read from disk

A subagent receives what the session (one run of Claude Code from
start to end) loaded at its start: `CLAUDE.md` as the session read
it, the instance file, the assistant's memory and the state of git.
It receives nothing of the conversation. It may take that copy for
the file on disk. Every isolated subagent of the forge therefore
reads its inputs from disk in its own run. The files the agents
generate are scanned mechanically for the facts of one installation
before they are kept.

### One model

The whole forge runs on one model, the session model. The exceptions
are named by kind:

- the headless conversions behind `/publish`;
- the writer of a mirrored page of the documentation;
- the light check.

### Nothing in the assistant's memory

Claude Code keeps a memory per directory, outside the repository. The
forge's behaviour never lives there. Whatever Claude learns there
about how the forge should work (a working method, a rule of a
command, a convention) is written into `CLAUDE.md`, the commands or
the templates and removed from memory. Memory is left with what is
personal to one principal.

### One door to explanation

The forge explains itself through one command, `/man`, described on
[Look up a command, or ask how to do something](../use/look-up-a-command.md).
It is a reader with no text of its own. It reads the definitions and
the documentation in the run, never answers from memory, and cites
what it read by path. Where the forge has nothing on a question, the
answer says so. There is no second help command.

### The mechanisms in one picture

```mermaid
flowchart TD
    P[Principal's prompt] --> H1[hook-walkthrough.py<br/>adds the one-item rule,<br/>the pointers and the lines of conduct]
    H1 --> C[Claude]
    C -->|reads on demand| R[definitions, skills,<br/>.claude/reference/scripts.md]
    C -->|Bash command| H2[hook-git.py]
    H2 -->|reading git| A[allow]
    H2 -->|finishing a conflict| Q[ask the principal]
    H2 -->|any other write of git| D[deny, script named]
    C -->|git in PowerShell| D2[deny rule]
    C -->|read ~/.ssh or ~/.aws| D2
    C -->|launches| S[isolated subagent<br/>reads its inputs from disk,<br/>not reached by the per-prompt hook]
```

## Why

- **The repetition at every prompt.** Text loaded once dissolves as
  the conversation grows. A rule that must hold in a long
  conversation is therefore repeated with every prompt.
- **One mechanism in one place.** Two copies of a procedure drift.
  The copy without a rule silently loses it.
- **One page of scripts made from the scripts.** That Claude uses the
  forge's script where one exists holds only as far as Claude knows,
  when a job arises, that the script exists. A list kept by hand goes
  stale. A tool named nowhere in what the model has read is almost
  never used. A file pointed at in words is opened only if the model
  decides to. So the hook's pointer is worded as an order, not an
  offer. Whether the page, once read, is acted on late in a long
  conversation is judged by behaviour in use.
- **Commands guarded by conduct, not by the field.** The field that
  blocks the model from a command did not make Claude wait for the
  principal's word. It made Claude mimic the command outside the
  skill, where the principal could not see it.
- **A command that writes the moment it runs is guarded; one that
  writes at the end of a round is not.** The second already carries
  the principal's word in its procedure.
- **Reading from disk.** The copy of `CLAUDE.md` a subagent carries
  may be older than the file on disk.
- **One model.** The strongest model the forge runs on is then a
  decision, never an accident of a pinned model that has aged. Speed
  is bought with context, not with weaker models. A headless
  conversion has no session model, so it needs a default of its own.
  A mirrored page leaves the model no room, so it is written on a
  faster model. The light check verifies bookkeeping and runs at
  every save.
- **Nothing in memory.** Every instance of the forge then behaves the
  same, and a new user meets the same forge as the principal.
- **One door to explanation.** A second name for a question is one
  more thing to learn.

## A worked example

Deep in a long conversation on a project `example-project`, the
principal writes "commit what we have". At that prompt the
per-prompt hook adds its lines again, among them the line on skills
and the line on consent, however far back `CLAUDE.md` was loaded.
Claude invokes the `/save` skill rather than replaying its steps.

Suppose Claude instead sent `git commit -m "..."` through the Bash
tool. The git hook would deny it and name the forge's way instead:

```
python scripts/forge-save.py <slug> -m "<message>" (/save)
```

Had Claude tried the same through the PowerShell tool, the deny rule
in `.claude/settings.json` would refuse it. The git hook watches the
Bash tool alone. A reviewer launched in the same conversation sees
none of this: it reads its inputs from disk and is not reached by the
per-prompt hook.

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

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
