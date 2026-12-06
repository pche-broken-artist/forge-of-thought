---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 4c09d77096b4c2d5
inputs:
  - scripts/forge-engine.py
  - .claude/skills/research/SKILL.md
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/40-solution-design.md#SOL.0870
---

# Add an engine

An engine is a model of another family that the forge reaches
through that model's own command-line tool, and adding one means
adding one row to the engine table of `scripts/forge-engine.py`.
This page is for the extender who wants a deep research to run on an
engine the table does not have yet. It shows which files change,
what the row holds, and how the row is proved before it is recorded.
What the link to another engine is, and why it runs over a
command-line tool, is explained in
[Another model family](../about/another-model-family.md).

## Before you start

An engine is added like any other change of the forge. How a change
is proved, recorded and released is described in
[Make a change to the forge](how-a-change-is-made.md). The new row
is recorded and released as any change of the forge.

You need the engine's own command-line tool on PATH, with your login
made once in that tool. The forge carries no key, no account and no
configuration of who connects: the login is yours, made outside the
forge. How the tool is installed and signed in is described in the
tool's own documentation; the forge asks only that the tool is on
PATH.

The forge names engines and tiers, never models or versions. A name
in the table therefore always means the newest of its kind. The
version is the tool's, resolved at the call. When a new version of
the tool arrives, nothing in the forge changes, and everything that
ran on that name runs on the new one.

## The files

- `scripts/forge-engine.py`: the one file that changes. It holds two
  tables:
  - `ENGINES`, one row per engine.
  - `COMMANDS`, one pair of functions per engine.
- The script's header (its help text at the top of the file): it
  lists every engine, one row each, with its command line and the
  fields of its envelope. A new engine gets its entry there too.

The table has one row today, `antigravity`, whose tool is `agy`.

## Steps

1. **Choose the name.** The row's name is the name of the engine,
   never of a model or a version. It is the word that
   `/research --deep --engine <name>` takes.

2. **Add the row to `ENGINES`.** The row names the engine's tool and
   what the script needs to know about it:
   - the tool, as it is found on PATH;
   - a version floor, where a bug of the tool below some version is
     known. The script refuses a tool below the floor.
   - the tool's flag that approves every tool call, where it has one;
   - the tool's sandbox flag, where it has one.

3. **Add the pair to `COMMANDS`.** The pair is two functions:
   - one that builds the engine's command line;
   - one that reads the engine's envelope (the JSON answer the tool
     prints at the end of a run).

   The command line is the tool's one-shot, non-interactive shape. It
   carries:
   - the prompt;
   - the packet folder, added as the engine's workspace (a packet is
     the folder holding `packet.md`, the whole context of one run);
   - the request for a JSON envelope;
   - a time limit;
   - where the tool has them: the model, the effort, a schema for the
     answer, the sandbox and the flag that approves every tool call.

   The reading function takes from the envelope:
   - a status that says success;
   - a non-empty response;
   - the usage;
   - the model, where the envelope carries it. Where it does not, the
     note records the word given with `--model`, else "engine
     default".

   A run whose status is not success, or whose response is empty, is
   a failure, even when the tool exits with 0.

4. **Give the engine its profile.** For every run the script writes a
   profile of the engine's own (a settings file in the engine's own
   shape, a copy of your settings with permission rules added). The
   profile allows the web. It denies the forge's tree, the shell and
   every write. Your own settings are not touched. The settings path
   of the profile is written for the first engine. When a second
   engine comes, that path moves into the rows, so that each row
   carries the path of its own engine. Knowing one settings shape per
   engine is the price of the profile.

5. **Write the header entry.** Add the engine to the list of engines
   in the script's header, in the shape the existing row has there:
   the command line, the fields of the envelope, and whether the
   model is in it.

## Prove it

No check verifies a row of the table. The row is proved by running
it, in three steps.

1. **A trial of the engine alone.** Make a scratch packet under
   `tmp/research/`: a folder with a `packet.md` holding a short
   question. Run the engine without the profile, under your own
   settings:

   ```
   python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --no-profile
   ```

   A run with `--no-profile` is a trial, never a research. You should
   now see the note written at the path given with `--out`, and the
   envelope saved as `envelope.json` beside the packet.

2. **A run with the profile.** Run the same packet the way a research
   runs it:

   ```
   python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --allow-all --sandbox
   ```

   A note is never overwritten, so a second run takes a new `--out`
   path or a new run folder. Check that the profile's deny rules
   hold: a read of the forge's tree, a shell command and a write must
   be refused, while the engine's web tools still work. You should now
   see the note written, the packet folder unchanged, and the profile
   kept in the run folder as the record of the run.

3. **A real research.** Run the engine on a real question:

   ```
   /research --deep --engine <name> <topic>
   ```

   You should now see the engine's note of each card filed in the
   research bundle beside the session model's note.

The script exits with 0 when the note is written. It exits with 1 on
a refusal and gives the reason, for example:

- the tool is not found on PATH;
- the tool did not report a version, or reports one below the floor;
- the packet has no `packet.md`;
- the run changed or added anything in the packet folder (nothing is
  then filed, because read-only is verified, never trusted);
- the envelope cannot be read, or the answer is empty;
- the file named by `--out` exists already, because a note is
  immutable.

An exit of the engine's own that is not 0 is reported with what the
tool printed.

## Record and release

The new row is recorded and released as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes. The
engine script, its flags and its exit codes are listed in
[Scripts](../reference/scripts.md).

## A worked example

You want an engine called `<name>` beside the session model.

1. You install its command-line tool from its own documentation and
   sign in once in that tool.
2. In `scripts/forge-engine.py` you add the row `<name>` to
   `ENGINES`, with the tool, its floor if a bug is known, and its
   flags for approving every call and for the sandbox. You add the
   pair `<name>` to `COMMANDS`: one function building the one-shot
   command line, one reading the envelope's status, response and
   usage. Since `<name>` is the second engine, the settings path of
   the profile moves out of the script's body into each row. You add
   `<name>` to the engines of the header.
3. You make `tmp/research/<run>/<card>/packet.md` with a short
   question and run the trial with `--no-profile`. The note comes
   back.
4. You run the same packet with `--allow-all --sandbox` into a new
   `--out` path, and see that the profile's deny rules hold.
5. You run `/research --deep --engine <name> <topic>` on a real
   question. Each card now has a note from `<name>` beside the
   session model's.
6. You record and release the change.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Another model family](../about/another-model-family.md): what the
  link to another engine is and why it is a command-line tool.
- [Scripts](../reference/scripts.md): the engine script, its flags
  and exit codes.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
