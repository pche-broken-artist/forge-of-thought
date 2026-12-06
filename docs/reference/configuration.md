---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 721318ab2e2bc2b7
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
  - .claude/reference/development.md#GitHub
  - projects/forge/40-solution-design.md#SOL.1030
  - CLAUDE.md#What this workspace is
---

# Configuration

This page lists the files that configure an instance of the forge and
a project, and what each one holds, field by field. It is for the user
who sets up an instance and for the extender who changes how one
behaves. An instance is one installation of the engine; the principal
is the person whose thinking is being forged.

## The files at a glance

| File | Shared in git | Configures |
| --- | --- | --- |
| `.claude/settings.json` | yes | permissions and hooks of the engine |
| `.claude/settings.local.json` | no | the session model and the status line |
| `CLAUDE.local.md` | no | the instance facts |
| `.gitignore` of the engine | yes | what the engine never tracks |
| `.gitignore` of a project | yes, in the project | what a project never tracks |
| `.gitattributes` of the engine | yes | how derived files merge |
| `.gitattributes` of a project | yes, in the project | how a project's files merge |
| `project.md` | yes, in the project | slug, kind, language of a project |
| `pytest.ini` | yes | how the tests run |
| the global git configuration | outside the engine | identity, guard, merge driver |

[Set up the forge](../start/setup.md) is the command that fills the
instance files. Why the permission rules and the hooks exist, and what
may run without asking, is told in [How the rules are held](../about/how-the-rules-are-held.md).

## `.claude/settings.json`

The shared settings of Claude Code for the engine, the same for every
instance.

- `attribution`
  - `commit`: an empty string, so that a commit carries no trailer.
  - `sessionUrl`: `false`. A session is one run of Claude Code.
- `permissions.allow`
  - `Bash(python scripts/*)`: lets the scripts run on the Bash tool.
  - `PowerShell(python scripts/*)`: the same on the PowerShell tool.
- `permissions.deny`
  - `Read(~/.ssh/**)`: no read of the SSH folder.
  - `Read(~/.aws/**)`: no read of the AWS folder.
- `hooks.UserPromptSubmit`: runs `scripts/hook-walkthrough.py` through
  `python` when the principal sends a message.
- `hooks.PreToolUse`, one entry for the Bash and the PowerShell tool,
  running these through `python` in this order:
  - `scripts/hook-git.py`
  - `scripts/hook-scripts.py`: puts a script to the principal that is
    outside `scripts/`, untracked or changed since the last commit.

A developer on Windows may deny the PowerShell tool on their own
machine in `.claude/settings.local.json`; the shared settings never do.

## `.claude/settings.local.json`

Gitignored and created by `/setup`. A key of it that the engine uses:

- `model`: the session model. `/setup` writes the strongest model the
  account lists.
- `statusLine`: present where the forge's status line is switched on.
  `python scripts/forge-statusline.py --on` writes it, `--off` removes
  it, and a status line of the user's own is replaced only with
  `--replace`. `--settings <file>` names another file.
- `permissions.deny` with `"PowerShell"`: the place where a developer
  may take the PowerShell tool away.

## `CLAUDE.local.md`

Gitignored, made from `templates/CLAUDE.local.md` and filled by
`/setup`. It holds three lines:

- `Principal`: the role, whose thinking is being forged.
- `Conversation language`: the language the principal talks in.
- `Author`: the principal's short handle, the author of every record
  the principal decides.

## `.gitignore` of the engine

- The instance files: `.claude/settings.local.json` and
  `/CLAUDE.local.md`.
- `projects/*` whole, but for the directory's own `projects/README.md`.
  Why: [Projects and the engine](../about/projects-and-the-engine.md).
- The noise of the operating systems: macOS, Linux and Windows files.
- The Office lock files: `~$*`.
- The caches of Python's tools: `__pycache__/`, `*.py[cod]`,
  `.pytest_cache/`, `.venv/`, `venv/`, `.mypy_cache/`, `.ruff_cache/`,
  `.coverage`, `htmlcov/`.

