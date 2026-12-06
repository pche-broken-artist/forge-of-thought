---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 3fbafa0aee9a0e7d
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
(Anthropic's agent for the command line, the program the forge runs
in) offers as a slash command. This page is for the extender who
adds a new command to the engine. It says which files you write,
how a command that writes is made to wait for the principal's word,
and how you prove the addition. The principal is the person whose
thinking is being forged and who has the final word on everything.

## Before you start

A new command is a change of the forge like any other, and it goes
through the chain described in
[Make a change to the forge](how-a-change-is-made.md).
The addition is recorded and released as any change of the forge.

Choose the name first. A command is named so that it does not
collide with a built-in command of Claude Code. Two commands of the
forge show the rule:

- `/setup` is not called `/init`, because Claude Code has a built-in
  `/init` that generates a CLAUDE.md.
- `/man` is not called `/help`, because `/help` is a built-in of
  Claude Code.

Every term of the forge used below has its line in the
[Glossary](../reference/glossary.md).

## The files

- `.claude/skills/<name>/SKILL.md`: the command itself.
- Supporting files beside it, in the same folder, where the command
  dispatches over a roster. `/forge` keeps its definitions in
  `.claude/skills/forge/states/<state>.md`, and `/recipe` keeps its
  genres in `.claude/skills/recipe/genres/<genre>.md`. A supporting
  file is read by path and registered as nothing. It carries a
  description and no registration field.
- A row in the table of commands, `.claude/reference/commands.md`.
- A script in `scripts/`, where the command needs one. How such a
  script is written is described in [Add a script](add-a-script.md).

A skill is text. The folder `.claude/` (where Claude Code reads the
skills, the agents and the settings) holds Markdown and settings
alone:

- no code;
- no command run from the text of a skill;
- no front-matter key beyond those the forge uses.

A test of the engine says when that is broken.

The two smallest commands are good models to read before you write:

- `.claude/skills/ledger/SKILL.md`: `/ledger`, which reports the
  state of a project from its ledger (the state report a script
  builds from the project's documents);
- `.claude/skills/end/SKILL.md`: `/end`, which ends a session by
  saying what lives only in the conversation and what is unsaved.

## Steps

1. Make the folder `.claude/skills/<name>/` and the file `SKILL.md`
   in it.
2. Write the front-matter. It carries a `description`, the line
   shown for the command, and an `argument-hint` where the command
   takes arguments. The `argument-hint` is always quoted. Unquoted,
   a hint of two bracketed items in a file with CRLF line ends fails
   to parse, and Claude Code then shows the first line of the body
   as the description.
3. Write the body. It says what the command does, and nothing more.
   Wherever the command needs a mechanism that another command,
   skill, script or agent owns, the body cites that owner by path
   and adds nothing of its own to how it runs. A restatement (the
   same steps, rules or shape written in a second place, whatever
   the wording) is a defect. A one-line reminder at the point of
   action that names its owner is not one. The `ledger` skill shows
   the pattern: it names the report procedure of `/forge` by its
   path instead of repeating it.
4. Decide whether the command is guarded. A command is guarded when
   it writes, scaffolds, commits or regenerates: it changes files
   the moment it runs, with no round and no `write` in between.
   - A guarded command starts only on the principal's word, never on
     Claude's judgement. The principal types it as a slash command,
     or asks for it in words and Claude invokes the skill itself
     through Claude Code's Skill tool. Its steps are never replayed
     by hand from its definition.
   - A command that writes only at the end of a round on the
     principal's word, or files the immutable record of a run he
     asked for, needs no guard: the word is already in its
     procedure.
   - A map or a roster stays Claude's to start, since Claude is meant
     to propose it.
5. Add no field that blocks the model from the command. No command
   of the forge carries `disable-model-invocation`: every skill is
   model-invocable, and the descriptions of all commands stay in the
   context that is always loaded. The guard is conduct instead:
   - the step-by-step method, under which an action that needs the
     principal's consent arrives as one step and runs on his word;
   - the wall on git, a hook that denies every write of git outside
     the scripts in `scripts/`.

   Why the guard is conduct and not a field is explained in
   [How the rules are held](../about/how-the-rules-are-held.md).
6. Add the command's row to the table of commands in
   `.claude/reference/commands.md`: the command with its arguments,
   and its purpose in a line. The row of `/ledger` is the model of
   the shape:

   ```
   | `/ledger [slug]` | state report from the ledger |
   ```

   The commands that exist today are listed in
   [Commands](../reference/commands.md).

## Prove it

Run the tests of the engine:

```
/test
```

Among them one test holds the folder `.claude/` to text and
settings: no code, no command run from the text of a skill, no
front-matter key beyond those the forge uses.

Run the check of the engine:

```
/check engine
```

It verifies, among the rest, that the table of commands and the
skills in `.claude/skills/*/SKILL.md` agree.

Run the check of one owner per rule:

```
/check single-source-of-truth
```

It reads the whole operating layer and reports as a finding any
procedure, rule set or file shape that your new skill restates
instead of citing its owner. It is long by design and runs on the
principal's word.

## Record and release

The new command is recorded and released as any change of the
forge, as described in
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

A new command `/<name>` takes an optional project slug and only
reports, so it needs no guard. Its file is
`.claude/skills/<name>/SKILL.md`:

```
---
description: <what the command does, in one line>
argument-hint: "[project-slug]"
---

<What the command does, in plain steps. Every mechanism another
command, skill, script or agent owns is cited by its path, never
restated.>
```

Its row in `.claude/reference/commands.md`:

```
| `/<name> [slug]` | <its purpose in a line> |
```

Then `/test`, `/check engine` and, on the principal's word,
`/check single-source-of-truth`, as under "Prove it".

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

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
