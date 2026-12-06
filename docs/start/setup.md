---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 49218783a7748342
inputs:
  - .claude/skills/setup/SKILL.md
  - templates/CLAUDE.local.md
  - scripts/forge-config.py
  - scripts/forge-status.py
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
---

# Set up the forge

`/setup` is the first command you run after cloning the forge. It
prepares your instance: it records who you are, sets the git identity,
registers what git needs for the forge's files and chooses the model.
This page is for the person who has just cloned the engine and has
installed what it needs (see [Install what the forge needs](install.md)).

Two terms are used throughout. The principal is the person whose
thinking is being forged, which is you. Claude is the agent that
talks with you and runs the commands. Terms of the forge that are not
explained here are in the [Glossary](../reference/glossary.md).

## When to use it

Run it once, before any other work, from the engine root. Run it again
on a machine where git reads its global file from another place (a
network home at work, a local profile at home), because the git
settings below are made once in each place.

## The command

```
/setup
```

## What happens

1. Claude creates `CLAUDE.local.md` at the engine root from its
   template. It does this by a short interview, one question at a
   time, and the questions arrive in the language you choose first:
   - the conversation language, which comes first;
   - who the principal is, by role (for example "the CTO");
   - the principal's short handle, which stands as the author of
     every history record you decide.

   You should now see `CLAUDE.local.md` at the engine root, filled
   with these three lines. The file is gitignored and never
   committed. If the file already exists, Claude reports what it
   holds, changes nothing, and offers one by one only the lines the
   template has and the file lacks.

2. Claude shows the git identity. The identity is git's own, so
   Claude works through `python scripts/forge-config.py`, which first
   shows what the global git configuration holds. It changes nothing
   when run bare.

   You should now see the file git reads, the registration, the
   guard, any global identity and the per-host stanzas.

3. You name the hosts you push to, with a name and an e-mail for
   each, or you leave it for later. On your word Claude makes one
   call per host:

   ```
   python scripts/forge-config.py --identity <host> <name> <email>
   ```

   The call writes the per-host stanzas and an identity file beside
   the global file. A stanza or an identity file that differs from
   what you gave is reported and left alone. Only `--replace`, offered
   apart and on your word, rewrites it.

   You should now see each host reported as written, or as already
   there and left.

4. Claude offers the global guard, which makes a repository on a host
   with no stanza fail aloud instead of taking a default identity:

   ```
   python scripts/forge-config.py --guard
   ```

   The guard only bites once no global name or e-mail is left. Where
   the bare run reported one, Claude offers, again on your word:

   ```
   python scripts/forge-config.py --guard --unset-identity
   ```

   You should now see the guard reported as set.

5. Claude offers, once per machine and once in each place where git
   reads another global file, the registration of the merge driver
   `ours` and the git settings it needs:

   ```
   python scripts/forge-config.py --register
   ```

   `--zdiff3` is offered apart. These settings hold for every
   repository on the machine. The setting `renormalize` only evens
   line endings at a merge. Nothing already set is overwritten.
   Why the forge works this way is in
   [Persistence in git](../about/persistence-in-git.md).

   You should now see each key reported as written or already there.
   Check it afterwards with `python scripts/forge-status.py`, which
   reports the registration as ok or names the keys that are missing.

   If you decline the identity, the guard or the registration, Claude
   prints the commands for you to run by hand.

6. Claude creates `.claude/settings.local.json` with the session model
   set to Fable, the strongest model, on which the whole forge runs,
   the blind reviewers included. A session is one run of Claude Code
   from start to end. Where your account does not list Fable, Claude
   writes the strongest model it lists and says which. This is a
   notice, not a question. You can change the model at any time with
   `/model` or by editing the file. If the file already exists,
   Claude reports the model it names and leaves it as it is.

   You should now see `.claude/settings.local.json` with the model.

7. Claude offers the forge's status line once. It is optional and
   shows the state of your work at the foot of the screen. On your
   word Claude runs:

   ```
   python scripts/forge-statusline.py --on
   ```

   A status line of your own is replaced only with `--on --replace`,
   offered apart. What it shows and how to switch it off are in
   [Switch on the status line](../use/switch-on-the-status-line.md).

   You should now see the status line on the next screen, or Claude's
   note that asking for it in a word later switches it on.

8. Claude ends by pointing at the next step: `/new-project <slug>` to
   start a project, or `/import-project <git-url>` to bring an
   existing one. The identity is verified by git at the first
   `/import-project`.

## What you have afterwards

- `CLAUDE.local.md`, with the language, the principal and the author
  handle.
- A per-host git identity, a guard and the registered merge driver
  `ours`, as far as you accepted them. Each applies to every
  repository on the machine.
- `.claude/settings.local.json`, with the session model.
- Optionally, the forge's status line.

The fields of these files are described in
[Configuration](../reference/configuration.md).

## If something goes wrong

- A stanza or an identity file reported as carrying another value is
  left as it is. Look at what is reported, then ask for `--replace` if
  you want it rewritten.
- The guard does not bite while a global name or e-mail stands. Use
  `--guard --unset-identity` to remove them.
- The registration is reported as missing keys. Run
  `python scripts/forge-config.py --register`, or the commands Claude
  printed, then check again with `python scripts/forge-status.py`.
- Git reads another global file in another place. Run `/setup` there
  as well.

## A worked example

You have cloned the engine and started Claude from its root.

1. You type `/setup`. Claude asks for the conversation language and
   you answer. It asks for your role and you answer "the founder". It
   asks for your handle and you answer `<handle>`.
2. Claude runs `python scripts/forge-config.py` and shows that no
   identity stanza exists yet.
3. You name one host, with `<name>` and `<email>`. Claude runs
   `python scripts/forge-config.py --identity <host> <name> <email>`
   and reports the two stanzas and the identity file as written.
4. You accept the guard. Claude runs
   `python scripts/forge-config.py --guard`. The bare run had shown a
   global name, so Claude offers `--guard --unset-identity` and you
   accept.
5. You accept `python scripts/forge-config.py --register`. Claude
   reports each key as written.
6. Claude writes `.claude/settings.local.json` and says which model it
   set.
7. You decline the status line for now. Claude points at
   `/new-project <slug>`.

Before you start a project of your own, the course page of the
teaching videos at https://pche-broken-artist.github.io/forge-of-thought/videos/
shows the forge at work, one job per video.

## See also

- [Install what the forge needs](install.md): what must be on the
  machine first.
- [Get a first result](first-result.md): from a new project to a saved
  intent in one sitting.
- [Switch on the status line](../use/switch-on-the-status-line.md):
  what the status line shows and how it is switched on and off.
- [Persistence in git](../about/persistence-in-git.md): why the
  identity is git's, why the scripts are the only door and what the
  merge driver `ours` is for.
- [Configuration](../reference/configuration.md): the instance files
  and settings, field by field.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
