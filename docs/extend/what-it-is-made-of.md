---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 49ac7ab676f0a11e
inputs:
  - .claude/reference/repository-layout.md
  - CLAUDE.md#Repository layout
  - CLAUDE.md#Templates
  - CLAUDE.md#Portability
  - CLAUDE.md#The system's own project
  - tmp/README.md
  - projects/README.md
  - scripts/hook-walkthrough.py
  - projects/forge/10-intent.md#POS.1900
  - projects/forge/10-intent.md#POS.1920
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/40-solution-design.md#SOL.1050
  - projects/forge/40-solution-design.md#How the parts work together
  - projects/forge/40-solution-design.md#The instruction layer
  - projects/forge/40-solution-design.md#The commands
  - projects/forge/40-solution-design.md#SOL.0300
  - projects/forge/40-solution-design.md#SOL.0330
  - projects/forge/40-solution-design.md#SOL.0460
  - projects/forge/40-solution-design.md#SOL.0500
  - projects/forge/40-solution-design.md#SOL.0900
  - projects/forge/40-solution-design.md#Across the parts
  - .claude/settings.json
---

# What the forge is made of

The forge is not a program. It is a set of instruction files that
Claude Code (Anthropic's agent for the command line) reads, with
the deterministic work kept at its edge in Python scripts. This
page is for the extender: the person who changes or adds to the
forge and needs to know which file holds what, and when Claude
reads it. It names the files of the engine's root, shows the order
in which they come into play and traces one command through them.

## When to use it

Use this page before you change anything in the engine.
It tells you which file owns the thing you want to change.
It also tells you at which moment Claude reads that file.
How the change itself is made, recorded and released is described
in [Make a change to the forge](how-a-change-is-made.md).

## What you do

Find the thing you want to change in the table below and open the
file or directory its row names.
The full root of the engine, file by file, is in
[Repository layout](../reference/repository-layout.md).
Every term of the forge is explained in one line in the
[Glossary](../reference/glossary.md).

| Path | What it is | Loaded when |
|---|---|---|
| `CLAUDE.md` | The universal core: the roles, the prime directives, the working methods in short, the document kinds, the chain, the layout, persistence, versioning, the ID scheme, the reviewers, the ledger and the commands. | In every session and for every subagent. |
| `.claude/reference/` | What is read on demand: the table of commands, the table of ID prefixes, the layout of the engine's root, the layout of a project and of a library, and the index of the scripts (`scripts.md`). | The first four when the core's pointer to them applies; the index of the scripts when the per-prompt hook points at it. |
| `.claude/skills/<name>/SKILL.md` | One skill per command. The state files of `/forge` and the genre files of `/recipe` are supporting files of their skill. Five skills are not commands: the three reviewer contracts, the documentation contract and the walkthrough skill. | A command's skill when the command is invoked; a contract when an agent that names it is launched; the walkthrough skill when a walkthrough or an interview runs. |
| `.claude/agents/` | One file per critic lens, per challenger persona and per check, and the documentation's planner and writer. | When a command launches the agent as a subagent. |
| `.claude/settings.json` | The two hooks, and the deny rules: reading the two sensitive paths `~/.ssh/**` and `~/.aws/**`, and git in the other shell tool (`PowerShell(git *)`). | At the start of a session; the per-prompt hook then runs at every prompt, the git hook before every command of the Bash tool. |
| `templates/` | The canonical skeletons, the skeleton of the video player page among them. | When a file is made from one. |
| `scripts/` | The Python scripts and the modules they share, the two hooks among them; each script carries its help in its header. | When a step runs one. |
| `tests/`, `pytest.ini`, `.github/workflows/tests.yml` | The engine's tests with their fixture; how pytest runs them; the CI workflow that runs them. | By `/test`, and by CI at every push and pull request. |
| `.gitattributes` | The engine's own ways of merging its files by path, its derived files at the root. | By git at a merge. |
| `.mailmap` | Git's own mapping of the author's names in the history to one handle. | By git when it shows the history. |
| `tmp/` | The engine's working folder. | Written and read by the scripts and commands on the way to a result. |
| `projects/` | The projects of this installation, each a git repository of its own. | When a command works on a project. |
| `docs/` | The generated documentation; `docs/videos/` and `docs/articles/` are public folders, not part of the documentation. | Written by the documentation run. |
| `SECURITY.md`, `CODE_OF_CONDUCT.md` | The two fixed files of the root: the security policy and the code of conduct. | Never loaded; kept by hand on the principal's word. |

The principal is the person whose thinking is forged, and the final
authority on all content.
A session is one conversation with Claude Code.
A subagent is a separate run of Claude that sees only the files it
is given and never the working conversation.

To see every script and what it is for, type:

```
python scripts/forge-scripts.py
```

To print the whole header of one script without running it, give its
name:

```
python scripts/forge-scripts.py hook-walkthrough
```

### The files in more detail

**`CLAUDE.md`.**
It carries what must hold in every session and for every subagent.
A rule of one artefact is not here but in that artefact's
definition.

**`.claude/reference/`.**
The core names the table of commands, the table of prefixes and the
two layouts, each with the situation in which it is read.
The index of the scripts is made from the scripts' headers by
`python scripts/forge-scripts.py --write`, and nobody edits it.
`CLAUDE.md` carries nothing of it.
Claude comes to it by the per-prompt hook, which tells it to read the
page where it is not in the conversation yet, before anything else is
done.
An isolated agent is not reached by the hook.

**`.claude/skills/`.**
"Command" is the word for what you invoke by slash.
"Skill" names the file shape, commands and contracts alike.
The state files (`.claude/skills/forge/states/<state>.md`) and the
genre files (`.claude/skills/recipe/genres/<genre>.md`) are read by
path and registered as nothing.
The reviewer contracts are `critic-contract`, `challenger-contract`
and `check-contract`; the documentation contract is `docs-contract`.
A contract is not user-invocable, so it stays out of the `/` menu.
Claude Code injects the whole contract into an agent at launch.

**`.claude/agents/`.**
A lens, persona or check file carries its front-matter, which names
its contract, and its Lens section, and nothing else.
A new check is one file.
Every agent declares `model: inherit`, but for one that names its
model.

**`.claude/settings.json`.**
The per-prompt hook runs `scripts/hook-walkthrough.py` at every
prompt.
It repeats the one-item walkthrough rule and lines of conduct.
The other hook runs `scripts/hook-git.py` before every command of
the Bash tool.
It holds the line between reading git, which is open, and writing
git, which goes through the forge's scripts.
Both hooks are started as `python` with
`${CLAUDE_PROJECT_DIR}/scripts/<hook>.py` as the one argument.

**`templates/`.**
A skeleton named `<type>-definition.md` is that of the definition of
one member of a type the forge can be extended by: an artefact, a
critic lens, a challenger persona, a check.
A file made from a skeleton keeps of its comments only the one line
that names it, `<!-- Shape: templates/<name>.md -->`, where the
skeleton has it.
Every skeleton is listed in [Templates](../reference/templates.md).

**`scripts/`.**
The scripts are Python 3.8 or newer, run as
`python scripts/<name>.py`.
What several scripts share lives in one module beside them:
`forge_repos.py`, `forge_tools.py`, `forge_docs.py`, `docs_map.py`
and `forge_check.py`.
A script's header opens with a line `<name>.py - <what it is for>`,
then `SYNOPSIS`, `WHAT IT DOES` with a first line `Writes:`,
`WHAT IT NEEDS` and `EXAMPLES` last.

**`tests/`.**
`tests/conftest.py` holds what the tests share.
`tests/fixture` is the synthetic fixture project, copied by every
test.
`pytest.ini` sets `tests/` as the path and `scripts/` on the import
path, so the shared modules import by name.
The CI workflow runs on Linux and Windows, with Python 3.8 and the
newest.
What the tests cover is in [The tests](../about/the-tests.md).

**`tmp/`.**
It holds the packets, envelopes and profiles of runs on another
engine, the tasks of a documentation run, a check's report before it
is filed, a dry ledger and the manifest of a migration.
The folder is in git with its own `README.md` and `.gitignore`, so
that it exists on every clone.
Its contents never enter git.
Nothing in it is a source of truth.
No check, no ledger and no history reads from it.
A run is kept for inspection and deleted by hand, never by a script.

**`projects/`.**
It is gitignored with the pattern `projects/*`, its own `README.md`
the one file re-included, so that a clone has the directory and a
line on what belongs in it.
The forge's own project, `projects/forge`, is one of the projects.
Whoever develops the engine clones it beside the engine; no user
needs it.
Why every project is a repository of its own is explained in
[Projects and the engine](../about/projects-and-the-engine.md).

**`docs/`.**
What the documentation and its map are is explained in
[The documentation](../about/the-documentation.md).
The two public folders are described in
[The public folders of the engine](../about/the-public-folders.md).

**The two fixed files.**
`SECURITY.md` is the principal's own text.
`CODE_OF_CONDUCT.md` is the Contributor Covenant 3.0 word for word.
Neither is a render, and neither has a history companion, a ledger
row or a check.
A change to either is the principal's word.
More is in
[The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md).

## What happens

In one line, the flow is: `CLAUDE.md` at the start of the session,
then the hook at every prompt, then a skill when its command is
invoked, then an agent with its contract when the skill launches
one, then a script when a step writes git or makes a file, with a
template when a file is born, and the result lands in a project or
in `docs/`.

The steps, in order:

1. Claude Code starts a session in the engine root and loads
   `CLAUDE.md` and `.claude/settings.json`.
   One always-on core carries what must hold everywhere; everything
   else is read when its situation arises.
   You should now see Claude follow the core's rules from the first
   answer.
2. At every prompt, the hook `scripts/hook-walkthrough.py` adds its
   lines to the turn.
   What must hold through a long conversation is repeated there,
   since text loaded once is not trusted to hold.
   You should now see the walkthrough rule and the lines of conduct
   in the context of every turn.
3. When you invoke a command, Claude Code loads its skill
   `.claude/skills/<name>/SKILL.md`, and a reference file or a
   supporting file where the skill reads one.
   You should now see the command's procedure being followed.
4. Where the command needs isolation, it launches a subagent from
   `.claude/agents/`, with its contract preloaded.
   Isolation is bought with subagents: the agent sees the files it
   is given and never the working conversation.
   You should now see the agent's report returned to the session.
5. Where a step writes git, converts a document or makes derived
   state, a script in `scripts/` does it.
   The scripts are the door to a write of git, and the git hook
   denies every other write.
   You should now see the script's output in the conversation.
6. The result is written as Markdown files of a project, its working
   material in `tmp/` on the way.
   State lives in those files, never in the conversation.
   You should now see the changed files in the project's directory.

## What you have afterwards

You know which file owns what you want to change, and when Claude
reads it.
A skill, an agent, a template or a script is read at the moment it
is invoked, launched, used or run, so a change to it is seen from
then on.
The reason the core is kept small and the rest is read on demand is
explained in [How the rules are held](../about/how-the-rules-are-held.md).

## If something goes wrong

- **An agent runs without its contract.**
  A skill an agent names that does not exist is skipped silently.
  The check `engine` verifies that every skill an agent names
  exists: run `/check engine`.
- **A command shows the first line of its body as its description.**
  A front-matter with CRLF line endings and an unquoted
  `argument-hint` of two bracketed items fails to parse.
  Quote every `argument-hint`.
- **The index of the scripts and the headers differ.**
  A test of the engine fails.
  Run `python scripts/forge-scripts.py --write` in the round that adds
  a script or changes a first sentence.
- **A header is out of shape.**
  `python scripts/forge-scripts.py`, run bare, names the headers out
  of shape below its listing.
- **A hook does not run from a subdirectory.**
  A hook runs in the session's current working directory, not the
  engine root, and a relative path is resolved against that
  directory.
  Invoke the hook in exec form with `${CLAUDE_PROJECT_DIR}` in its
  path, as `.claude/settings.json` does.
- **The `README.md` of `projects/` is not in git.**
  The ignore pattern must be `projects/*`, not `projects/`.
  With `projects/` the re-include fails silently.

## A worked example

One check, traced through the layer.
You type:

```
/check light
```

1. `CLAUDE.md` is already loaded.
   The design it follows runs a reviewer, a check among them, in a
   subagent.
2. The hook has added its lines to your prompt.
3. Claude Code loads the skill `.claude/skills/check/SKILL.md`.
4. The skill launches the agent `.claude/agents/check-light.md` as a
   subagent.
   Its front-matter names `check-contract`, so Claude Code injects
   `.claude/skills/check-contract/SKILL.md` at launch.
   The agent reads the project from disk, read-only, and reads each
   file against the template it names in its `Shape` line.
5. The agent returns its report, its findings unnumbered.
   The report waits in `tmp/` before it is filed.
6. The skill's procedure files the report word for word in the
   project and gives the findings their IDs.

Nothing of `docs/`, `tests/` or the two fixed files took part.

## See also

- [Repository layout](../reference/repository-layout.md): the layout block.
- [Templates](../reference/templates.md): every skeleton.
- [How the rules are held](../about/how-the-rules-are-held.md): why the core is small and the rest on demand.
- [The tests](../about/the-tests.md): what the tests cover and what the fixture is.
- [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md): the two fixed files of the root.
- [Projects and the engine](../about/projects-and-the-engine.md): why every project, the forge's own among them, is a repository of its own.
- [Make a change to the forge](how-a-change-is-made.md): changing any of it.
- [The documentation](../about/the-documentation.md): what `docs/` and the map are.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` that are not the documentation's.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
