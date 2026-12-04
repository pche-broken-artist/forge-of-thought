---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: aab8095fff6c3dd7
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

This page lists the files that configure an instance of the forge and
a project, and what each holds, field by field. It is for the user who
sets up a machine and for the extender who changes a file. The
instance is one installation of the forge. The principal is the person
whose thinking is being forged. Terms of the forge are in the
[Glossary](glossary.md).

## Overview

| File | Where | In git | Filled by |
|---|---|---|---|
| `.claude/settings.json` | engine | yes | shipped |
| `.claude/settings.local.json` | engine | no | `/setup` |
| `CLAUDE.local.md` | engine root | no | `/setup` |
| `.gitignore` | engine root | yes | shipped |
| `.gitignore` | project root | yes | copied from `templates/gitignore` |
| `.gitattributes` | engine root | yes | shipped |
| `.gitattributes` | project root | yes | copied from `templates/gitattributes` |
| `project.md` | project root | yes | `/new-project` |
| `pytest.ini` | engine root | yes | shipped |
| global git configuration | outside the engine | not a file of the engine | `/setup`, through `scripts/forge-config.py` |

The command that fills the instance files is described in
[Set up the forge](../start/setup.md).

## `.claude/settings.json`

The settings shared by every instance. Claude Code is Anthropic's
agent for the command line; it reads this file at launch.

| Key | Value | What it does |
|---|---|---|
| `attribution.commit` | empty string | adds no trailer to a commit message |
| `attribution.sessionUrl` | `false` | adds no session link |
| `permissions.deny` | `Read(~/.ssh/**)` | Claude may not read the SSH folder |
| `permissions.deny` | `Read(~/.aws/**)` | Claude may not read the AWS folder |
| `permissions.deny` | `PowerShell(git *)` | Claude may not run git in the other shell tool |
| `hooks.UserPromptSubmit` | command `python`, argument `${CLAUDE_PROJECT_DIR}/scripts/hook-walkthrough.py` | runs at every prompt |
| `hooks.PreToolUse` | matcher `Bash`, command `python`, argument `${CLAUDE_PROJECT_DIR}/scripts/hook-git.py` | runs before every Bash tool call |

The hooks are run through `python`, which must be on the path. Why the
deny rules and the hooks exist is in
[How the rules are held](../about/how-the-rules-are-held.md). What the
git hook is for is in [Persistence in git](../about/persistence-in-git.md).

## `.claude/settings.local.json`

The settings of one machine. The file is gitignored. `/setup` creates
it if it is missing.

| Key | Holds |
|---|---|
| `model` | the session model |
| `statusLine` | the forge's status line, present only where it is switched on |

The `statusLine` key is written by
`python scripts/forge-statusline.py --on` and removed by `--off`. Every
other key stays as it is. A status line of the user's own is left and
reported unless `--replace` is given with `--on`. `--settings <file>`
names another settings file. The key it writes is an object with these
fields:

| Field | Holds |
|---|---|
| `type` | `command` |
| `command` | `python` run on `scripts/forge-statusline.py`, by its absolute path |
| `refreshInterval` | `30` |

## `CLAUDE.local.md`

The instance facts, at the engine root. The file is gitignored and is
made from `templates/CLAUDE.local.md`. It never holds a project
fact, and the language the documents follow is not set here.

| Line | Holds |
|---|---|
| `Principal` | the role of the principal, whose thinking is being forged |
| `Conversation language` | the language the principal talks in |
| `Author` | the principal's short handle, the author of every record he decides |

## `.gitignore` of the engine

| Entry | Ignores |
|---|---|
| `.claude/settings.local.json` | the settings of one machine |
| `/CLAUDE.local.md` | the instance facts |
| `projects/*`, with `!projects/README.md` | every project, but for the README of the directory |
| macOS noise | `.DS_Store`, `.AppleDouble`, `.LSOverride`, `._*`, `.DocumentRevisions-V100`, `.fseventsd`, `.Spotlight-V100`, `.TemporaryItems`, `.Trashes`, `.apdisk`, `*.icloud` |
| Linux noise | `*~`, `.fuse_hidden*`, `.directory`, `.Trash-*`, `.nfs*` |
| Windows noise | `Thumbs.db`, `Thumbs.db:encryptable`, `ehthumbs.db`, `ehthumbs_vista.db`, `[Dd]esktop.ini`, `$RECYCLE.BIN/` |
| `~$*` | the lock files of an open Office document |
| Python caches | `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.venv/`, `venv/`, `.mypy_cache/`, `.ruff_cache/`, `.coverage`, `htmlcov/` |

The pattern is `projects/*` and not `projects/`, so that the README
can be re-included. Why `projects/` is ignored is in
[Projects and the engine](../about/projects-and-the-engine.md).

## `.gitignore` of a project

Copied from `templates/gitignore` as it stands.

| Entry | Ignores |
|---|---|
| `ledger.md` | the ledger, which is made at read time and never kept in git |
| `~$*` | the lock files of an open Office document |
| macOS, Linux and Windows noise | the same entries as in the engine's file |

