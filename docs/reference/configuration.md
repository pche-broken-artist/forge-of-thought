---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 01eae74adb6983db
inputs:
  - .claude/settings.json
  - .gitignore
  - .gitattributes
  - templates/gitattributes
  - templates/gitignore
  - templates/project.md
  - templates/CLAUDE.local.md
  - pytest.ini
  - .claude/skills/setup/SKILL.md
  - scripts/forge-config.py
  - scripts/forge-statusline.py
  - projects/forge/40-solution-design.md#SOL.1030
  - CLAUDE.md#What this workspace is
---

# Configuration

This page lists the files that configure an instance of the forge (one installation of the engine) and a project, and says what each holds, field by field. It is for the user who wants to know what sits on the machine and for the extender who changes a file. The command that fills the instance files is described in [Set up the forge](../start/setup.md); the principal is the person whose thinking is forged, and the [Glossary](glossary.md) gives every other term of the forge in one line.

## Files of the engine, shared

### `.claude/settings.json`

Settings of Claude Code that every clone of the engine shares.

| Key | Holds |
|---|---|
| `attribution.commit` | An empty string, so that a commit carries no trailer. |
| `attribution.sessionUrl` | `false`, so that no session link is added. |
| `permissions.deny` | `Read(~/.ssh/**)` and `Read(~/.aws/**)`, the two sensitive paths Claude may not read; `PowerShell(git *)`, git in the other shell tool, so that git is reached only through the scripts. |
| `hooks.UserPromptSubmit` | A command hook run at every prompt: `python` with `scripts/hook-walkthrough.py`. |
| `hooks.PreToolUse` | A command hook on the `Bash` tool: `python` with `scripts/hook-git.py`. |

Why the deny rules and the hooks exist: [How the rules are held](../about/how-the-rules-are-held.md). What the git hook guards: [Persistence in git](../about/persistence-in-git.md).

### `.gitignore` of the engine

What the engine's repository never tracks.

- `.claude/settings.local.json`: the local settings of one machine.
- `/CLAUDE.local.md`: the instance facts.
- `projects/*` with the exception `!projects/README.md`: every project is a repository of its own, so only the README of the directory is tracked. The pattern is `projects/*`, never `projects/`, because the exception would not work otherwise. See [Projects and the engine](../about/projects-and-the-engine.md).
- The noise of macOS, Linux and Windows (`.DS_Store`, `*~`, `Thumbs.db` and the like).
- The Office lock files (`~$*`).
- The caches of Python's tools (`__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.venv/`, `venv/`, `.mypy_cache/`, `.ruff_cache/`, `.coverage`, `htmlcov/`).

### `.gitattributes` of the engine

The ways of merging by path, as git reads them.

| Pattern | Setting | Meaning |
|---|---|---|
| `*` | `text=auto` | Line endings are normalised. |
| `/README.md` | `merge=ours` | Derived file at the root; taken as `ours` at a merge. |
| `/RELEASE-NOTES.md` | `merge=ours` | The same. |
| `/CONTRIBUTING.md` | `merge=ours` | The same. |
| `docs/**` | `merge=ours` | The documentation; taken as `ours` and made again. |

The three root files are anchored with a leading slash, because a bare name matches at every depth. This list is the engine's own: it is not a copy of the template for a project. What the attributes do at a merge: [Working together on one project](../about/working-together.md). What the merge driver is for: [Persistence in git](../about/persistence-in-git.md).

### `pytest.ini`

How the tests run, from the engine root with `python -m pytest`.

| Key | Value |
|---|---|
| `testpaths` | `tests` |
| `pythonpath` | `scripts`, so that the shared modules import directly |

What the tests serve: [The tests](../about/the-tests.md).

## Files of the engine, local to one machine

### `.claude/settings.local.json`

Gitignored. `/setup` creates it when it is missing.

| Key | Holds |
|---|---|
| `model` | The session model, the strongest model the account offers. It can be changed at any time with `/model` or by editing the file. |
| `statusLine` | Present only where the forge's status line is switched on: `type` is `command`, `command` is `python` with the path of `scripts/forge-statusline.py`, `refreshInterval` is `30`. |

