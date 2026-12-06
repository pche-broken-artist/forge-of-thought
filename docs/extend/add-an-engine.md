---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: dc1783441d8d03dc
inputs:
  - scripts/forge-engine.py
  - .claude/skills/research/SKILL.md
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/40-solution-design.md#SOL.0870
---

# Add an engine

An engine is a model of another family that Claude can send a piece
of work to through that model's own command-line tool. In the forge
an engine is one row of the engine table of `scripts/forge-engine.py`
and one pair of functions beside it. This page is for the extender
who wants to add a new engine. It covers what goes into the row and
the pair, and how to prove that the new engine works before a
research rests on it. What the link to another engine is and why it
is a command-line tool is explained in
[Another model family](../about/another-model-family.md).

## Before you start

Adding an engine is a change to the forge's engine. It is proved,
recorded and released like any other change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

You need the engine's command-line tool installed, on PATH, and
signed in with your own login. How the tool is installed and signed
in is covered by the tool's own documentation, not by the forge. The
forge only asks that the tool is on PATH. The forge carries no key,
no account and no configuration of who connects. The login is made
once, outside the forge, in the engine's own tool.

The forge names engines and tiers, never models or versions. Because
of this, a name always means the newest of its kind. The version is
the tool's, resolved when the tool is called. When a new version
arrives nothing in the forge changes, and everything that ran on
that name runs on the new version.

## The files

- `scripts/forge-engine.py`: the one script that runs a packet on an
  engine and brings the answer back as a note. A packet is a folder
  holding `packet.md`, the whole context of one run (see the
  [Glossary](../reference/glossary.md)). Everything you add lives in
  this script:
  - `ENGINES`: the engine table, one row per engine;
  - `COMMANDS`: the pair of functions for each row;
  - the header's ENGINES section, which lists each row with its
    command line and its envelope;
  - the part that writes the per-run profile.

The header of the script is its full description: what it does, the
version floor, the profile, the flags and the exit codes. Its
entries are listed in [Scripts](../reference/scripts.md).

## Steps

1. **Add the row to `ENGINES`.** The row's name is the engine's name
   in the forge. It is the name that `/research --deep --engine
   <name>` takes, and the script accepts as its engine any name of
   the table. The row holds:
   - the engine's command-line tool, called in its one-shot,
     non-interactive shape;
   - how the tool reports its version;
   - the tool's flag that approves every tool call, which the
     script's `--allow-all` passes;
   - the tool's sandbox flag, where it has one, which the script's
     `--sandbox` passes;
   - a version floor, where a bug of the tool is known.

   The one row the table has today is `antigravity`, with the tool
   `agy` and the floor 1.1.1. The script refuses a tool below the
   floor.

2. **Add the pair to `COMMANDS`.** The pair is two functions under
   the row's name:
   - one that builds the engine's command line: the tool run once,
     non-interactively, with the packet folder as its workspace, its
     JSON envelope (the structured answer the tool prints at the end
     of a run) asked for and a time limit set;
   - one that reads the envelope: whether the status says success,
     the response, the usage and, where the envelope carries it, the
     model.

   The script treats an exit with an empty answer as a failure. Where
   the envelope does not name the model, the note records the word
   given with `--model`, else "engine default". For `antigravity`
   the envelope holds `status`, `response`, `usage`,
   `duration_seconds` and `num_turns`, and the model is not in it.

3. **Give the engine its profile.** For every run the script writes a
   profile of the engine's own, in the engine's own settings shape.
   The profile is a copy of your settings for the engine with
   permissions added:
   - the web allowed;
   - the shell denied;
   - every write denied;
   - the reading of every entry of the engine root but `tmp/`
     denied, and the reading of the run's `hold/` folder (where the
     first engine's notes wait).

   The script starts the engine with its home pointing at that
   profile. Your own settings are not touched, and the profile stays
   in the run folder as the run's record. The settings path of the
   profile is written for the first engine. When a second engine
   comes, that path moves into its row. The reason it moves into the
   row is not recorded.

