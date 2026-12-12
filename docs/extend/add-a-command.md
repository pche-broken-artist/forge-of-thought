---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: e2a71d8a2b7fb189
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
  - projects/forge/40-solution-design.md#SOL.1080
  - projects/forge/10-intent.md#POS.2140
---

# Add a command

A command of the forge is a skill: one Markdown file that Claude Code
(Anthropic's agent for the command line, which runs the forge) offers
as a slash command. This page is for the extender who wants to add a
new command. It shows which files the command needs, how a command
that writes waits for the principal's word, and how you prove the
addition before you release it. The principal is whoever's thinking
is being forged, the final authority on all content. The terms of the
forge used here are each given in one line in the
[Glossary](../reference/glossary.md).

## Before you start

A new command is a change of the forge like any other. It goes
through the chain described in
[Make a change to the forge](how-a-change-is-made.md).
The addition is recorded and released as any change of the forge.

Decide three things first:

- **Its name.** The name must not collide with a built-in command of
  Claude Code. The forge's first-run command is `/setup` and not
  `/init`, because Claude Code's own `/init` generates a CLAUDE.md
  and the collision would send a newcomer to the wrong action. The
  manual is `/man` and not `/help`, because `/help` is a built-in of
  Claude Code.
- **Whether it writes.** A command that writes, scaffolds, commits or
  regenerates changes files the moment it runs, with no round of
  conversation and no `write` in between. Such a command is guarded:
  it starts only on the principal's word. A command that writes only
  at the end of a round on the principal's word, or files the
  immutable record of a run he asked for, needs no guard. The reason
  is that the word is already in the procedure. A map or a roster
  (such as `/forge` or `/ledger`) stays Claude's to start.
- **Whether it needs a script.** A script the command needs lies in
  `scripts/` and is written as a script of the forge; see
  [Add a script](add-a-script.md).

## The files

- `.claude/skills/<name>/SKILL.md`: the command itself.
- Supporting files beside it, where the command dispatches over a
  roster. The definitions of `/forge`
  (`.claude/skills/forge/states/<state>.md`) and the genres of
  `/recipe` (`.claude/skills/recipe/genres/<genre>.md`) are such
  files: read by path, registered as nothing, carrying a description
  and no registration field.
- `.claude/reference/commands.md`: the table of commands, where the
  new command gets one row.
- `scripts/<script>`: only where the command needs a script.

## Steps

1. **Make the folder and the skill file.** Create
   `.claude/skills/<name>/SKILL.md`.

2. **Write the front-matter.** It carries a `description`, the
   command's purpose in a line. Where the command takes arguments, it
   also carries an `argument-hint`, and the hint is always quoted. A
   front-matter with CRLF line endings and an unquoted hint of two
   bracketed items fails to parse. Claude Code then shows the body's
   first line as the description. A command without arguments (such
   as `/end`) carries the `description` alone.

3. **Use no front-matter key beyond those the forge uses.** In
   particular, no command carries `disable-model-invocation`, the
   field of Claude Code that blocks the model from a command. Every
   skill stays model-invocable. Why the guard is conduct and not this
   field is explained in
   [How the rules are held](../about/how-the-rules-are-held.md).

4. **Write the body.** The body says what the command does. Every
   mechanism that belongs to another command, skill, script or agent
   is cited by its path, never restated. A one-line reminder at the
   point of action that names its owner is not a restatement. The
   smallest commands of the forge show the shape:
   - `.claude/skills/ledger/SKILL.md` runs one script, reads what it
     made and cites the procedure of `/forge` for the report.
   - `.claude/skills/end/SKILL.md` writes nothing, runs nothing but
     the status script, and only offers its remedies.

5. **Guard a command that writes by conduct.** A guarded command
   starts only on the principal's word. He types it by slash, or he
   asks in words and Claude invokes the skill through Claude Code's
   Skill tool (the tool by which Claude starts a skill). Its steps are
   never replayed by hand from its definition. The guard is conduct:
   the step-by-step method of the forge and the wall on git. Nothing
   in the skill file itself blocks Claude.

6. **Keep the skill as text.** The folder `.claude/` holds Markdown
   and settings alone. A skill carries no code and runs no command
   from its text (the `` !` `` form of a skill is not used). A script
   the command needs lies in `scripts/`, never in the skill's folder.

7. **Add the row to the table of commands.** In
   `.claude/reference/commands.md`, add one row: the command with its
   arguments, and its purpose in a line. A row of the table has this
   shape:

   ```
   | `/ledger [slug]` | state report from the ledger |
   ```

   The ledger is the forge's single source of truth for the state of
   a project, built from the documents by a script. The commands
   that exist today are listed in [Commands](../reference/commands.md).

## Prove it

Run the engine's tests. One of them holds the folder `.claude/` to
text and settings. It says when a skill carries code, runs a command
from its text or uses a front-matter key the forge does not use.

```
/test
```

Run the `engine` check. It verifies, among other things, that the
table of commands and the skills in `.claude/skills/*/SKILL.md` agree
(the reviewers' contracts excepted).

```
/check engine
```

Run the `single-source-of-truth` check. It reads the whole operating
layer and reports as a finding (a reviewer's result) every rule,
procedure or file shape that the new skill restates from its owner.
It is expensive by design.

```
/check single-source-of-truth
```

## Record and release

The new command is recorded and released as any change of the forge,
through the chain described in
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

A new read-only command `/<name>` reports something about one
project, or about every project when none is given.

The file `.claude/skills/<name>/SKILL.md`:

```
---
description: <what the command does, in a line>
argument-hint: "[project-slug]"
---

<What the command does for the principal, in its own steps.
Every mechanism of another is cited by its path, such as
`python scripts/<script>.py <slug>` or `.claude/skills/<owner>/SKILL.md`.>
```

The row added to `.claude/reference/commands.md`:

```
| `/<name> [slug]` | <its purpose in a line> |
```

The command only reports, like `/ledger`, so Claude may start it.
Had it written, scaffolded, committed or regenerated, it would start
only on the principal's word. Its file would look the same: no field
in the front-matter marks the guard.

Then `/test`, `/check engine` and `/check single-source-of-truth`
are run, and the change is recorded and released.

## See also

- [Make a change to the forge](how-a-change-is-made.md): the chain
  the change goes through.
- [Add a script](add-a-script.md): the script a command needs,
  written as a script of the forge.
- [How the rules are held](../about/how-the-rules-are-held.md): why
  the guard is conduct and not a field that blocks the model.
- [Commands](../reference/commands.md): the commands that exist
  today.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
