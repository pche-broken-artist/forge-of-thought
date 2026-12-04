---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 6ba12b2ea7b36978
inputs:
  - .claude/reference/commands.md
  - .claude/skills/ledger/SKILL.md
  - .claude/skills/end/SKILL.md
  - .claude/agents/check-engine.md
  - .claude/agents/check-single-source-of-truth.md
  - projects/forge/10-intent.md#POS.1090
  - projects/forge/10-intent.md#POS.1070
  - projects/forge/10-intent.md#POS.1050
  - projects/forge/10-intent.md#POS.1190
  - projects/forge/40-solution-design.md#SOL.0100
  - projects/forge/40-solution-design.md#SOL.0110
---

# Add a command

A command of the forge is a skill: one file,
`.claude/skills/<name>/SKILL.md`, that the person types as
`/<name>`. This page is for the extender who adds a new command to
the engine. It shows the files the command needs, how its definition
is written, and how a command that writes is kept waiting for the
principal's word. The principal is the person whose thinking is
forged and who has the final say over it.

## Before you start

A new command is a change of the forge like any other. It goes
through the chain described in
[Make a change to the forge](how-a-change-is-made.md). The addition
is recorded and released as any change of the forge.

Decide two things first.

- **The name.** Choose a name that does not collide with a built-in
  command of Claude Code. The forge's first-run command is `/setup`
  and not `/init`, because Claude Code's built-in `/init` generates a
  CLAUDE.md. The forge's manual is `/man` because `/help` is a
  built-in of Claude Code.
- **Whether the command is guarded.** A command is guarded when it
  writes, scaffolds, commits or regenerates: it changes files the
  moment it runs, with no round of conversation and no `write` in
  between. A command that writes only at the end of a round on the
  principal's word does not need the guard. A command that files the
  immutable record of a run the principal asked for does not need it
  either. Maps and rosters, such as `/forge`, `/ledger` and a bare
  `/check`, stay for Claude to start on its own, since Claude is
  meant to propose them.

## The files

- `.claude/skills/<name>/SKILL.md`: the definition of the command.
  It holds a front-matter and a body.
- Supporting files beside it, only where the command dispatches over
  a roster. The definitions of `/forge`
  (`.claude/skills/forge/states/<state>.md`) and the genres of
  `/recipe` (`.claude/skills/recipe/genres/<genre>.md`) are such
  files. They are read by path and registered as nothing. Each
  carries a description and no registration field.
- `.claude/reference/commands.md`: the table of commands. It gets
  one row for the new command.

## Steps

1. **Write the front-matter.** It carries a `description`: what the
   command does, in one line. Where the command takes arguments, it
   also carries an `argument-hint`, always in double quotes. A
   command without arguments, such as `/end`, carries no hint.

   You should now see a front-matter of two fields, or of one for a
   command without arguments. If the command later shows the first
   line of its body as its description, the hint is not quoted: a
   front-matter with CRLF line endings and an unquoted hint of two
   bracketed items fails to parse.

2. **Write the body.** The body says what the command does for the
   person, in order. Every mechanism that belongs to another file (a
   script, another command, an agent, a procedure) is cited there by
   its path and never described again. The `/ledger` command is the
   smallest model: it runs one script and points to step 3 of
   `.claude/skills/forge/SKILL.md` for how the report is given,
   adding nothing of its own to how that report runs.

   You should now see a body that holds only the command's own job,
   and a path wherever another file's job is meant.

3. **Leave the guard to conduct.** Add no field of the harness (the
   Claude Code program that loads and runs the skills) that blocks
   Claude from invoking the skill. Every skill of the forge stays
   invocable by Claude. A guarded command starts only on the
   principal's word. The principal types the slash command, or asks
   in words, and Claude then invokes the skill through the harness's
   Skill tool. Claude never replays the steps of the definition by
   hand. What holds Claude to this is conduct: the step-by-step
   method, under which each action needing consent runs on the
   principal's word, and the wall on git, under which git is written
   only through the scripts in `scripts/`. Why the guard is conduct
   and not a field of the harness is explained in
   [How the rules are held](../about/how-the-rules-are-held.md).

   You should now see no blocking field in the front-matter.

4. **Add the row.** Add one row to the table in
   `.claude/reference/commands.md`: the command with its arguments,
   and its purpose in a line. An existing row shows the shape:

   ```
   | `/ledger [slug]` | state report from the ledger |
   ```

   You should now see the new command in the table, in the same
   shape as its neighbours. The commands that exist today are listed
   in [Commands](../reference/commands.md).

## Prove it

Run the check that compares the table of commands with the skills on
disk:

```
/check engine
```

It reports a command that has a row and no skill, or a skill that has
no row. Where it does, add the missing one or correct the name so
that both agree.

Then run the check that looks for restatements across the operating
layer:

```
/check single-source-of-truth
```

It reports any procedure, rule or file shape that your body repeats
from another file instead of citing it. A restatement is a finding
(a result a reviewer reports). The fix is a citation of the owner by
path and the deletion of the copy. This check reads the whole
operating layer and is expensive by design. It runs on the
principal's word.

## Record and release

The new skill and its row are recorded and released as any change of
the forge, through the chain in
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

A new read-only report command, `/<name>`, that takes a project slug.

The file `.claude/skills/<name>/SKILL.md`:

```
---
description: <what the command reports, in one line>
argument-hint: "[project-slug]"
---

<What the command does for project $0, in order. Each script or
procedure of another file named by its path, never described.>

<What it writes: nothing, or the one file a cited script writes.>
```

The row in `.claude/reference/commands.md`:

```
| `/<name> [slug]` | <its purpose in a line> |
```

The command writes nothing, so it is not guarded and Claude may
start it. Had it changed files the moment it runs, the files would
look the same: the difference lies only in when Claude invokes it,
which is on the principal's word.

Then run `/check engine` and `/check single-source-of-truth`, and
record and release the change.

## See also

- [Make a change to the forge](how-a-change-is-made.md): the chain
  the change goes through.
- [How the rules are held](../about/how-the-rules-are-held.md): why
  the guard is conduct and not a field of the harness.
- [Commands](../reference/commands.md): the commands that exist
  today.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
