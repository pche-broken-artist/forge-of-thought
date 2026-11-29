---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 35bafa22f14df53a
inputs:
  - .claude/skills/setup/SKILL.md
  - templates/CLAUDE.local.md
  - scripts/forge-config.py
  - scripts/forge-status.py
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
---

# Set up the forge

This page is for you on the first run after cloning the engine. It
shows what `/setup` asks, what it writes and where it stops to wait
for your word. Run it before any other work. The machine must be
ready first: see [Install what the forge needs](install.md).

The forge's course page shows the forge at work, one job per video,
before you start a project of your own:
https://pche-broken-artist.github.io/forge-of-thought/videos/

## When to use it

Use it once on a new machine, straight after cloning the engine. Use
it again where git reads another global configuration file in another
place (a network home at work, a local profile at home): `/setup` runs
once in each such place. On an instance that already has its files it
is safe to run again, because it touches nothing that is already set.

## The command

Start `claude` from the engine root and type:

```
/setup
```

## What happens

1. **`CLAUDE.local.md` is made.** Claude copies the template to the
   engine root and fills it by a short interview, one question at a
   time. It asks first for the conversation language, so that every
   later question arrives in it. Then it asks who the principal is by
   role (the person whose thinking is being forged). Then it asks for
   the principal's short handle, which stands as the author of every
   history record the principal decides. The file is gitignored and
   never committed.
   You should now see `CLAUDE.local.md` at the engine root with three
   lines: Principal, Conversation language and Author.

   If the file already exists, `/setup` reports what it holds and
   changes nothing. It only offers, one by one, the lines the template
   has and your file lacks, and writes each on your word.

2. **The git identity is shown.** The identity is git's, not the
   forge's. Claude runs `python scripts/forge-config.py`, which
   changes nothing. It names the global git configuration file git
   reads, the registration of the merge driver `ours`, the guard, a
   global identity if one is set, and the per-host identity stanzas.
   You should now see one line for each of these.

3. **You name your hosts.** Claude asks for the git hosts you will
   push to, with a name and an e-mail for each. You may leave this for
   later. On your word Claude makes one call per host:

   ```
   python scripts/forge-config.py --identity <host> <name> <email>
   ```

   The call writes the per-host stanzas into the global configuration
   and an identity file beside it. A stanza or identity file that
   already differs is reported and left. `/setup` shows it and offers
   `--replace` for it apart, again on your word.
   You should now see each stanza and the identity file reported as
   written, or as already there.

4. **The guard is offered.** `python scripts/forge-config.py --guard`
   makes a repository on a host with no stanza fail aloud instead of
   taking a default identity. Where a global name or e-mail survives,
   the guard only bites once that identity is gone, so Claude offers
   `python scripts/forge-config.py --guard --unset-identity` as well.
   Both run only on your word.
   You should now see the guard line of the bare run read
   `user.useConfigOnly = true`.

5. **The merge driver is registered.** Once per machine, and once in
   each place where git reads another global file, Claude offers
   `python scripts/forge-config.py --register`, and `--zdiff3` apart.
   These settings hold for every repository on the machine. The
   setting `merge.renormalize` only evens out line endings at a merge.
   Nothing already set is overwritten: a key that carries another
   value is reported and left. Afterwards,
   `python scripts/forge-status.py` reports the registration as `ok`
   or names the keys that are missing.
   You should now see `registration:      ok`.

   Why the identity is git's, why the scripts are the only door and
   what the merge driver is for is explained in
   [Persistence in git](../about/persistence-in-git.md).

6. **`.claude/settings.local.json` is made.** If it does not exist,
   Claude creates it with the session model set to Fable, the
   strongest model, on which the whole forge runs, the blind
   reviewers included. Where your account does not list Fable, Claude
   writes the strongest model it lists and says which. You can change
   it at any time with `/model` or by editing the file. This is a
   notice, not a question. If the file exists, Claude reports the
   model it names and leaves it alone.
   You should now see the model named in the file.

7. **The status line is offered, once.** It is optional and can be
   switched off again. On your word Claude runs
   `python scripts/forge-statusline.py --on`. Where you already have a
   status line of your own, Claude shows it and offers
   `--on --replace` apart, on your word. If you decline, asking for it
   in a word later switches it on. What it shows and how to switch it
   on and off is on [Switch on the status line](../use/switch-on-the-status-line.md).

8. **Claude points at the next step.** Start a project with
   `/new-project <slug>`, or bring an existing one with
   `/import-project <git-url>`. The identity is verified by git at the
   first `/import-project`. The way from a new project to a saved
   intent is [Get a first result](first-result.md).

## What you have afterwards

- `CLAUDE.local.md` at the engine root, gitignored.
- Per-host stanzas and identity files in your global git
  configuration, if you gave hosts.
- The guard and the merge driver registration, if you agreed.
- `.claude/settings.local.json` with the session model.
- The status line, if you switched it on.

The fields of these files and settings are listed in
[Configuration](../reference/configuration.md).

## If something goes wrong

- A key, stanza or identity file that carries another value is
  reported in yellow and left. Nothing is overwritten unless you give
  `--replace` for an identity.
- The scripts need Python 3.8 or newer and git 2.36 or newer on PATH.
- If you decline any step, Claude prints the command so that you can
  run it by hand.
- `python scripts/forge-status.py` shows at any time whether the
  registration is complete.

For a term you do not know, see the [Glossary](../reference/glossary.md).

## A worked example

An instance with no files yet. You type `/setup`, and Claude asks the
questions one at a time.

```
Conversation language?  English
Who is the principal?   the head of a small team
Author handle?          <handle>
```

The resulting `CLAUDE.local.md` holds:

```
- **Principal:** the head of a small team
- **Conversation language:** English
- **Author:** <handle>
```

Claude then runs the bare `python scripts/forge-config.py`, and you
give one host:

```
python scripts/forge-config.py --identity <host> <name> <email>
python scripts/forge-config.py --guard --unset-identity
python scripts/forge-config.py --register
```

`python scripts/forge-status.py` then shows `registration:      ok`.
You accept the model notice and decline the status line. `/setup`
ends by pointing at `/new-project <slug>` or `/import-project
<git-url>`.

## See also

- [Install what the forge needs](install.md): what must be on the
  machine first.
- [Get a first result](first-result.md): from a new project to a
  saved intent in one sitting.
- [Switch on the status line](../use/switch-on-the-status-line.md):
  what the status line shows and how it is switched on and off.
- [Persistence in git](../about/persistence-in-git.md): why the
  identity is git's, why the scripts are the only door and what the
  merge driver `ours` is for.
- [Configuration](../reference/configuration.md): the instance files
  and settings, field by field.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
