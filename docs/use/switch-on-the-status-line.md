---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 1980a61c4ceaa75e
inputs:
  - scripts/forge-statusline.py
  - .claude/skills/setup/SKILL.md
  - projects/forge/10-intent.md#POS.2090
---

# Switch on the status line

The status line is the optional pair of lines at the foot of the
Claude Code terminal that tells you where a session is and what is
unsaved. This page is for the user who wants it, whether `/setup`
offered it or not. The forge gives nobody a status line: it offers
one, and you switch it on and off yourself.

## When to use it

Use it when you have several terminals open on one engine. It tells
one session from another and shows what is unsaved. A session is one
running conversation with Claude in one terminal.

## What you do

Run this in the engine:

```
python scripts/forge-statusline.py --on
```

`/setup` offers the status line once, on a first run (see
[Set up the forge](../start/setup.md)). If you declined, asking for it
in a word later switches it on.

To switch it off:

```
python scripts/forge-statusline.py --off
```

## What happens

1. The script writes the status line into your own
   `.claude/settings.local.json` in the engine. It never writes into
   the shared settings. With `--settings <file>` it writes into the
   file you name instead. The settings files are described in
   [Configuration](../reference/configuration.md).

   You should now see the status line entered in that file.

2. If you already have a status line of your own, the script leaves it
   and says so. To put the forge's status line over yours, run:

   ```
   python scripts/forge-statusline.py --on --replace
   ```

   The script says back what it replaced.

   You should now see the forge's status line in place of yours.

3. `--off` removes the forge's status line only. A status line of your
   own is not touched.

   You should now see the status line gone.

## What you see

The first line says where the session is:

- the project last named in `/forge` or `/thread`, and the session's
  name
- the thread taken up, while it is open; otherwise the count of the
  project's open threads, with the high and the blocking among them
  (a thread is a matter set aside to be taken up later: see
  [Set a matter aside as a thread](set-a-matter-aside.md))
- the model and its effort
- the context
- the prompt cache
- the limits

The second line says what is unsaved:

- the engine, with its last tag and the commits since
- the forge's own project, where it is cloned
- the other projects that have something unsaved, or commits not yet
  pushed or not yet pulled

## What you have afterwards

A status line in your own settings, which you can remove with `--off`
at any time. It reads what the documents, git and the commands you
typed say. It uses no network. It writes nothing but its caches in the
system's temporary directory. Whatever it cannot read it leaves out,
and the line stands.

## A worked example

With the principal (the person whose thinking is forged) working in a
project `<slug>`, the two lines read like this:

```
<slug> | <session name> | 3 open threads, 1 high, 1 blocking | <model> <effort> | context <n> | cache <n> | limits <n>
engine <tag> +<n> commits | <slug> unsaved | <other-slug> not pushed
```

With a thread taken up, the open-thread count gives way to that
thread. With nothing unsaved anywhere, the second line shows the
engine alone.

## See also

- [Set up the forge](../start/setup.md): the first run, which offers it once.
- [Configuration](../reference/configuration.md): the settings file it is switched on in.
- [Set a matter aside as a thread](set-a-matter-aside.md): the threads whose count it shows.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
