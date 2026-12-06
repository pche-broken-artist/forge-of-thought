---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 5768ec2a0666fe0d
inputs:
  - .claude/skills/setup/SKILL.md
  - templates/CLAUDE.local.md
  - scripts/forge-config.py
  - scripts/forge-status.py
  - projects/forge/recipes/readme.md#Pinned facts (not rendered)
---

# Set up the forge

This page walks you through `/setup`, the first command to run after
cloning the forge. It asks a few questions, writes two small files
into the clone and, on your word, prepares your global git
configuration. It is for the person who has just installed the forge
and has not yet started a project.

The page uses these words. The principal is the person whose thinking
is being forged, which is you. A session is one run of Claude Code,
Anthropic's agent for the command line, in which you talk to Claude.

## When to use it

Run `/setup` once, on a new machine, before any other work. Run it
again only to add what an older instance lacks. You need the forge
installed first: see [Install what the forge needs](install.md).

## The command

Start Claude Code from the root of the clone, then type:

```
/setup
```

## What happens

1. **`CLAUDE.local.md` is made.** Claude copies the template of this
   file to the root of the clone and fills it by a short interview,
   one question at a time. It asks three things, in this order:
   - the conversation language, so that every later question arrives
     in it (until then Claude speaks whatever language you speak);
   - who the principal is, by role (`<role>`);
   - your short handle (`<handle>`), which stands as the author of
     every history record you decide.

   The file is ignored by git and never committed. If the file
   already exists, `/setup` reports briefly what it holds, touches
   nothing in it and offers, one by one, the lines the template has
   and the file lacks.

   You should now see `CLAUDE.local.md` at the root of the clone with
   three lines: Principal, Conversation language and Author.

2. **Your git identity is shown.** The identity belongs to git, not to
   the forge. Claude runs

   ```
   python scripts/forge-config.py
   ```

   and shows what your global git configuration holds: the file git
   reads, the registration of the merge driver, the guard, a global
   identity and the identity entries per host. This run changes
   nothing.

   You should now see a short report of lines such as `registration:`
   and `guard:`.

3. **You name your hosts.** Claude asks which git hosts you push to,
   for example `<host>`, and a name and an e-mail for each. You may
   leave this for later. On your word Claude makes one call per host:

   ```
   python scripts/forge-config.py --identity <host> <name> <email>
   ```

   The call writes the entries for that host into your global git
   configuration and an identity file beside it. If an entry or an
   identity file already exists with another path, name or e-mail,
   the script reports it and leaves it. Claude shows you the
   difference and offers `--replace` for it, again on your word.

   You should now see one line per key, each saying written, already
   there or left.

4. **The global guard.** Claude recommends

   ```
   python scripts/forge-config.py --guard
   ```

   so that a repository on a host with no entry of its own fails
   loudly instead of taking a default identity. The guard only takes
   effect once no global name or e-mail is left. Where the first
   report showed one, Claude offers

   ```
   python scripts/forge-config.py --guard --unset-identity
   ```

   on your word. Where git reads another global file in another place
   (for example a network home beside a local profile), `/setup` runs
   once in each place.

   You should now see `user.useConfigOnly = true` reported as
   written or already there.

5. **The merge driver `ours` is registered.** On your word Claude
   runs

   ```
   python scripts/forge-config.py --register
   ```

   It registers the merge driver `ours` and the git settings the
   driver needs. These hold for every repository on the machine. A
   further option, `--zdiff3`, is offered apart. Nothing that is
   already set is overwritten. What the driver is for is explained in
   [Persistence in git](../about/persistence-in-git.md).

   If you decline any of the steps 3 to 5, Claude prints the commands
   so that you can run them by hand.

   You should now see each key reported as written or already there.
   Afterwards `python scripts/forge-status.py` reports the
   registration as `ok`, or names the keys that are missing.

6. **`.claude/settings.local.json` is made.** Unless it exists,
   Claude creates it with the session model set to Fable, and says so
   in one sentence. It is a notice, not a question. Where your account
   does not list Fable, Claude writes the strongest model it lists
   and says which. You can change the model at any time with `/model`
   or by editing the file. If the file exists, Claude reports the
   model it names and touches nothing but the status line below.

   You should now see the file `.claude/settings.local.json` with a
   `model` entry.

7. **The status line is offered.** The forge has an optional status
   line, offered once. On your word Claude runs

   ```
   python scripts/forge-statusline.py --on
   ```

   Where you already have a status line of your own, Claude shows it
   and offers `--on --replace` apart. Declined, asking for it in a
   word later switches it on. What the status line shows and how to
   switch it off again are on
   [Switch on the status line](../use/switch-on-the-status-line.md).

   You should now see Claude confirm the status line is on, or that
   you declined.

8. **Claude points at the next step.** It ends by pointing at
   `/new-project <slug>` to start a new project, or
   `/import-project <git-url>` to bring an existing one.

The course page of the teaching videos shows the forge at work before
you start a project of your own:
https://pche-broken-artist.github.io/forge-of-thought/videos/

## What you have afterwards

- `CLAUDE.local.md` at the root of the clone, ignored by git.
- `.claude/settings.local.json` with the session model.
- On your word: identity entries per host, the global guard and the
  registered merge driver in your global git configuration.
- On your word: the status line switched on.

The files and settings, field by field, are described in
[Configuration](../reference/configuration.md).

## If something goes wrong

- A key that already carries another value is reported and left, never
  overwritten. Read the line, then decide whether to accept a
  replacement where `--replace` is offered for an identity.
- An identity is checked by git itself at the first
  `/import-project`: the script `scripts/forge-clone.py` reports the
  identity git resolves for the clone, and `/import-project` says what
  to do when it resolves none.
- Where git reports no global file yet, git creates it at its first
  write.

## A worked example

You have cloned the forge and started Claude Code from its root.

1. You type `/setup`.
2. Claude asks for the conversation language. You answer, and it
   continues in that language. You give `<role>` and `<handle>`.
   `CLAUDE.local.md` now exists.
3. Claude runs `python scripts/forge-config.py` and shows the report.
   You name one host, `<host>`, with `<name>` and `<email>`. Claude
   runs `python scripts/forge-config.py --identity <host> <name> <email>`.
4. You accept the guard and the removal of the global identity.
   Claude runs `python scripts/forge-config.py --guard --unset-identity`.
5. You accept the registration. Claude runs
   `python scripts/forge-config.py --register`, then
   `python scripts/forge-status.py` shows the registration as `ok`.
6. Claude notes the session model it wrote, and you accept the status
   line.
7. Claude points at `/new-project <slug>`. From there,
   [Get a first result](first-result.md) takes you from a new project
   to a saved intent in one sitting.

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

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
