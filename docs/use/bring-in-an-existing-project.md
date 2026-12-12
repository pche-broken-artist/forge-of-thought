---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 708ef655157834c3
inputs:
  - .claude/skills/import-project/SKILL.md
  - scripts/forge-clone.py
  - templates/project.md
  - projects/forge/10-intent.md#POS.1980
---

# Bring in an existing project

This page shows how to clone a project you already have into `projects/` with `/import-project`, for anyone who keeps a project in a git repository and wants to work on it in the forge. A project is one body of work, kept in a repository of its own; the [glossary](../reference/glossary.md) has every other term of the forge in one line.

## When to use it

Use it when the project lives in a git repository that is not yet on this machine. If the project is already on this machine, the command does not apply (see "A project already on this machine" below).

## The command

```
/import-project <git-url>
```

`<git-url>` is the address of the repository, for example `https://example.com/team/my-idea.git`.

## What happens

1. Claude needs the URL. The target is `projects/<repository name>`: the name is taken from the end of the URL, with a trailing `.git` dropped, and you give no slug.
   You should now see Claude name the directory it will clone into. If that directory already exists, Claude stops and reports it.
2. On your word Claude runs `python scripts/forge-clone.py <git-url>`. The script clones the repository and never overwrites an existing directory. Claude is the machine that works with the principal, that is the person whose thinking is being forged.
   You should now see git's own clone output, then the line "Cloned into projects/<repository name>".
3. Claude relays the facts the script prints:
   - `origin`: the address the clone came from.
   - `last commit`: the short hash, the date and the subject of the newest commit.
   - `identity`: the name and e-mail git resolves for the clone, taken from your own git configuration. The script sets none.
   - `project`: the project file's kind and language. The project file is `project.md`, which says whether the project is a thought or a library and in what language its documents are written.
   You should now see these four lines.
4. Claude recommends `/forge <slug>` as the first act of work, with the repository name as the slug. The engine does not track which project you work on and cannot guess it, so you select the project by naming it.
   You should now see the recommendation to run `/forge <slug>`.

### What the facts can say

- **Identity: none.** Git has no name and e-mail to sign commits with on this host. The login that cloned the repository is a different thing. Until git resolves an identity, the save script commits nothing. The way out is `/setup` (the identity step, see [Set up the forge](../start/setup.md)) or this command:

  ```
  python scripts/forge-config.py --identity <host> <name> <email>
  ```

  The script also names a third way, a local name and e-mail set in the project's own git configuration.
- **A project file with kind and language.** The project is of the current shape and ready to be selected.
- **No project file, but a ledger.** The project is of the shape before the migration. The ledger is the file that records the state of every document of a project; the script reads the kind and the language from its header. The one remedy is `/migrate`; see [Migrate a project](migrate-a-project.md).
- **Neither a project file nor a ledger.** The project was not made by the forge. This is a fact, not a defect.

## What you have afterwards

- A new directory `projects/<repository name>`, a clone with its history and its origin.
- Nothing written into the project: the command clones and does no more.
- The facts above, relayed to you.

To start work, select the project with `/forge <slug>`. See [See where a project stands](see-where-a-project-stands.md) for the map it shows. If the project was written to older conventions, [Upgrade the engine](upgrade-the-engine.md) says what to check.

## A project already on this machine

`/import-project` only clones. A project that is already on this machine, in a repository of its own, in another's or in none, is not cloned. You copy or link it into `projects/<slug>` by hand, and the forge knows it from `/forge <slug>` on. Why every project is a repository of its own is told in [Projects and the engine](../about/projects-and-the-engine.md).

## The forge's own project

Whoever develops the engine brings the forge's own project in the same way. Its repository is named `forge`, so that it lands in `projects/forge` without a rename. A user never needs it.

## If something goes wrong

The script stops with one of these messages.

- `Cannot derive a repository name from '<url>'.` The end of the URL gives no name. Give the full address of the repository.
- `projects/<name> already exists - never overwritten. Rename or remove it first.` A directory of that name is already in `projects/`. Rename or remove it, then run the command again.
- `Clone of <url> failed.` Git could not clone. Git's own message stands above this line; check the address and your access to the repository.

## A worked example

```
/import-project https://example.com/team/my-idea.git
```

After git's clone output, the script prints facts of this shape:

```
Cloned into projects/my-idea
  origin:      https://example.com/team/my-idea.git
  last commit: <hash> <date> <subject>
  identity:    <name> <<email>> (from your git configuration)
  project:     kind thought, language en
```

Claude relays them and recommends `/forge my-idea`.

## See also

- [See where a project stands](see-where-a-project-stands.md): the `/forge` map that follows.
- [Migrate a project](migrate-a-project.md): what to do with a project of the shape before the migration.
- [Upgrade the engine](upgrade-the-engine.md): what to check when a project was written to older conventions.
- [Projects and the engine](../about/projects-and-the-engine.md): why every project, the forge's own among them, is a repository of its own.
- [Set up the forge](../start/setup.md): the identity step, when git resolves no identity for the clone.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