4. **List the row in the header.** The header's ENGINES section gives
   each row its command line, the fields of its envelope and whether
   the model is in it. Add the new row there in the same shape.

### Why the profile

The engine never works in the forge's root, because it must not see
or run the root's hooks and instance file. The place of the run
alone locks nothing. With every tool allowed, an engine reads any
path on the disk. The engine also reads its permission rules only
from its own user-level settings file, which the forge never writes.
So the script gives the engine a profile of its own for the run, in
which the deny rules hold.

Every tool call is allowed because a headless run (one with nobody
to answer) denies any tool call it cannot ask about, and then
returns nothing. The engine's sandbox contains what it then does.

The price of the profile is one settings shape to know per engine.

## Prove it

Prove the row in three runs, each on a wider scope than the one
before.

1. **A trial of the engine alone.** Run the script with the flag
   `--no-profile` on a scratch packet under `tmp/research/`. The
   engine then runs under your own settings, without the per-run
   profile. This is a trial and never a research.

   You should now see a note written at the path you gave to
   `--out`, and the envelope saved as `envelope.json` in the packet
   folder.

2. **A run with the profile.** Run the script as the research
   command runs it, on a scratch packet:

   ```
   python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --allow-all --sandbox
   ```

   Then check that the profile's deny rules hold: the shell is
   refused, nothing of the engine root outside `tmp/` is read, the
   engine's own web tools work and the login is found. The envelope
   in `envelope.json` and the profile in the run folder are there
   for this inspection.

   You should now see the note written, and a run that the script
   did not refuse for changing its workspace.

3. **A real research.** Run `/research --deep --engine <name>
   <topic>` on a real question.

   You should now see the engine's review beside the draft plan,
   marked as the engine's, and one note per card from the engine
   beside Claude's.

No check of the forge verifies a row of the engine table, so these
runs are the proof.

### If a run fails

The script exits 1 with the reason on stderr. The reasons it gives:

- `<tool> not found on PATH - install the engine's CLI and log in
  once, outside the forge.`
- `<tool> did not report a version.`
- the version below the floor, with `update it.`
- `no packet.md in <folder>.`
- `<file> exists; a note is immutable, choose another name.`
- `the run changed its workspace (...); nothing filed.` The output
  is kept in `envelope.rejected.json`. Read-only is verified, never
  trusted, so such a run is refused.
- the envelope unreadable, its status not success, or
  `empty response with status SUCCESS`. Where tool calls were
  denied, the message names them and points to `--allow-all` with
  `--sandbox`.
- the engine's own non-zero exit, reported with its stderr.

In a research, an engine that cannot be used is said in one
sentence with the script's reason. The research then goes on
without that engine, and the bundle records the deviation.

## Record and release

The new row is recorded and released as any change of the forge,
as [Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

You add an engine named `<name>`:

1. In `ENGINES` you add the row `<name>`: its tool in the one-shot,
   non-interactive shape, how it reports its version, its flag that
   approves every tool call, its sandbox flag and a floor if a bug
   is known.
2. In `COMMANDS` you add `<name>` with its two functions: one
   building the command line, one reading the envelope.
3. You give the profile the engine's own settings shape. Since
   `<name>` is a second engine, the settings path of the profile
   moves into the rows.
4. You list `<name>` in the header's ENGINES section with its
   envelope's fields and whether the model is in it.
5. You run the script with `--no-profile` on a scratch packet under
   `tmp/research/`, as a trial.
6. You run
   `python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --allow-all --sandbox`
   and check that the shell was refused and the forge's tree outside
   `tmp/` was not read.
7. You run `/research --deep --engine <name> <topic>` on a real
   question.
8. You record and release the change.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Another model family](../about/another-model-family.md): what the
  link to another engine is and why it is a command-line tool.
- [Scripts](../reference/scripts.md): the engine script, its flags
  and exit codes.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