`python scripts/forge-statusline.py --on` writes the `statusLine` key and `--off` removes it. Every other key stays. A status line of the user's own is left and reported; `--on --replace` replaces it. The script's `--settings` option names another file in place of this one.

### `CLAUDE.local.md`

Gitignored, at the engine root, made from `templates/CLAUDE.local.md` and filled by `/setup`. It holds instance facts, one line each:

- `Principal`: the role of the person whose thinking is forged, not a name.
- `Conversation language`: the language the working conversation runs in. The language of the documents follows the project, not this line.
- `Author`: the principal's short handle, the author of every history record he decides.

## Files of a project

### `.gitignore` of a project

Copied from `templates/gitignore` by `/new-project` as it stands.

- `ledger.md`: the ledger, the file of state made when it is read, never kept in git.
- `~$*`: the lock files of an open Office document.
- The noise of macOS, Linux and Windows, the same list as in the engine's file.

### `.gitattributes` of a project

Copied from `templates/gitattributes`. It is the template of a project's file, apart from the engine's own.

| Pattern | Setting | Meaning |
|---|---|---|
| `*` | `text=auto` | Line endings are normalised. |
| `renders/**` | `merge=ours` | Derived; taken as `ours` at a merge. |
| `/README.md`, `/RELEASE-NOTES.md`, `/CONTRIBUTING.md` | `merge=ours` | Derived root files, anchored with a leading slash. |
| `docs/**` | `merge=ours` | The documentation. |
| `published/*.md` | `merge=ours` | The companions of the published files. |
| `published/*.pptx`, `published/*.docx` | `binary` | The published files, never merged. |

### `project.md`

The project file, written once when the project is created (or migrated), never by a round of work. It is read wherever the kind or the language of a project is needed. The front-matter holds:

| Field | Holds |
|---|---|
| `project` | The slug of the project. |
| `kind` | `thought` or `library`. |
| `language` | The language of the chain's artefacts, an ISO 639-1 code; `en` in the template. |
| `fixture` | `true` on a test fixture only; absent elsewhere. |

## Configuration outside the engine

`/setup` writes the global git configuration only on the user's word and only through `scripts/forge-config.py`, which goes through `git config --global`, so that the change lands in the file git itself reads. Run bare, the script reports and changes nothing. A key that carries another value is reported and left, unless `--replace` is given for an identity. The script needs git 2.36 or newer.

| Call | Writes |
|---|---|
| `--identity <host> <name> <email>` | Two stanzas, `includeIf.hasconfig:remote.*.url:https://<host>/**.path` and `includeIf.hasconfig:remote.*.url:git@<host>:*/**.path`, each with the value `.gitconfig-<host>`, a path relative to the global file. Then the identity file `.gitconfig-<host>` beside the global file, with `user.name` and `user.email`, where it is missing. |
| `--guard` | `user.useConfigOnly` set to `true`, so that a repository on a host with no stanza fails instead of taking a default identity. It takes effect only once no global `user.name` or `user.email` remains; `--unset-identity` removes them. |
| `--register` | The merge driver `ours` and the settings it needs: `merge.ours.driver` is `true`, `merge.renormalize` is `true`, `rebase.backend` is `merge` (the apply backend ignores drivers) and `rerere.enabled` is `true`. |
| `--register --zdiff3` | The same, plus `merge.conflictStyle` set to `zdiff3`. |

The registration and the guard hold for every repository the configuration serves. Where git reads a different global file in each place (a network home and a local profile, for example), the configuration is made once in each.

## See also

- [Set up the forge](../start/setup.md): the command that fills the instance files.
- [How the rules are held](../about/how-the-rules-are-held.md): why the deny rules and the hooks exist.
- [Persistence in git](../about/persistence-in-git.md): what the merge driver `ours` and the git hook are for.
- [Working together on one project](../about/working-together.md): what the attributes do at a merge.
- [Projects and the engine](../about/projects-and-the-engine.md): why `projects/` is gitignored but for its README.
- [The tests](../about/the-tests.md): what the test configuration serves.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
