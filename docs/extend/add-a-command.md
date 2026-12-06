---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: b544f5039d993860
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
`.claude/skills/<name>/SKILL.md`, that you invoke by slash in Claude
Code (Anthropic's agent for the command line, in which the forge
runs). This page is for the extender who adds a new command. It
covers the file, the row in the table of commands, the name, and
how a command that writes waits for the word of the principal (the
person whose thinking is forged, and the final authority on all
content).

## Before you start

A new command is a change to the forge. It goes through the chain
described in [Make a change to the forge](how-a-change-is-made.md).
The addition is recorded and released as any change of the forge.

The commands that exist today are listed in
[Commands](../reference/commands.md). Terms of the forge you meet
below are each defined in one line in the
[Glossary](../reference/glossary.md).

## The files

- `.claude/skills/<name>/SKILL.md`: the command itself. "Command" is
  the word for what you invoke by slash; "skill" is the word for the
  shape of the file.
- Supporting files beside it, only where the command dispatches over
  a roster. The state files of `/forge` and the genre files of
  `/recipe` are such files
  (`.claude/skills/forge/states/<state>.md`,
  `.claude/skills/recipe/genres/<genre>.md`).
- `.claude/reference/commands.md`: the table of commands, where the
  new command gets one row.

## Steps

1. **Choose the name.** Pick a name that does not collide with a
   built-in command of Claude Code. Because a collision sends a
   newcomer to the wrong action, the forge avoids it. The first-run
   command is named `/setup` and not `/init`, since Claude Code's
   built-in `/init` generates a CLAUDE.md. The manual is named `/man`,
   since `/help` is a built-in of Claude Code.

   You should now have a name that no built-in of Claude Code uses.

2. **Write the front-matter.** Create
   `.claude/skills/<name>/SKILL.md` and open it with a front-matter
   that carries:

   - `description`: what the command does, in one line.
   - `argument-hint`: the arguments, always in quotes.

   A command that takes no argument may carry the description alone,
   as the `end` skill does. Quote every `argument-hint`. A front-matter
   with CRLF line endings and an unquoted hint of two bracketed items
   fails to parse. Claude Code then shows the first line of the body
   as the description.

   You should now see your description, not a line of the body, where
   Claude Code shows the command.

3. **Write the body.** The body says what the command does.

   - Every mechanism that belongs to another command, script or agent
     is cited by its path, never described again. The command adds
     nothing of its own to how that mechanism runs.
   - A one-line reminder at the point of action that names its owner
     is allowed. Repeated steps, rules or a repeated shape are not.

   The smallest models are two existing skills. The `ledger` skill
   makes the ledger (the state report of a project, built by a script
   from its documents) and then points to the one procedure of the
   `/forge` skill for the report, adding nothing to it. The `end`
   skill is a short numbered list of steps, each citing the
   mechanism it uses.

   You should now have a body in which every borrowed procedure is a
   path.

4. **Decide whether the command is guarded.** No command of the forge
   carries a field that blocks Claude from invoking it. Every skill
   can be invoked by Claude. What decides how your command starts is
   what it does:

   - A command that changes files the moment it runs (it writes,
     scaffolds, commits or regenerates, with no round and no `write`
     in between) is guarded. It starts only on the principal's word.
     The principal invokes it by slash, or asks in words and Claude
     invokes the skill through Claude Code's Skill tool. Its steps
     are never replayed by hand from the definition.
   - A command that writes only at the end of a round (a working
     conversation written once, at its end) on the principal's word
     needs no guard, because the word is already in its procedure.
     The same holds for a command that files the immutable record of
     a run the principal asked for.
   - A map or a roster stays Claude's to start, since Claude is meant
     to propose it.

   The guard is conduct: the step-by-step method, in which each
   action needing consent arrives as one step and runs on the
   principal's word, and the wall on git, which keeps every write of
   git to the scripts in `scripts/`. Why the guard is conduct and not
   a field is explained in
   [How the rules are held](../about/how-the-rules-are-held.md).

   You should now know which of the three kinds your command is.

5. **Add supporting files, if the command dispatches.** Each one is
   read by its path from the skill, is registered as nothing, and
   carries a description and no registration field.

   You should now see the supporting files beside `SKILL.md` and none
   of them listed as a command of its own.

6. **Add the row.** Add one row to the table in
   `.claude/reference/commands.md`: the command with its arguments,
   then its purpose in a line. A row has this shape:

   | Command | Purpose |
   |---|---|
   | `/ledger [slug]` | state report from the ledger |

   You should now see the command in the table, with the same
   arguments as its `argument-hint`.

## Prove it

Run the check of the engine:

```
/check engine
```

It verifies, among other things, that the table of commands and the
skills in `.claude/skills/*/SKILL.md` agree. The skills that are the
contracts of the reviewers are excepted.

Then run the check for restatements:

```
/check single-source-of-truth
```

It reads the whole operating layer of the engine and reports as a
finding every rule, procedure or file shape written in two places.
Its fix is a reference to the owner and the deletion of the copy. It
also reports a skill that does directly what a script, command or
agent exists for. This check is expensive by design and runs on the
principal's word.

## Record and release

The new skill and its row are recorded and released as any change
of the forge, through the chain in
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

A command `/<name>` that reports on one project and writes nothing.

The file `.claude/skills/<name>/SKILL.md`:

```
---
description: <what the command does, in one line>
argument-hint: "[slug]"
---

<What the command does for project $0, in a few sentences. Each
mechanism it uses is named by its path, such as `<path of the
owning skill or script>`, and is not described again.>
```

The row in `.claude/reference/commands.md`:

```
| `/<name> [slug]` | <its purpose in a line> |
```

The command changes no file, so it needs no guard. Had it written a
file the moment it ran, it would start only on the principal's word.

Then `/check engine` confirms the skill and the row agree, and
`/check single-source-of-truth`, run on the principal's word, confirms
the body restates nothing another file owns.

## See also

- [Make a change to the forge](how-a-change-is-made.md): the chain
  the change goes through.
- [How the rules are held](../about/how-the-rules-are-held.md): why
  the guard is conduct and not a field that blocks the model.
- [Commands](../reference/commands.md): the commands that exist
  today.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