## `.gitignore` of a project

Copied from `templates/gitignore` when a project is created.

- `ledger.md`: the ledger, the file of a project's state, made at read
  time and never in git.
- The Office lock files and the noise of the operating systems, as in
  the engine's.

## `.gitattributes` of the engine

Its own list, not a copy of the template, since its derived files lie
at its root. What the attributes do at a merge is told in
[Working together on one project](../about/working-together.md).

- `* text=auto`: line endings are normalised.
- `merge=ours`, the derived file taken as the branch's own at a merge
  and made again:
  - `/README.md`
  - `/RELEASE-NOTES.md`
  - `/CONTRIBUTING.md`
  - `docs/**`

## `.gitattributes` of a project

Copied from `templates/gitattributes`.

- `* text=auto`: line endings are normalised.
- `merge=ours`:
  - `renders/**`
  - `/README.md`, `/RELEASE-NOTES.md`, `/CONTRIBUTING.md`
  - `docs/**`
  - `published/*.md`
- `binary`, never merged: `published/*.pptx` and `published/*.docx`.

What the merge driver `ours` is and what the git hook is for:
[Persistence in git](../about/persistence-in-git.md).

## `project.md`

The project file, at the root of a project, written once when the
project is created. Its front-matter:

- `project`: the slug.
- `kind`: `thought` or `library`.
- `language`: the language of the chain's artefacts, as an ISO 639-1
  code, `en` when the file is absent.
- `fixture`: `true` on a test fixture, absent otherwise.

## `pytest.ini`

Section `[pytest]`; the tests run from the engine root with
`python -m pytest`. What they serve: [The tests](../about/the-tests.md).

- `testpaths = tests`: where the tests lie.
- `pythonpath = scripts`: puts `scripts/` on the import path, so that
  the shared modules import directly.

## Configuration outside the engine

`/setup` writes it, on the user's word, only through
`python scripts/forge-config.py`, which goes through
`git config --global`, so the change lands in the global file git
itself reads. Run bare, the script shows what is there and changes
nothing. A key that already carries a value is reported and left.

Identity per host, written by `--identity <host> <name> <email>`:

- Two stanzas of the global file:
  - `includeIf "hasconfig:remote.*.url:https://<host>/**"`
  - `includeIf "hasconfig:remote.*.url:git@<host>:*/**"`
- Each stanza carries `path = .gitconfig-<host>`, a path relative to the
  global file.
- An identity file `.gitconfig-<host>` beside the global file, with
  `[user]` holding `name` and `email`.
- `--replace` rewrites a stanza or an identity that differs.

The guard, written by `--guard`:

- `user.useConfigOnly = true`: a repository on a host with no stanza
  fails aloud instead of taking a default identity.
- It bites only once no global `user.name` or `user.email` is left;
  `--unset-identity` removes them.

The registration of the merge driver `ours`, written by `--register`:

- `merge.ours.driver = true`
- `merge.renormalize = true`
- `rebase.backend = merge`: the apply backend ignores drivers.
- `rerere.enabled = true`: a convenience.
- `merge.conflictStyle = zdiff3`, only with `--zdiff3`.

These keys hold for every repository the configuration serves. The
script needs Python 3.8 or newer and git 2.36 or newer.

## See also

- [Set up the forge](../start/setup.md): the command that fills the instance files.
- [How the rules are held](../about/how-the-rules-are-held.md): why the deny rules, the allow rules and the hooks exist, and what may run without asking.
- [Persistence in git](../about/persistence-in-git.md): what the merge driver `ours` and the git hook are for.
- [Working together on one project](../about/working-together.md): what the attributes do at a merge.
- [Projects and the engine](../about/projects-and-the-engine.md): why `projects/` is gitignored but for its README.
- [The tests](../about/the-tests.md): what the test configuration serves.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
