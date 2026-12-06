---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: bec95b424bc73c84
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
Claude Code (Anthropic's agent for the command line) reads, with the
deterministic work kept at its edge in Python scripts. This page is
for the extender who is about to change the forge and for the
evaluator who wants to know what it consists of. It names every file
and folder of the engine's root that makes up this operating layer,
says what each is and when it comes into play, and gives the reasons
the design records for the whole.

## What it is

The engine is the repository a user clones. It holds the universal
core, the instruction files, the templates, the scripts, the tests,
the generated documentation and a few root files, and no project.
The table names each part, what it is, and when it is loaded or
used.

| Path | What it is | Loaded or used when |
|---|---|---|
| `CLAUDE.md` | The universal core: what must hold in every session and for every subagent. Its text is sorted into three parts by hidden marks that Claude Code strips before loading ([The core and what is read on demand](../about/the-core-and-what-is-read-on-demand.md)). | Always: loaded into every session and every subagent. |
| `.claude/reference/` | What Claude needs at a moment and not in every message: the table of commands, the table of ID prefixes, the table of document kinds, the layout of the engine's root, the layout of a project and of a library, what holds only while the forge itself is developed, and the index of the scripts. The index of the scripts is made from the scripts' headers by a script, and nobody edits it. | On demand. Each file but one is named by one sentence of `CLAUDE.md` with the moment it is read at. The index of the scripts is named by the per-prompt hook instead, which tells Claude to read it where it is not in the conversation yet. |
| `.claude/skills/<name>/SKILL.md` | One skill per command. The definitions of `/forge` (one per state) and the genre files of `/recipe` are supporting files of their command, read by path. Beside the commands stand skills that are not commands: the three contracts of the reviewers, the contract of the documentation agents and the walkthrough skill. | A command's skill when the command is invoked. A supporting file when its command reads it. A contract at the launch of an agent that names it. The walkthrough skill whenever a walkthrough or an interview runs. |
| `.claude/agents/` | One agent file per critic lens, challenger persona and check, and the documentation's planner and writer. An agent file carries its front-matter and its own Lens section; the shared behaviour comes from the contract it names. | When the agent is launched as a subagent. |
| `.claude/settings.json` | The shared settings: the three hooks (of the walkthrough, of git and of the scripts), the allow rules for `python scripts/*`, two deny rules (`Read(~/.ssh/**)` and `Read(~/.aws/**)`) and the attribution of commits switched off. | Applied by Claude Code. The walkthrough hook runs at every prompt. The hooks of git and of the scripts run before every use of the Bash and the PowerShell tool. |
| `templates/` | The canonical skeletons ([Templates](../reference/templates.md)), the skeleton of the player page among them. A skeleton named `<type>-definition.md` is that of one member of a type the forge can be extended by. | When a command makes a file from a skeleton. The file keeps of the skeleton's comments only the one line that names it, `<!-- Shape: templates/<name>.md -->`, where the skeleton has it. |
| `scripts/` | The scripts of the forge in Python, with the modules they share beside them. The three hooks are among them. Each script carries its help in its header. The scripts that call GitHub's own tool `gh` serve GitHub alone and belong to the forge's development. | A hook when Claude Code runs it. Any other script when a command or Claude runs it, always as `python scripts/<name>.py`. |
| `tests/`, `pytest.ini`, `.github/workflows/tests.yml` | The engine's tests with their fixture, a synthetic project copied by every test ([The tests](../about/the-tests.md)). `pytest.ini` says how pytest runs them. The workflow is the CI that runs them. | Run by `/test`, and in CI at every push and pull request, on Linux and Windows. |
| `.gitattributes` | The engine's own ways of merging by path, for its derived files at the root. | Used by git at a merge. |
| `.mailmap` | Git's own mapping of the author's names in the history to one handle. The history itself is left untouched. | Used by git. |
| `tmp/` | The engine's working folder: what scripts and commands make on the way to a result. The folder is in git with its own README and ignore file; its contents never are. It is no source of truth. | Written by scripts and commands during a run. Read by no check, no ledger and no history. |
| `projects/` | Gitignored but for its own README. Every project is a git repository of its own here, which the engine does not track ([Projects and the engine](../about/projects-and-the-engine.md)). The forge's own project, `projects/forge`, is one of them: whoever develops the engine clones it beside the engine, and no user needs it. | A project's files are read when a command works on that project. |
| `docs/` | The documentation, generated by `/document` ([The documentation](../about/the-documentation.md)). `docs/videos/` and `docs/articles/` are public folders and not the documentation's ([The public folders of the engine](../about/the-public-folders.md)). | Written by `/document`; read by people. |
| `SECURITY.md`, `CODE_OF_CONDUCT.md` | The two fixed files of the root, beside the renders ([The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md)). They are no render and derive from nothing in the chain. | Kept by hand on the principal's word. |

The words in the table that need a gloss:

- principal: the person whose thinking is forged.
- session: one run of Claude Code, from its start to its close.
- subagent: a separate run of Claude that sees only the files it is
  given, never the working conversation.
- walkthrough: a list of items put to the principal one per message,
  each closed with a verdict.
- ledger: the file of a project's state, made from its documents.

The [Glossary](../reference/glossary.md) gives every term of the
forge in one line. [Repository layout](../reference/repository-layout.md)
gives the whole layout block of the root.

The folder `.claude/` holds text and settings alone. A test of the
engine holds it to that: only `.md` and `.json` files, no agent with
the Bash or the PowerShell tool, and in `settings.json` only the keys
the forge sets.

## How it works

One line of flow:

Claude Code loads `CLAUDE.md` → the per-prompt hook adds its lines →
a command loads its skill → the skill reads definitions, templates
and reference files, launches agents with their contracts and runs
scripts → the scripts write the files and git → the tests check the
scripts in CI.

What must hold through a long conversation is repeated by the
per-prompt hook. It adds the one-item rule of the walkthrough with
its verdict line, the pointer to the walkthrough skill, and lines of
conduct. One of these lines points at the index of the scripts.

The scripts are the door to a write of git. Reading git is open, and
the hook of git holds the line between reading and writing. The
allow rules let the forge's scripts run without a prompt of Claude
Code. The hook of the scripts lets a script run that way only where
it lies in the engine's `scripts/` folder and git has it as
committed. Anything else is put to the principal.
[How the rules are held](../about/how-the-rules-are-held.md) says
more of the hooks and the deny rules.

## Why

The design names five ideas that carry the forge.

- **One always-on core, everything else read when its situation
  arises.** A file read on demand is preferred to an import. The
  reason: an import would load the file with `CLAUDE.md` and save no
  context. It is also preferred to a skill that is no command. The
  reason: such a skill's description can fall out of the list, where
  a sentence of `CLAUDE.md` cannot. The marks of the parts cost no
  context, because Claude Code strips them before loading. The cost
  of the whole idea is that a file on demand is read by Claude's own
  act.
- **State lives in Markdown files of the project.** It never lives in
  the conversation and never in Claude's memory. The reason is not
  recorded.
- **Isolation is bought with subagents.** A reviewer, a check and a
  render each run in a subagent that sees the files it is given and
  never the working conversation. The shared behaviour of a kind of
  agent lives in one contract skill. The reason: the alternative was
  a copy of the shared text in every agent file.
- **Git, the conversion of documents and the hooks are scripts.** The
  allow rules exist so that a release runs through without a prompt
  for a script the forge defines. The same holds for every other
  command. The trust in what git has as committed was chosen against
  a list of hashes kept in a file. Such a list would be one more file
  to keep and to review.
- **Every file has a way of merging, and the forge tells git which.**
  The reason is not recorded.

The index of the scripts is made from the headers. The reason: a
list kept by hand could not serve as an index and went stale. The
hook points at the index rather than `CLAUDE.md` carrying it. The
reason: every session and every reviewer's run would otherwise carry
the listing.

The forge's own project is a repository of its own. The reason: a
user clones the engine alone, and nothing he runs reads the project.

The working folder `tmp/` is in git so that it exists on every clone.
Why the forge keeps its one working folder inside the engine: the
reason is not recorded.

## A worked example

`/save` on a project with the placeholder slug `my-project`, traced
through the layer:

1. Claude Code has loaded `CLAUDE.md` at the start of the session.
2. At the prompt, the walkthrough hook (`scripts/hook-walkthrough.py`)
   adds its lines to the turn.
3. The command loads its skill, `.claude/skills/save/SKILL.md`.
4. The skill launches the check `light` as a subagent, unless
   `--quick` is given. Its agent file `.claude/agents/check-light.md`
   names the contract `check-contract`, which Claude Code injects at
   launch. The agent returns its report, and the command files it.
5. The skill runs `python scripts/forge-save.py`, which commits and
   pushes. The allow rule lets the call run without a prompt. Before
   it runs, the hook of the scripts (`scripts/hook-scripts.py`)
   confirms that the script lies in `scripts/` and that git has it as
   committed. The hook of git (`scripts/hook-git.py`) sees the call
   too, and lets a write of git pass only through a script.
6. What changed is in the files of the project and in git, not in the
   conversation.

To change any of these files, read
[Make a change to the forge](how-a-change-is-made.md).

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

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
