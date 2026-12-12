---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: da4041f1cee0e9fa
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
  - scripts/hook-scripts.py
  - scripts/hook-shell.py
  - .claude/reference/development.md#GitHub
  - projects/forge/40-solution-design.md#SOL.1030
  - CLAUDE.md#What this workspace is
---

# Configuration

This page lists the files that configure an instance of the forge and
a project, and what each holds, field by field. It is for the user who
wants to know what a file is for and for the extender who changes one.
An instance is one installation of the forge. The principal is the
person whose thinking is forged. Terms of the forge are in the
[Glossary](glossary.md).

## Overview

| File | Shared | Holds |
|------|--------|-------|
| `.claude/settings.json` | yes | attribution, permission rules, hooks |
| `.claude/settings.local.json` | no | the session model, the status line |
| `CLAUDE.local.md` | no | the principal, the language, the author handle |
| `.gitignore` of the engine | yes | what the engine's repository leaves out |
| `.gitignore` of a project | yes | what a project's repository leaves out |
| `.gitattributes` of the engine | yes | the ways of merging by path |
| `.gitattributes` of a project | yes | the ways of merging by path |
| `project.md` | yes | slug, kind, language, fixture flag |
| `pytest.ini` | yes | how the tests run |
| the global git configuration | no | identity per host, guard, merge driver |

[Set up the forge](../start/setup.md) is the command that fills the
instance files and the global git configuration.

## `.claude/settings.json`

The shared settings of the engine, in git. Why these rules and hooks
exist is told in [How the rules are held](../about/how-the-rules-are-held.md).

`attribution`
- `commit`: an empty string, so that a commit carries no trailer.
- `sessionUrl`: `false`.

`permissions.allow`
- `Bash(python scripts/*)`: a script of the forge runs on the Bash
  tool without a prompt.
- `PowerShell(python scripts/*)`: the same on the PowerShell tool.

`permissions.deny`
- `Read(~/.ssh/**)`
- `Read(~/.aws/**)`

`hooks`, each run through `python` with the script under
`${CLAUDE_PROJECT_DIR}/scripts/`:

| Event | Matcher | Script, in this order | What it does |
|-------|---------|-----------------------|--------------|
| `UserPromptSubmit` | none | `hook-walkthrough.py` | runs before each prompt of the principal |
| `PreToolUse` | `Bash\|PowerShell` | `hook-git.py` | judges a call of git |
| `PreToolUse` | `Bash\|PowerShell` | `hook-scripts.py` | asks for a script that is outside `scripts/` or not in git as committed |
| `PreToolUse` | `Bash\|PowerShell` | `hook-shell.py` | lets a shell run a script of the forge or read git, and refuses the rest |

## `.claude/settings.local.json`

Local to one machine and gitignored, so it is never shared.

- `model`: the session model. `/setup` creates the file with it.
- `statusLine`: the forge's status line, present where it is switched
  on. `python scripts/forge-statusline.py --on` writes it and
  `--off` removes it. A status line of the user's own is left unless
  `--replace` is given. The other keys of the file are never touched.
- `permissions.deny`: a developer may add `"PowerShell"` here to take
  the PowerShell tool away on their own machine. The shared settings
  never do.

## `CLAUDE.local.md`

Gitignored, at the engine root, made by `/setup` from
`templates/CLAUDE.local.md`. It holds the facts of one instance and
never reaches a page or a report.

- `Principal`: the role of the principal, whose thinking is forged.
- `Conversation language`: the language the working conversation runs
  in. The language of the documents follows the project file.
- `Author`: the principal's short handle, the author of every history
  record he decides.

## `.gitignore` of the engine

- `.claude/settings.local.json` and `/CLAUDE.local.md`: the instance
  files.
- `projects/*` whole, but for `!projects/README.md`: every project is
  a repository of its own, so the engine tracks only the README of the
  directory. Why is told in
  [Projects and the engine](../about/projects-and-the-engine.md).
- Noise of the operating systems: macOS, Linux and Windows files such
  as `.DS_Store`, `*~` and `Thumbs.db`.
- Office lock files: `~$*`.
- Caches of Python's tools: `__pycache__/`, `*.py[cod]`,
  `.pytest_cache/`, `.venv/`, `venv/`, `.mypy_cache/`, `.ruff_cache/`,
  `.coverage`, `htmlcov/`.

