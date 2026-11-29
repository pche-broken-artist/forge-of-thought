---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 632d2dc9be408436
inputs:
  - scripts/forge-statusline.py
  - .claude/skills/setup/SKILL.md
  - projects/forge/10-intent.md#POS.2090
---

# Switch on the status line

This page is for anyone who works in the forge and wants its optional
status line, the two lines Claude Code shows at the foot of the
terminal. It says what the lines show, how you switch them on and off,
and what you see.

The forge offers the status line and gives it to nobody. A status line
is each user's own: whoever has one keeps it, and whoever wants none
has none. The first run of the forge offers it once (see
[Set up the forge](../start/setup.md)), and asking for it in a word
later switches it on. In this page the principal is whoever's thinking
is being forged, and a session is one running conversation with Claude
in one terminal.

## When to use it

Use it when you keep several terminals open on one engine. Nothing
else tells one session from another there, and the status line shows
the project and the name of each session, and what is still unsaved.

## The command

Switch it on:

```
python scripts/forge-statusline.py --on
```

Switch it off:

```
python scripts/forge-statusline.py --off
```

Where you already have a status line of your own and want the forge's
in its place:

```
python scripts/forge-statusline.py --on --replace
```

By default the setting is written into your own
`.claude/settings.local.json` in the engine, never into the shared
settings. The option `--settings <file>` names another settings file
instead. What that file is and what else it holds is described in
[Configuration](../reference/configuration.md).

## What happens

1. The script reads the settings file, or starts an empty one where
   there is none.
   You should now see no message of an error. A file that is not JSON
   or not an object is left as it is, with a message saying so.
2. It looks for a status line already there. One of your own is left
   and said back; it is replaced only with `--on --replace`, and the
   message then tells what it replaced.
   You should now see either the line "A status line of your own
   stands in ..., left as it is", or no such line and the next step.
3. It writes the forge's status line into the file, or with `--off`
   removes the forge's only, never one of your own.
   You should now see "The forge's status line is on in ...; it shows
   at the next refresh", or "... is off in ..." after `--off`.
4. At the next refresh Claude Code runs the script and shows what it
   prints.
   You should now see two lines at the foot of the terminal.

## What you see

The first line says where the session is:

- The project last named in `/forge` or `/thread`, and the name of
  the session. Before any project is named it shows `FORGE`.
- The thread taken up with `/thread` while it stays open. Otherwise
  the count of the project's open threads, with the high ones and the
  blocking ones among them. What a thread is, is described in
  [Set a matter aside as a thread](set-a-matter-aside.md).
- The model and its effort.
- The context, the prompt cache and the limits.

The second line says what is unsaved:

- The engine, with its last tag and the commits since it.
- The forge's own project, where it is cloned.
- The other projects that have changes, commits not yet pushed or
  commits not yet pulled. Where there are none, it shows the mark of
  a clean state.

The status line reads what the documents, git and the commands you
typed say. It uses no network and writes nothing but its caches in the
system's temporary directory. Whatever it cannot read it leaves out,
and the line stands.

## What you have afterwards

A `statusLine` entry in your own settings file that runs the forge's
script, or, after `--off`, without it. The shared settings are not
touched. Running the script without arguments is the status line
itself, which Claude Code does at every refresh.

## If something goes wrong

- "A status line of your own stands in ..., left as it is": you
  already have one. Keep it, or run the command with `--on --replace`.
- "... cannot be read as JSON ...; left as it is" or "... is not a
  JSON object; left as it is": the settings file is damaged. Repair
  it and run the command again.
- "The forge's status line is already on." and "No status line is
  on.": nothing was changed, because there was nothing to do.
- A part of the line missing: the status line leaves out what it
  cannot read, such as the project when Claude Code's transcript
  has a shape it does not know. The rest stands.
- If the setup offered it and you declined, asking for it in a word
  later switches it on.

## A worked example

With `--on` in an engine that has no status line yet, the script
prints:

```
The forge's status line is on in <engine>/.claude/settings.local.json; it shows at the next refresh.
```

After the refresh the foot of the terminal shows two lines of this
kind, with placeholders for what the script reads:

```
⚒ <slug> · <session name> │ threads <n> <h> high <b> blocking │ <model> <effort> │ ctx <bar> <pct>% │ cache <pct>% <state> │ 5h <pct>% 7d <pct>%
engine main <state> <last tag>+<commits since> │ forge main <state> │ projects <slug> <changes> <to push> <to pull>
```

With a thread taken up, the segment of the counts is replaced by the
thread's number and the first sentence of its text.

## See also

- [Set up the forge](../start/setup.md): the first run, which offers it once.
- [Configuration](../reference/configuration.md): the settings file it is switched on in.
- [Set a matter aside as a thread](set-a-matter-aside.md): the threads whose count it shows.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
