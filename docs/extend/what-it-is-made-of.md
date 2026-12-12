---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 144f85c51ef7248b
inputs:
  - .claude/reference/repository-layout.md
  - CLAUDE.md#Repository layout
  - CLAUDE.md#Templates
  - .claude/reference/development.md
  - tmp/README.md
  - projects/README.md
  - scripts/hook-walkthrough.py
  - projects/forge/10-intent.md#POS.1900
  - projects/forge/10-intent.md#POS.1920
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/40-solution-design.md#SOL.1050
  - projects/forge/40-solution-design.md#SOL.1060
  - projects/forge/40-solution-design.md#SOL.1070
  - projects/forge/40-solution-design.md#SOL.1080
  - projects/forge/40-solution-design.md#SOL.1090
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

The forge is not a program: it is a set of text files that Claude
Code (Anthropic's agent for the command line) reads, with the
deterministic work kept at its edge in Python scripts. This page is
for the extender who is about to change one of those files and for
the evaluator who wants to see what the forge consists of. It names
each file and folder of the engine (the repository a user clones),
says what each is and when it is loaded, and gives the reasons the
design records for the arrangement.

## What it is

The engine is what a user clones. It holds the always-on core, the
files read when their moment comes, the scripts, the tests and the
generated documentation, and no project. The block of the root, file
by file, is on [Repository layout](../reference/repository-layout.md).
The table below groups it by what each part does.

A few words recur on this page:

- Claude Code is the harness: the program that runs Claude, loads its
  files and runs its hooks.
- A session is one run of Claude Code, from its start to its end.
- A hook is a program Claude Code runs by itself at a set moment, such
  as every prompt or every shell command.
- A subagent is a second Claude that Claude Code starts with only the
  files it is given, never the conversation.
- The principal is the person whose thinking is being forged.

Every other term of the forge has its line in the
[Glossary](../reference/glossary.md).

| Path | What it is | Loaded when |
|---|---|---|
| `CLAUDE.md` | The universal core: what must hold in every session and for every subagent. Its text is sorted into three parts by marks that are not loaded (see [The core and what is read on demand](../about/the-core-and-what-is-read-on-demand.md)). | Into every session and every subagent, at its start. |
| `.claude/reference/` | What is read on demand: the table of commands, the table of ID prefixes, the table of document kinds, the layout of the engine's root, the layout of a project and of a library, what holds only while the forge itself is developed, and the index of the scripts. | Each file is named by one sentence of `CLAUDE.md` together with the moment it is read at. The index of the scripts is the exception: the per-prompt hook names it. It is made from the scripts' headers. |
| `.claude/skills/<name>/SKILL.md` | One skill per command. The state files of `/forge` and the genre files of `/recipe` are supporting files beside their command's skill. Five skills are not commands: the three reviewer contracts, the documentation contract and the walkthrough skill. | A command's skill when the command is invoked. A supporting file when its skill reads it by path. A contract when an agent that names it is launched. The walkthrough skill when a walkthrough or an interview runs. |
| `.claude/agents/` | One file per critic lens, challenger persona and check, the documentation's planner and writer, the renderer and the research agent. | When a command launches that agent as a subagent. |
| `.claude/settings.json` | The hooks (of the walkthrough, of git, of the scripts and of the shell), the allow rules for `python scripts/*`, two deny rules for sensitive folders of the home directory (`~/.ssh` and `~/.aws`) and commit attribution switched off. | Read by Claude Code. The walkthrough hook runs at every prompt. The other three run before every command given to the Bash or the PowerShell tool. |
| `templates/` | The canonical skeletons, the skeleton of the player page among them (`templates/html-player.html`). | When a file is made from one of them. |
| `scripts/` | The scripts of the forge in Python, with the modules they share beside them. The hooks are scripts too. Each script carries its help in its header. | Run as `python scripts/<name>.py` by the commands; a hook is run by Claude Code. |
| `tests/` | The engine's tests, with `conftest.py` for what they share and `tests/fixture`, the synthetic project every test copies. | Run by `/test`, and by CI at every push and pull request. |
| `pytest.ini` | How pytest runs the tests: `tests/` as the path, `scripts/` on the import path. | When the tests run. |
| `.github/workflows/tests.yml` | The CI workflow: the tests on Linux and Windows, on Python 3.8 and the newest. | At every push and pull request. |
| `.gitattributes` | The engine's own ways of merging by path, its derived files at the root among them. | By git, at a merge. |
| `.mailmap` | Git's own mapping of the author's names in the history to one handle. The history itself is untouched. | By git, when it shows the history. |
| `tmp/` | The engine's working folder: what the scripts and commands make on the way to a result. It is in git with its own README and ignore file. Its contents never are. | Written by scripts and commands. Read by no check, no ledger and no history. |
| `projects/` | Gitignored but for its own README. Every project lives here as a git repository of its own, which the engine does not track. | Read by the commands that work a project. |
| `docs/` | The generated documentation: pages of one topic each and their index. `docs/videos/` and `docs/articles/` are public folders and are not the documentation's. | Written by `/document`; read by whoever reads the documentation. |
| `SECURITY.md`, `CODE_OF_CONDUCT.md` | The two fixed files of the root: the security policy and the code of conduct. They stand beside the renders and are no render. | Kept by hand; no command makes them. |

Some details belong to the rows above:

- A skeleton named `<type>-definition.md` is the skeleton of the
  definition of one member of a type the forge can be extended by: an
  artefact, a critic lens, a challenger persona, a check. Every
  skeleton is on [Templates](../reference/templates.md).
- A file made from a skeleton keeps only one of the skeleton's
  comments: the line that names it, `<!-- Shape: templates/<name>.md
  -->`, where the skeleton has it.
- The folder `.claude/` holds text and settings alone. A test of the
  engine holds it to `.md` and `.json` files, to no command run from a
  text, to no agent with a shell tool and to the keys the forge sets.
- What calls `git` serves any remote and belongs to the forge as a
  framework. The scripts that call `gh` (GitHub's own tool) serve
  GitHub alone and are a matter of the forge's own development.
- The working folder holds, among others, the tasks of a documentation
  run, a check's report before it is filed, a dry ledger and the
  manifest of a migration. Runs are kept for inspection and deleted by
  hand, never by a script.
- The forge's own project, `projects/forge`, is one of the projects.
  Whoever develops the engine clones it beside the engine. No user
  needs it.
- The two fixed files are explained on [The security policy and the
  code of conduct](../about/the-security-policy-and-the-code-of-conduct.md).
  The two public folders are explained on [The public folders of the
  engine](../about/the-public-folders.md), and `docs/` itself on [The
  documentation](../about/the-documentation.md).

## How it works

One always-on file, and every other file read when its situation
arises:

```
session start: CLAUDE.md loaded -> each prompt: the walkthrough hook adds its lines -> a command: its skill loaded -> the skill reads a definition, a template or a reference file by path, launches agents with their contracts, runs scripts under the three shell hooks -> the scripts write the files and git
```

The hooks, the allow rules and the deny rules that keep the rules in
force are explained on [How the rules are held](../about/how-the-rules-are-held.md).
What the tests cover is on [The tests](../about/the-tests.md).

## Why

The design names five ideas that carry the forge:

- One always-on core, and everything else read when its situation
  arises. What must hold through a long conversation is repeated by a
  hook at every prompt.
- State lives in Markdown files of the project, never in the
  conversation and never in the assistant's memory.
- Isolation is bought with subagents. A reviewer, a check and a render
  each run in a subagent that sees the files it is given and never the
  working conversation.
- Git, the conversion of documents and the hooks are scripts. The
  scripts are the door to a write of git, while reading git is open.
- Every file has a way of merging, and the forge tells git which.
  This is what `.gitattributes` carries.

The design gives reasons for single parts:

- A reference file is read on demand rather than made a skill that is
  no command. A skill's description can fall out of the list, where a
  sentence of `CLAUDE.md` cannot.
- A reference file is named by its path as text and never imported.
  An import would load the file with `CLAUDE.md` and save no context.
- The marks of the three parts of `CLAUDE.md` are comments that Claude
  Code strips before the file is loaded. So the marks cost no context.
- A reviewer's contract is a skill preloaded into each agent file of
  its kind. The alternative was a copy of the shared text in every
  agent file.
- The index of the scripts is made from the scripts' headers. A list
  kept by hand could not serve as an index and went stale.
- The index is pointed at by the per-prompt hook rather than imported
  into `CLAUDE.md`. An import would be carried by every session and by
  every reviewer's run.
- The forge's scripts run without a prompt of Claude Code, so that a
  release and every other command run through. A hook lets a script run
  so only as git has it committed.
- The shell hook lists what passes, not what is refused. A list of
  what is refused leaks by every program not on it.
- What `.claude/` may hold is listed, not searched for what it must
  not hold. Such a search is never complete.
- The tests run the scripts as subprocesses, so that what is tested
  is the command as the forge calls it.
- Every project is a repository of its own. A user clones the engine
  alone, and nothing that user runs reads a project. Why this is so is
  explained on [Projects and the engine](../about/projects-and-the-engine.md).
- The two fixed files derive from nothing in the chain, so no recipe
  makes them.

Some choices carry no recorded reason. The reason is not recorded for
the two deny rules of `.claude/settings.json` and for commit
attribution being switched off.

## A worked example

One run of `/save` on a placeholder project `my-project`, traced
through the layer:

1. Claude Code started the session by loading `CLAUDE.md`.
2. The principal types `/save my-project`. Before Claude answers, the
   walkthrough hook (`scripts/hook-walkthrough.py`) adds its lines to
   the turn. One of them points at the index of the scripts.
3. The command loads its skill, `.claude/skills/save/SKILL.md`.
4. The skill runs the check `light` as a subagent. Claude Code loads
   the agent file `.claude/agents/check-light.md` and preloads the
   contract it names, `.claude/skills/check-contract/SKILL.md`. The
   subagent sees the files it is given, never the conversation, and
   returns its report.
5. The skill commits and pushes through `python
   scripts/forge-save.py`. The allow rule in `.claude/settings.json`
   lets the call run without a prompt. Before it runs, the three shell
   hooks judge it: the script hook checks that git has the script as
   committed, the git hook lets git be written only through the
   scripts, and the shell hook lets a call of a forge script pass.
6. The script commits and pushes.

To change any of these files, see [Make a change to the
forge](how-a-change-is-made.md).

## See also

- [Repository layout](../reference/repository-layout.md): the layout block.
- [Templates](../reference/templates.md): every skeleton.
- [The core and what is read on demand](../about/the-core-and-what-is-read-on-demand.md): why the core is small, what is read on demand and what the marks of its parts are.
- [How the rules are held](../about/how-the-rules-are-held.md): the hooks, the deny rules and the other mechanisms that keep the rules in force.
- [The tests](../about/the-tests.md): what the tests cover and what the fixture is.
- [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md): the two fixed files of the root.
- [Projects and the engine](../about/projects-and-the-engine.md): why every project, the forge's own among them, is a repository of its own.
- [Make a change to the forge](how-a-change-is-made.md): changing any of it.
- [The documentation](../about/the-documentation.md): what `docs/` and the map are.
- [The public folders of the engine](../about/the-public-folders.md): the two folders under `docs/` that are not the documentation's.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
