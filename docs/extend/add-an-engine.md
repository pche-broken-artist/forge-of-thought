---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 80aaa818d5fe79c3
inputs:
  - scripts/forge-engine.py
  - .claude/skills/research/SKILL.md
  - projects/forge/10-intent.md#POS.1880
  - projects/forge/40-solution-design.md#SOL.0870
---

# Add an engine

An engine is a model of another family that the forge reaches
through that model's own command-line tool, so that a research can
hear a second voice beside Claude. This page is for the extender who
wants to add one. It shows how an engine becomes one row of the
engine table, and how you prove that the row works before anyone
relies on it. What the link to another engine is, and why it is a
command-line tool, is explained in
[Another model family](../about/another-model-family.md).

## Before you start

Adding an engine is a change to the forge like any other. It is
proved, recorded and released as
[Make a change to the forge](how-a-change-is-made.md) describes.

You need the engine's command-line tool installed and on PATH, with
your login made once in that tool. The forge carries no key, no
account and no configuration of who connects. The login is yours,
made outside the forge. How the tool is installed and signed in is
described in the tool's own documentation, not in the forge. The
forge asks only that the tool is on PATH.

The tool must have a one-shot, non-interactive shape. That means it
takes one prompt, runs once without asking anything, and prints its
answer as a JSON envelope (the structured block of output that
carries the answer and the facts of the run).

## The files

Everything an engine needs lives in one file,
`scripts/forge-engine.py`. The script runs one packet (a folder
holding `packet.md`, the whole context of the run) on an engine of
its table and brings the answer back as a note. Its flags and exit
codes are listed in [Scripts](../reference/scripts.md).

An engine is two things in that file:

- a row of the engine table, `ENGINES`;
- its pair in `COMMANDS`: one function that builds the engine's
  command line, and one that reads its envelope.

The script's header lists the engines in the same shape as the
table. Today it shows one row:

| Row | Tool | What the envelope gives | Version floor |
|---|---|---|---|
| `antigravity` | `agy` | status, response, usage, duration in seconds, number of turns; the model is not in the envelope, so the `--model` word is recorded | 1.1.1, because a bug is known below it |

## Steps

1. **Add the row.** Give the engine a name and write its row in the
   engine table. The row holds:
   - the engine's command-line tool, in its one-shot,
     non-interactive shape;
   - the fields of its envelope the script reads, and whether the
     model is among them;
   - a version floor, where a bug in an older version of the tool is
     known.

   The script refuses to run a tool below its floor.

   Add the same entry to the script's header, under ENGINES, so that
   the header and the table agree.

2. **Write the pair.** Add two functions and name them in
   `COMMANDS` under the row's name:
   - the first builds the command line: the prompt, the packet
     folder as the workspace, the JSON envelope asked for, the time
     limit, and the tool's own forms of the script's flags where the
     tool has them (a model word, an effort, a schema, the sandbox,
     "approve every tool call");
   - the second reads the envelope and says whether the run
     succeeded, what the answer is, the model where the envelope
     names it, and the usage.

   A run counts as a success only when the status says so and the
   answer is not empty. An exit without error and an empty answer is
   a failure.

3. **Give the profile its settings path.** For every run except a
   trial, the script writes a profile of the engine's own (a set of
   settings made for this run alone). It is a copy of your settings
   file for that engine, in the engine's own settings shape, with
   permissions added:
   - the web is allowed;
   - the shell is denied;
   - every write is denied;
   - reading is denied for every entry of the forge's tree except
     `tmp/`, and for the run's `hold/` folder, where the first
     engine's notes wait.

   The engine is started with its home pointing at that profile.
   Your own settings are not touched. The profile stays in the run
   folder as the record of what the engine was given.

   The settings path of the profile is written for the first engine.
   When a second engine comes, that path moves into each engine's
   row, because each engine keeps its settings in its own place. The
   price of the profile is one settings shape to know per engine.

4. **Name an engine, never a model.** The row's name is the name of
   the engine, never of a model or a version. A name then always
   means the newest of its kind: the version is the tool's, resolved
   at the call. When a new version arrives, nothing in the forge
   changes, and everything that ran on that name runs on the new
   one.

   The row's name is what the research command takes:

   ```
   /research --deep --engine <name> <topic>
   ```

## Prove it

Prove the row in three runs, each on more than the one before.

**1. A trial of the engine alone.** Make a scratch packet under
`tmp/research/`: a folder `tmp/research/<run>/<card>/` holding a
`packet.md` with a small question. Run the engine on it without the
profile:

```
python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.trial.md --allow-all --sandbox --no-profile
```

`--no-profile` runs the engine under your own settings. It is a
trial and never a research. You should now see the note at the path
given by `--out`, and the envelope saved as `envelope.json` in the
packet folder.

**2. A run with the profile.** Run the same scratch packet with the
profile, as a research runs it. The note goes to a name of its own,
because a note is immutable and the script refuses to overwrite one:

```
python scripts/forge-engine.py <name> --packet tmp/research/<run>/<card> --out tmp/research/<run>/<card>/<name>.md --allow-all --sandbox
```

`--allow-all` passes the engine's "approve every tool call" flag.
It is needed because a headless run (one with nobody to answer)
denies a tool call it cannot ask about and returns nothing.
`--sandbox` passes the engine's sandbox flag, which contains the
engine while every call is allowed.

Then check that the profile's deny rules hold. Ask the engine, in the
scratch packet, to read an entry of the forge's tree outside `tmp/`,
to run a shell command and to write a file, and to fetch a web page.
The first three should be refused and the web should work. Where the
answer comes back empty, the script names the denied tool calls. The
script itself refuses any run that changed or added a file in the
packet folder, and files nothing.

**3. A research on a real question.**

```
/research --deep --engine <name> <topic>
```

The engine reviews the draft plan and takes every card beside
Claude. An engine that cannot be used (not on PATH, no login, quota
spent, an envelope that cannot be read) is said in one sentence with
the script's reason. The research then goes on without it, and its
record notes the deviation.

The script stops with exit code 1 and a reason when:

- the tool is missing from PATH;
- the tool's version is below the floor;
- the packet has no `packet.md`;
- the run changed the folder;
- the envelope cannot be read, or the answer is empty.

The engine's own non-zero exit is reported with what the engine
printed.

## Record and release

The new row is recorded and released as any change of the forge, as
[Make a change to the forge](how-a-change-is-made.md) describes.

## A worked example

You add an engine named `<name>`, whose tool you have installed and
signed in to once.

1. In `scripts/forge-engine.py` you add the row `<name>` to
   `ENGINES`: its tool, the envelope fields it reads and whether the
   model is among them, and a floor if a bug is known. You add the
   same entry under ENGINES in the header.
2. You write the function that builds `<name>`'s command line and
   the one that reads its envelope, and enter both in `COMMANDS`
   under `<name>`.
3. Because `<name>` is the second engine beside `antigravity`, you
   move the settings path of the profile into each row.
4. You make `tmp/research/<run>/<card>/packet.md` with a small
   question and run the trial with `--no-profile`. The trial note
   comes back.
5. You run the same packet with the profile and ask for a read of
   the forge's tree, a shell command and a write. All three are
   refused, and the web works.
6. You run `/research --deep --engine <name> <topic>` on a real
   question. Each card comes back with a note from `<name>` beside
   Claude's.
7. You record and release the change.

## See also

- [Make a change to the forge](how-a-change-is-made.md): proving,
  recording and releasing the change.
- [Another model family](../about/another-model-family.md): what the
  link to another engine is and why it is a command-line tool.
- [Scripts](../reference/scripts.md): the engine script, its flags
  and exit codes.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
