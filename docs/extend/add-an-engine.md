---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 0b4314552f40a482
inputs:
  - scripts/forge-engine.py
  - .claude/skills/research/SKILL.md
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/40-solution-design.md#SOL.0870
---

# Add an engine

An engine is a model of another family that Claude reaches through
that model's own command-line tool, and adding one means adding one
row to the engine table of `scripts/forge-engine.py`. This page is for
the extender who wants a second or third engine beside the one the
forge has, and it walks through the row, the pair of functions that
goes with it, and the order in which the new row is proved. What the
link to another engine is, and why it runs through a command-line
tool, is explained in [Another model family](../about/another-model-family.md).

## Before you start

Adding an engine is a change to the forge like any other.
[Make a change to the forge](how-a-change-is-made.md) says how a
change is proved, recorded and released, and the new row is recorded
and released in the same way as any change of the forge.

You need the engine's own command-line tool installed, on PATH, and
signed in. The login is yours, made once in the engine's own tool,
outside the forge. The forge carries no key, no account and no
configuration of who connects. How the tool is installed and signed in
belongs to the tool's own documentation. The forge asks only that the
tool is on PATH.

The tool must have a one-shot, non-interactive shape. That means it
can be started once with a prompt, with no input from a keyboard, and
return its answer as a JSON envelope (the structured block of output
the tool prints at the end of a run) within a time limit.

## The files

- `scripts/forge-engine.py`: the one script that runs a packet (the
  folder holding `packet.md`, the whole context of one run) on an
  engine and brings the answer back as a note. Its header lists the
  engine table, the flags and the exit codes. Its flags and exit codes
  are also listed on [Scripts](../reference/scripts.md).
- `ENGINES`: the engine table inside the script, one row per engine.
- `COMMANDS`: the table inside the script that pairs each row with
  two functions.

The forge has one row today, `antigravity`, whose tool is `agy`.
Every term of the forge used here is defined in one line in the
[Glossary](../reference/glossary.md).

## Steps

1. **Name the engine.** Choose the row's name. The forge names engines
   and tiers, never models or versions. This is so that a name always
   means the newest of its kind: the version is the tool's, resolved
   at the call. When a new version arrives, nothing in the forge
   changes, and everything that ran on that name runs on the new one.
   The name you choose is what `/research --deep --engine <name>`
   takes.

   You should now have one name for the engine, with no model or
   version in it.

2. **Add the row to `ENGINES`.** The row holds what the script's
   header lists for each engine:
   - the engine's command-line tool, in its one-shot, non-interactive
     shape;
   - the fields of its envelope that the script reads;
   - whether the model is in the envelope, or whether the model word
     given to the script is recorded instead;
   - a version floor, where a bug of the tool below some version is
     known. Below the floor the script refuses to run.

   Describe the row in the script's header too, in the shape the
   `antigravity` row has there.

   You should now see the new name among the choices the script
   accepts for its first argument.

3. **Add the pair to `COMMANDS`.** The pair is two functions:
   - one builds the engine's command line, so that the tool runs once,
     non-interactively, in the packet folder, with its JSON envelope
     asked for and the time limit passed where the tool has a flag for
     it. It passes the tool's own flag for approving every tool call
     when `--allow-all` is given, and the tool's sandbox flag when
     `--sandbox` is given, where the tool has one;
   - one reads the envelope. It reports success only when the status
     says success and the answer is not empty. It returns the answer,
     the model where the envelope carries it, and the usage.

   You should now see the new name in `COMMANDS` beside its row in
   `ENGINES`.

4. **Give the engine its profile.** For every run that is not a trial,
   the script writes a profile of the engine's own for that run, in the
   engine's own settings shape. The profile is a copy of your settings
   for the engine, with permissions added:
   - the web allowed;
   - the shell denied;
   - every write denied;
   - the reading of every entry of the engine root but `tmp/`, and of
     the run's `hold/` folder, denied.

   The script starts the engine with its home pointing at that profile.
   Your own settings are never touched. The price of the profile is one
   settings shape to know per engine. The settings path of the profile
   is written for the first engine, and moves into its row when a
   second engine comes. The reason it moves into the row is not
   recorded.

   You should now have a profile the script writes in the new engine's
   own settings shape, with these permissions in it.

## Prove it

No check of the forge verifies a row of the engine table. The row is
proved by running it, in this order.

1. **A trial of the engine alone.** Make a scratch packet under
   `tmp/research/` and run the script on it with the flag
   `--no-profile`. The engine then runs under your own settings, with
   no per-run profile. This is a trial and never a research.

   You should now see a note written at the place you gave, with the
   engine's name in its front-matter.

2. **A run with the profile.** Run the engine on a packet with every
   tool call approved and its sandbox on:

   ```
   python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --allow-all --sandbox
   ```

   Then check that the profile's deny rules hold: the shell is refused,
   nothing is written, and nothing outside `tmp/` is read, while the
   engine's own web tools work and your login is found.

   You should now see a note at the `--out` path, and the profile kept
   in the run folder as the run's record.

3. **A real research.** Run the research on a real question with the
   new engine beside the session model:

   ```
   /research --deep --engine <name> <topic>
   ```

   You should now see a note per card per engine in the research
   bundle, `<card>.<name>.md` among them.

The script stops with a reason, and writes no note, in these cases:

- the tool is not on PATH: "install the engine's CLI and log in once,
  outside the forge";
- the tool did not report a version, or its version is below the
  floor: "update it";
- the packet folder holds no `packet.md`;
- the note at `--out` already exists: "a note is immutable, choose
  another name";
- the run changed or added anything in the packet folder: nothing is
  filed, and the output is kept in `envelope.rejected.json`;
- the envelope cannot be read, its status is not success, or its
  answer is empty. Where tool calls were denied, the message names
  them and points to `--allow-all` with `--sandbox`.

## A worked example

An extender adds an engine named `<name>`, whose tool is on PATH and
signed in.

1. A row `<name>` goes into `ENGINES`, with the tool, the envelope
   fields the script reads, whether the model is in the envelope, and
   a floor if a bug is known. Its two functions go into `COMMANDS`
   under `<name>`.
2. A scratch packet under `tmp/research/` is run with `--no-profile`.
   A note comes back.
3. The same kind of packet is run with the profile:
   `python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --allow-all --sandbox`.
   The shell is refused and nothing outside `tmp/` is read, while the
   web works.
4. `/research --deep --engine <name> <topic>` runs on a real question,
   and the bundle holds a note of `<name>` for every card.
5. The change is recorded and released as any change of the forge.

## Record and release

The new row is recorded and released as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Another model family](../about/another-model-family.md): what the
  link to another engine is and why it is a command-line tool.
- [Scripts](../reference/scripts.md): the engine script, its flags and
  exit codes.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
