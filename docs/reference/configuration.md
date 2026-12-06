---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 79c31bf6f64a8cf2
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

This page lists the files that configure an instance of the forge and a project, and what each file holds, field by field. It is for the user who sets the forge up and for the extender who changes how it behaves. An instance is one installation of the engine on one machine. The principal is the person whose thinking is being forged. A session is one run of Claude Code.

The files that fill the instance are written by [Set up the forge](../start/setup.md). Terms are in the [Glossary](glossary.md).

## The files at a glance

| File | Shared in git | What it configures |
|---|---|---|
| `.claude/settings.json` | yes | attribution, deny rules, the two hooks |
| `.claude/settings.local.json` | no | the session model, the status line |
| `CLAUDE.local.md` | no | the principal, the conversation language, the author handle |
| `.gitignore` of the engine | yes | what the engine repository never tracks |
| `.gitignore` of a project | yes | what a project repository never tracks |
| `.gitattributes` of the engine | yes | how its derived files merge |
| `.gitattributes` of a project | yes | how a project's derived files merge |
| `project.md` | yes | the slug, kind and language of a project |
| `pytest.ini` | yes | how the tests run |
| the global git configuration | outside the engine | identity per host, guard, merge driver |

## `.claude/settings.json`

The shared settings of Claude Code for the engine. Why the rules and the hooks exist is told in [How the rules are held](../about/how-the-rules-are-held.md).

| Key | Value | Meaning |
|---|---|---|
| `attribution.commit` | empty string | a commit carries no trailer naming Claude |
| `attribution.sessionUrl` | `false` | no session link is added |
| `permissions.deny` | `Read(~/.ssh/**)` | Claude may not read the SSH folder |
| `permissions.deny` | `Read(~/.aws/**)` | Claude may not read the AWS folder |
| `permissions.deny` | `PowerShell(git *)` | git is closed in the other shell tool, as the git hook covers the Bash tool only |
| `hooks.UserPromptSubmit` | `python scripts/hook-walkthrough.py` | runs at every prompt of the principal |
| `hooks.PreToolUse`, matcher `Bash` | `python scripts/hook-git.py` | runs before every Bash tool call |

Both hooks are of type `command`. The command is `python`, the script is its argument, and the path starts at `${CLAUDE_PROJECT_DIR}`.

## `.claude/settings.local.json`

Gitignored. It holds the settings of one machine. It is created by `/setup`.

| Key | Meaning |
|---|---|
| `model` | the session model, the model the session and the isolated reviewers run on; changed with `/model` or by editing the file |
| `statusLine` | the forge's status line, present only where it is switched on |

The `statusLine` key is written by `python scripts/forge-statusline.py --on` and removed by `--off`. The script leaves every other key. A status line of the user's own is left and reported, and `--on --replace` puts the forge's in its place. The script reads another file when `--settings <file>` names one.

The key it writes has these fields:

| Field | Value |
|---|---|
| `type` | `command` |
| `command` | `python` and the path of `scripts/forge-statusline.py` |
| `refreshInterval` | `30` |

## `CLAUDE.local.md`

Gitignored, at the engine root. It is made by `/setup` from `templates/CLAUDE.local.md` and holds three lines.

| Line | Holds |
|---|---|
| Principal | the role of the person whose thinking is being forged |
| Conversation language | the language the principal talks in |
| Author | the principal's short handle, the author of every record he decides |

The language of the documents is not set here. It is the `language` of the project file.

## `.gitignore` of the engine

| Entry | What it keeps out of git |
|---|---|
| `.claude/settings.local.json` | the settings of one machine |
| `/CLAUDE.local.md` | the instance facts |
| `projects/*`, with `!projects/README.md` | every project, but for the README of the directory |
| macOS, Linux and Windows noise | `.DS_Store`, `*~`, `Thumbs.db` and the like |
| `~$*` | the lock files of open Office documents |
| `__pycache__/`, `*.py[cod]`, `.pytest_cache/`, `.venv/`, `venv/`, `.mypy_cache/`, `.ruff_cache/`, `.coverage`, `htmlcov/` | the caches and environments of Python's tools |

The pattern is `projects/*` and not `projects/`, so that the re-include of the README works. Why a project is a repository of its own is told in [Projects and the engine](../about/projects-and-the-engine.md).

## `.gitignore` of a project

It is copied from `templates/gitignore` when a project is created, as it stands.