## `.gitignore` of a project

Copied as it stands from `templates/gitignore` when a project is made.

- `ledger.md`: the ledger is made at read time and never in git.
- `~$*`: Office lock files.
- Noise of the operating systems, the same list as the engine's.

## `.gitattributes`

What the attributes do at a merge is told in
[Working together on one project](../about/working-together.md).
The merge driver `ours` they name is told in
[Persistence in git](../about/persistence-in-git.md).

Engine, its own list of derived files at its root:

| Pattern | Attribute |
|---------|-----------|
| `*` | `text=auto` |
| `/README.md` | `merge=ours` |
| `/RELEASE-NOTES.md` | `merge=ours` |
| `/CONTRIBUTING.md` | `merge=ours` |
| `docs/**` | `merge=ours` |

Project, from `templates/gitattributes`:

| Pattern | Attribute |
|---------|-----------|
| `*` | `text=auto` |
| `renders/**` | `merge=ours` |
| `/README.md` | `merge=ours` |
| `/RELEASE-NOTES.md` | `merge=ours` |
| `/CONTRIBUTING.md` | `merge=ours` |
| `docs/**` | `merge=ours` |
| `published/*.md` | `merge=ours` |
| `published/*.pptx` | `binary` |
| `published/*.docx` | `binary` |

The three root files are anchored with a slash, so that the pattern
does not match a file of the same name at another depth.

## `project.md`

The project file, at the root of a project, written once when the
project is created. It is front-matter only.

- `project`: the slug of the project.
- `kind`: `thought` or `library`.
- `language`: the language of the chain's artefacts, an ISO 639-1
  code. English where the file is absent.
- `fixture`: `true` in a project that is a test fixture, absent
  otherwise.

## `pytest.ini`

What the tests serve is told in [The tests](../about/the-tests.md).

- `testpaths = tests`: the tests lie in `tests/`.
- `pythonpath = scripts`: the scripts are on the import path, so the
  shared modules import directly. A script with a hyphen in its name
  is loaded through the `load_script` fixture of `tests/conftest.py`.

The tests run from the engine root with `python -m pytest`.

## Configuration outside the engine

The global git configuration is git's own. `/setup` writes it only
through `scripts/forge-config.py`, on the user's word, and every
read and write goes through `git config --global`, so the change lands
in the file git itself reads. Run bare, the script shows the state and
changes nothing. A key that already carries the value is left. A key
that carries another value is reported and left, unless `--replace`
is given for an identity. Where git reads another global file in
another place, the configuration is made once in each place.

### Identity per host

`python scripts/forge-config.py --identity <host> <name> <email>`

Two stanzas per host, in the global file:

- `includeIf "hasconfig:remote.*.url:https://<host>/**"`, with
  `path = .gitconfig-<host>`
- `includeIf "hasconfig:remote.*.url:git@<host>:*/**"`, with
  `path = .gitconfig-<host>`

The path is relative to the global file, so the identity file lies
beside it. That file, `.gitconfig-<host>`, holds `[user]` with `name`
and `email`, and is written where it is missing. It needs git 2.36 or
newer. A stanza with another path and a file with another name or
e-mail are reported and left until `--replace`.

### The guard

`python scripts/forge-config.py --guard`

- `user.useConfigOnly = true`: a repository on a host with no stanza
  fails aloud instead of taking a default identity.

The guard bites only once no global `user.name` or `user.email` is
left. `--unset-identity` removes them.

### The merge driver `ours`

`python scripts/forge-config.py --register`

- `merge.ours.driver = true`
- `merge.renormalize = true`
- `rebase.backend = merge`: the apply backend ignores merge drivers.
- `rerere.enabled = true`: a convenience.

`--zdiff3` adds `merge.conflictStyle = zdiff3`. These keys hold for
every repository the configuration serves.

## See also

- [Set up the forge](../start/setup.md): the command that fills the instance files.
- [How the rules are held](../about/how-the-rules-are-held.md): why the deny rules, the allow rules and the hooks exist, and what may run without asking.
- [Persistence in git](../about/persistence-in-git.md): what the merge driver `ours` and the git hook are for.
- [Working together on one project](../about/working-together.md): what the attributes do at a merge.
- [Projects and the engine](../about/projects-and-the-engine.md): why `projects/` is gitignored but for its README.
- [The tests](../about/the-tests.md): what the test configuration serves.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
