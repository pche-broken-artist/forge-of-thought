---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 33c588d7febc9ca0
inputs:
  - .claude/skills/import-project/SKILL.md
  - scripts/forge-clone.py
  - templates/project.md
  - projects/forge/10-intent.md#POS.1980
---

# Bring in an existing project

This page shows how to clone a project you already have into `projects/` with `/import-project`. It is for the principal (the person whose thinking is forged) who has a project in a git repository and wants to work on it in the forge.

## When to use it

Use it when the project lives in a git repository you can reach by a URL and is not yet on this machine.

If the project is already on this machine, `/import-project` is not the way. It is not cloned again: you copy or link it into `projects/<slug>` by hand. That holds whether it sits in a repository of its own, in another's or in none. The forge knows it from `/forge <slug>` on.

## The command

```
/import-project <git-url>
```

## What happens

1. Claude requires the URL. The target is `projects/<repository name>`: the name falls out of the URL, and there is no slug parameter. If that directory already exists, Claude stops and reports it.

   You should now see the target named, or the stop reported.

2. On your word Claude runs the clone script (`python scripts/forge-clone.py <git-url>`). The script clones the repository into the target and never overwrites an existing directory. It sets no commit identity and carries none: the identity is the one git resolves from your own configuration.

   You should now see the line "Cloned into projects/<repository name>".

3. Claude relays the facts the script prints:
   - `origin`: the repository's origin.
   - `last commit`: the abbreviated hash, the date and the subject of the last commit.
   - `identity`: the name and e-mail git resolves for the clone, or `none`.
   - `project`: the project file's kind and language, or what its absence means (below).

   You should now see these four lines.

4. Claude recommends `/forge <slug>` as the first act of work. The forge does not track the project and cannot guess it, so you select it by naming it.

   You should now see the recommendation to run `/forge <slug>`.

### What the project line can say

- **A project file is present:** the line gives its kind and language.
- **No project file, but a ledger:** the project is of the shape before the migration. The one remedy is `/migrate`, described in [Migrate a project](migrate-a-project.md).
- **Neither a project file nor a ledger:** the forge did not make the project. This is a fact, not a defect.

### What the identity line can say

When git resolves no identity, the line says `none`. That means git has no name and e-mail to sign commits on this host. The login that cloned the repository is a different thing. Until git resolves an identity, the save script commits nothing.

The script names the way out:

- `/setup`, the identity step described in [Set up the forge](../start/setup.md).
- `python scripts/forge-config.py --identity <host> <name> <email>`
- A local identity set in the clone with git itself.

## What you have afterwards

- A clone of the repository in `projects/<repository name>`.
- Nothing written into the project: the command clones and does nothing else.

Work starts by selecting the project with `/forge <slug>`; what that shows is described in [See where a project stands](see-where-a-project-stands.md). If the project was written to older conventions, [Upgrade the engine](upgrade-the-engine.md) says what to check.

## If something goes wrong

The script prints these messages and stops:

- `Cannot derive a repository name from '<url>'.` The URL ends in nothing the script can use as a name.
- `projects/<name> already exists - never overwritten. Rename or remove it first.` A directory of that name is already in `projects/`.
- `Clone of <url> failed.` Git could not clone the repository.
- `identity: none - ...` Not a failure of the clone: see the identity line above. The commit script commits nothing until git resolves an identity.

## A worked example

```
/import-project <git-url>
```

For a repository named `my-idea`, the script prints something of this shape:

```
Cloned into projects/my-idea
  origin:      <git-url>
  last commit: <hash> <date> <subject>
  identity:    <name> <email> (from your git configuration)
  project:     kind thought, language en
```

You then select the project:

```
/forge my-idea
```

## The forge's own project

Whoever develops the engine brings the forge's own project in the same way. Its repository is named `forge`, so it lands in `projects/forge` without a rename. A user never needs it. Why every project is a repository of its own is told in [Projects and the engine](../about/projects-and-the-engine.md).

## See also

- [See where a project stands](see-where-a-project-stands.md): the `/forge` map that follows.
- [Migrate a project](migrate-a-project.md): what to do with a project of the shape before the migration.
- [Upgrade the engine](upgrade-the-engine.md): what to check when a project was written to older conventions.
- [Projects and the engine](../about/projects-and-the-engine.md): why every project, the forge's own among them, is a repository of its own.
- [Set up the forge](../start/setup.md): the identity step, when git resolves no identity for the clone.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
