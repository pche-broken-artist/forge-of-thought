---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 5575f77c585b55dd
inputs:
  - scripts/forge-statusline.py
  - .claude/skills/setup/SKILL.md
  - projects/forge/10-intent.md#POS.2090
---

# Switch on the status line

The status line is the two lines at the foot of the terminal in Claude Code, Anthropic's agent for the command line, and the forge offers one of its own. This page is for you, the principal (the person whose thinking is forged), when you want it on or off. Nobody is given the status line: the first run offers it once, and asking for it in a word later switches it on.

## When to use it

Use it when you have several terminals open on one engine. The line tells one session from another (a session is one running conversation with Claude) and shows what is unsaved.

## The command

```
python scripts/forge-statusline.py --on
```

The status line is written into your own `.claude/settings.local.json`, never into the shared settings. To write it into another file, add `--settings <file>`.

To switch it off:

```
python scripts/forge-statusline.py --off
```

## What happens

1. The script reads your settings file. A file that does not exist is treated as empty.

   You should now see no message about the file, or, if it cannot be read as JSON, a message that it is left as it is.

2. If a status line of your own already stands there, the script leaves it and says so, naming it. To put the forge's in its place, run this instead:

   ```
   python scripts/forge-statusline.py --on --replace
   ```

   You should now see, after the replacement, a message that the forge's status line is on and what it replaced.

3. Otherwise the script writes the forge's status line into the file.

   You should now see a message that the forge's status line is on in that file, and that it shows at the next refresh.

4. Switching off removes the forge's status line only. A status line of your own is never removed by `--off`.

   You should now see a message that the forge's status line is off.

## What you have afterwards

Claude Code shows two lines.

The first says where the session is:

- the project last named in `/forge` or `/thread`, and the session's name
- the thread taken up, or else the count of the project's open threads (see [Set a matter aside as a thread](set-a-matter-aside.md))
- the model and its effort
- the context
- the prompt cache
- the rate limits

The second says what is unsaved:

- the engine, with its last tag and the commits since
- the forge's own project, where it is cloned
- the other projects that have changes, commits not pushed or commits not pulled

The status line reads what the documents, git and the commands you typed say. It uses no network. It writes nothing but its caches in the system's temporary directory. Whatever it cannot read it leaves out, and the line stands.

## If something goes wrong

- "A status line of your own stands in `<file>`, left as it is": you already have one. Run `--on --replace` if you want the forge's instead.
- "`<file>` cannot be read as JSON ... left as it is" or "is not a JSON object; left as it is": the settings file is damaged or of another shape. Mend it by hand, then run the command again.
- "The forge's status line is already on": nothing to do.
- "No status line is on": `--off` found nothing to remove.
- "--replace goes with --on": `--replace` was given without `--on`.
- A line that reads "forge status line: ... failed": one of the two lines could not be made, and its error is printed in its place. The other line is not affected.
- The project is missing from the first line: the script reads it from the commands you typed in the session's transcript, and a change in that shape leaves the project out, never the line.

## A worked example

With `<slug>` as the project, a session that has a thread taken up and one project with unsaved changes looks like this:

```
<slug> │ <session name> │ <thread taken up> │ <model> <effort> │ context <used> │ cache <state> │ limits <used>
engine <last tag>+<commits since> │ forge <state> │ projects <other-slug>●<changed files>
```

A session with no thread taken up shows the count of open threads in the third place instead. A second line with nothing unsaved shows `projects` followed by a tick.

## See also

- [Set up the forge](../start/setup.md): the first run, which offers it once.
- [Configuration](../reference/configuration.md): the settings file it is switched on in.
- [Set a matter aside as a thread](set-a-matter-aside.md): the threads whose count it shows.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