| Entry | What it keeps out of git |
|---|---|
| `ledger.md` | the ledger, the file of state made at read time |
| `~$*` | the lock files of open Office documents |
| macOS, Linux and Windows noise | the same list as the engine's |

## `.gitattributes` of the engine

The engine has its own list. It is not a copy of the template, because its derived files lie at the root. The attribute `merge=ours` takes the engine's own side at a merge, and the file is made again afterwards. What this does at a merge is told in [Working together on one project](../about/working-together.md).

| Pattern | Attribute |
|---|---|
| `*` | `text=auto` |
| `/README.md` | `merge=ours` |
| `/RELEASE-NOTES.md` | `merge=ours` |
| `/CONTRIBUTING.md` | `merge=ours` |
| `docs/**` | `merge=ours` |

The three root files are anchored with a slash, because a bare name matches at every depth.

## `.gitattributes` of a project

It is copied from `templates/gitattributes`.

| Pattern | Attribute |
|---|---|
| `*` | `text=auto` |
| `renders/**` | `merge=ours` |
| `/README.md`, `/RELEASE-NOTES.md`, `/CONTRIBUTING.md` | `merge=ours` |
| `docs/**` | `merge=ours` |
| `published/*.md` | `merge=ours` |
| `published/*.pptx`, `published/*.docx` | `binary`, never merged |

## `project.md`

The file of one project, written once when the project is created. It is front-matter only.

| Field | Holds |
|---|---|
| `project` | the slug of the project |
| `kind` | `thought` or `library` |
| `language` | the language of the chain's artefacts, as an ISO 639-1 code; `en` in the template |
| `fixture` | `true` for a fixture project of the tests, absent otherwise |

## `pytest.ini`

How the tests run, from the engine root with `python -m pytest`. What the tests serve is told in [The tests](../about/the-tests.md).

| Key | Value | Meaning |
|---|---|---|
| `testpaths` | `tests` | where the tests lie |
| `pythonpath` | `scripts` | the shared modules import directly |

## The configuration outside the engine

`/setup` changes one thing outside the engine, the global git configuration, and only through `scripts/forge-config.py`, on the user's word. It goes through `git config --global`, so it lands in the file git itself reads. The script needs git 2.36 or newer. A key that already carries the value asked is left. A key that carries another value is reported and left. What the git settings are for is told in [Persistence in git](../about/persistence-in-git.md).

Run bare, the script changes nothing. It shows the file git reads, the registration, the guard, a global identity and the identity stanzas.

### Identity per host

`python scripts/forge-config.py --identity <host> <name> <email>` writes two stanzas for one host and an identity file beside the global file.

| Key | Value |
|---|---|
| `includeIf "hasconfig:remote.*.url:https://<host>/**"` `.path` | `.gitconfig-<host>` |
| `includeIf "hasconfig:remote.*.url:git@<host>:*/**"` `.path` | `.gitconfig-<host>` |
| `user.name`, in `.gitconfig-<host>` | the name given |
| `user.email`, in `.gitconfig-<host>` | the e-mail given |

The path is relative to the global file, so the identity file lies beside it. A stanza with another path and an identity file with another name or e-mail are reported and left. `--replace` rewrites them.

### The guard

`python scripts/forge-config.py --guard` sets `user.useConfigOnly` to `true`. A repository on a host with no stanza then fails aloud instead of taking a default identity. The guard bites only once no global `user.name` or `user.email` is left. `--unset-identity` removes them.

### The merge driver `ours`

`python scripts/forge-config.py --register` sets these keys. They hold for every repository the configuration serves.

| Key | Value | Meaning |
|---|---|---|
| `merge.ours.driver` | `true` | registers the driver that `merge=ours` names |
| `merge.renormalize` | `true` | merges after line endings are normalised |
| `rebase.backend` | `merge` | the apply backend ignores merge drivers |
| `rerere.enabled` | `true` | git reuses recorded conflict resolutions, a convenience |

`--zdiff3`, with `--register`, adds `merge.conflictStyle` set to `zdiff3`.

## See also

- [Set up the forge](../start/setup.md): the command that fills the instance files.
- [How the rules are held](../about/how-the-rules-are-held.md): why the deny rules and the hooks exist.
- [Persistence in git](../about/persistence-in-git.md): what the merge driver `ours` and the git hook are for.
- [Working together on one project](../about/working-together.md): what the attributes do at a merge.
- [Projects and the engine](../about/projects-and-the-engine.md): why `projects/` is gitignored but for its README.
- [The tests](../about/the-tests.md): what the test configuration serves.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