## `.gitattributes` of the engine

The engine has its own list. It is not a copy of the template, because
its derived files lie at its root.

| Pattern | Attribute | Meaning |
|---|---|---|
| `*` | `text=auto` | line endings are normalised |
| `/README.md` | `merge=ours` | taken as `ours` at a merge |
| `/RELEASE-NOTES.md` | `merge=ours` | taken as `ours` at a merge |
| `/CONTRIBUTING.md` | `merge=ours` | taken as `ours` at a merge |
| `docs/**` | `merge=ours` | taken as `ours` at a merge |

The three root files are anchored with a leading slash. A bare name
matches at every depth and, with `core.ignorecase`, in every case.

## `templates/gitattributes`

The template a project's own `.gitattributes` is copied from.

| Pattern | Attribute | Meaning |
|---|---|---|
| `*` | `text=auto` | line endings are normalised |
| `renders/**` | `merge=ours` | taken as `ours` at a merge |
| `/README.md` | `merge=ours` | anchored, taken as `ours` |
| `/RELEASE-NOTES.md` | `merge=ours` | anchored, taken as `ours` |
| `/CONTRIBUTING.md` | `merge=ours` | anchored, taken as `ours` |
| `docs/**` | `merge=ours` | taken as `ours` at a merge |
| `published/*.md` | `merge=ours` | taken as `ours` at a merge |
| `published/*.pptx` | `binary` | never merged |
| `published/*.docx` | `binary` | never merged |

What the attributes do at a merge is in
[Working together on one project](../about/working-together.md). The
merge driver `ours` is registered through the global configuration
below.

## `project.md`

The file of a project, at its root. It is written once, when the
project is created, and merged as text.

| Field | Holds |
|---|---|
| `project` | the slug |
| `kind` | `thought` or `library` |
| `language` | the language of the chain's artefacts, an ISO 639-1 code (`en` in the template) |
| `fixture` | `true` in a project that is a test fixture; absent otherwise |

## `pytest.ini`

The tests are run from the engine root with `python -m pytest`.

| Key | Value | Meaning |
|---|---|---|
| `testpaths` | `tests` | where the tests lie |
| `pythonpath` | `scripts` | the shared modules import directly |

A script with a hyphen in its name is loaded through the `load_script`
fixture of `tests/conftest.py`. What the configuration serves is in
[The tests](../about/the-tests.md).

## The configuration outside the engine

`/setup` writes the global git configuration only through
`scripts/forge-config.py`, and only on the user's word. Every read and
write goes through `git config --global`, so it lands in the file git
itself reads. The script names no path to that file. A key that
already carries a value is reported and left. The script needs
Python 3.8 or newer and git 2.36 or newer. Run bare, it shows the
state and changes nothing.

### Identity per host

Written by `python scripts/forge-config.py --identity <host> <name>
<email>`. It writes two stanzas and an identity file.

| Written | Key or file | Holds |
|---|---|---|
| stanza for HTTPS | `includeIf.hasconfig:remote.*.url:https://<host>/**.path` | `.gitconfig-<host>` |
| stanza for SSH | `includeIf.hasconfig:remote.*.url:git@<host>:*/**.path` | `.gitconfig-<host>` |
| identity file | `.gitconfig-<host>`, beside the global file | `user.name` and `user.email` |

The path in a stanza is relative to the global file. A stanza with
another path and an identity file with another name or e-mail are
reported and left. `--replace` rewrites them.

### The guard

Written by `--guard`.

| Key | Value | Meaning |
|---|---|---|
| `user.useConfigOnly` | `true` | a repository with no identity of its own fails instead of taking a default |

The guard bites only once no global `user.name` or `user.email` is
left. `--guard --unset-identity` removes them.

### Registration of the merge driver `ours`

Written by `--register`. The settings hold for every repository the
configuration serves.

| Key | Value | Meaning |
|---|---|---|
| `merge.ours.driver` | `true` | the driver `ours` itself |
| `merge.renormalize` | `true` | merges renormalise line endings |
| `rebase.backend` | `merge` | the apply backend ignores drivers |
| `rerere.enabled` | `true` | a convenience: git reuses recorded resolutions |
| `merge.conflictStyle` | `zdiff3` | only with `--zdiff3` |

Where git reads another global file in each place (a network home and
a local profile), the configuration is made once in each. What the
driver and the hook are for is in
[Persistence in git](../about/persistence-in-git.md).

## See also

- [Set up the forge](../start/setup.md): the command that fills the instance files.
- [How the rules are held](../about/how-the-rules-are-held.md): why the deny rules and the hooks exist.
- [Persistence in git](../about/persistence-in-git.md): what the merge driver `ours` and the git hook are for.
- [Working together on one project](../about/working-together.md): what the attributes do at a merge.
- [Projects and the engine](../about/projects-and-the-engine.md): why `projects/` is gitignored but for its README.
- [The tests](../about/the-tests.md): what the test configuration serves.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
