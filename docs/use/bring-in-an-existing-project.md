---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 25e55290245501b3
inputs:
  - .claude/skills/import-project/SKILL.md
  - scripts/forge-clone.py
  - templates/project.md
  - projects/forge/10-intent.md#POS.1980
---

# Bring in an existing project

This page shows how you clone a project you already have into `projects/` with `/import-project`, and what to do with a project that is already on your machine. It is for the user, the person who runs the forge on their own projects. Where the page says "the principal", it means the person whose thinking is forged, which here is you.

## When to use it

Use it when the project lives in a git repository you can reach by URL and is not yet in `projects/` on this machine. Every project is a repository of its own, so the clone brings in the project with its history. See [Projects and the engine](../about/projects-and-the-engine.md) for why.

If the project is already on this machine, do not clone it. See "A project already on this machine" below.

## The command

```
/import-project <git-url>
```

The URL is the only argument. The project lands in `projects/<repository name>`. The name is taken from the end of the URL, with a trailing `.git` dropped, and you cannot choose another.

## What happens

1. Claude checks that you gave a URL. If the directory `projects/<repository name>` already exists, it stops and says so. The script never overwrites an existing directory.

   You should now see either a request for your word to clone, or the report that the directory exists.

2. On your word, Claude runs the clone script, `python scripts/forge-clone.py <git-url>`, which clones the repository. The commit identity is the one git resolves from your own configuration. The script sets none.

   You should now see git's own clone output, then the line "Cloned into projects/<repository name>".

3. Claude relays what the script reports:

   - `origin`: the address the clone came from.
   - `last commit`: its short hash, date and subject.
   - `identity`: the name and e-mail git resolves for the clone, or "none".
   - `project`: what the project file says (see below).

   You should now see these four lines.

4. If the identity is "none", git has no name and e-mail to sign commits on this host. This is a different thing from the login that cloned the repository. Until git resolves an identity, the save script commits nothing. The script names two ways out: run `/setup` (see [Set up the forge](../start/setup.md), the identity step), or run `python scripts/forge-config.py --identity <host> <name> <email>`. It also names a local setting for this one clone. The forge writes no identity itself.
5. Claude recommends `/forge <slug>` as your first act. The forge does not track the project and cannot guess it, so you select it by naming it. The next page, [See where a project stands](see-where-a-project-stands.md), describes the map that command prints.

   You should now see the `/forge` map of the project.

## What the project line means

The project file records the project's kind and language. The script reports one of three cases:

- The project has a project file: the line gives its kind and language.
- The project has no project file but has a ledger: it is of the shape before the migration. The line gives the kind and language from the ledger's header, and the one remedy is `/migrate`. See [Migrate a project](migrate-a-project.md). If the project was written to older conventions, see also [Upgrade the engine](upgrade-the-engine.md).
- The project has neither a project file nor a ledger: it was not made by the forge. That is a fact, not a defect.

## What you have afterwards

A clone of the project in `projects/<repository name>`, with its own history and origin. Nothing is written into the project by this command. Work starts when you select it with `/forge <slug>`.

## A project already on this machine

`/import-project` clones and nothing else. A project that is already on this machine, in a repository of its own, in another's or in none, is not cloned. Copy or link it into `projects/<slug>` by hand. The forge knows it from `/forge <slug>` on.

## The forge's own project

The forge's own project is brought in the same way by whoever develops the engine. Its repository is named `forge`, so that it lands in `projects/forge` without a rename. A user never needs it.

## If something goes wrong

- `projects/<name> already exists - never overwritten. Rename or remove it first.` The target directory is taken. Rename or remove the existing one, then run the command again.
- `Cannot derive a repository name from '<url>'.` The URL ends in nothing the script can use as a name. Give the full repository URL.
- `Clone of <url> failed.` Git could not clone. Read git's own output above the message, which names the cause, such as an address you cannot reach.
- `identity: none - ...` Not a failure of the clone, but the save script commits nothing until git resolves an identity. See step 4.

## A worked example

You have a project in a repository at `<git-url>`, say `https://example.com/team/my-idea.git`.

```
/import-project https://example.com/team/my-idea.git
```

Claude asks for your word, runs the script and prints:

```
Cloned into projects/my-idea
  origin:      https://example.com/team/my-idea.git
  last commit: a1b2c3d 2026-11-20 add the first intent
  identity:    <name> <<email>> (from your git configuration)
  project:     kind thought, language en
```

Claude then recommends `/forge my-idea`. You type it and the map of the project appears.

## See also

- [See where a project stands](see-where-a-project-stands.md): the `/forge` map that follows.
- [Migrate a project](migrate-a-project.md): what to do with a project of the shape before the migration.
- [Upgrade the engine](upgrade-the-engine.md): what to check when a project was written to older conventions.
- [Projects and the engine](../about/projects-and-the-engine.md): why every project, the forge's own among them, is a repository of its own.
- [Set up the forge](../start/setup.md): the identity step, when git resolves no identity for the clone.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
