---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 0e2543319da4cb5d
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
Claude Code (Anthropic's agent for the command line, the harness:
the program that runs Claude and loads its files) reads, with the
deterministic work kept at the edge in scripts. This page is for
the extender: whoever wants to change or add to the forge and first
needs to find which file holds what, and when Claude Code loads it.
All these files live in the engine, the one repository a user
clones, which holds no project.

## When to use it

Use this page before you change anything in the forge, to find the
file that owns the part you mean. Use it also when Claude behaves
in a way you want to trace back to a file. How a change is then
made, recorded and released is described in
[Make a change to the forge](how-a-change-is-made.md).

## What you do

Find the part in the table below and open its file. For a script,
print its whole header (its help) without running it:

```
python scripts/forge-scripts.py hook-walkthrough
```

Run bare, the same script prints the listing of all scripts and
names every header that is out of shape. The file-by-file layout of
the root is on [Repository layout](../reference/repository-layout.md).

| Path | What it is | Loaded when |
|---|---|---|
| `CLAUDE.md` | The universal core: the rules that must hold in every session and for every subagent. Its text is sorted into three parts by hidden marks that are not loaded ([The core and what is read on demand](../about/the-core-and-what-is-read-on-demand.md)). | Into every session and every subagent, always. |
| `.claude/reference/` | What is read on demand: the table of commands, the table of ID prefixes, the table of document kinds, the layout of the engine's root, the layout of a project and of a library, what holds only while the forge itself is developed, and the index of the scripts. | Each file at the moment the core names it with, by Claude's own act. The index of the scripts is named by the per-prompt hook instead, and read once in a conversation before anything else is done. |
| `.claude/skills/<name>/SKILL.md` | One skill per command. The definitions of `/forge` (`.claude/skills/forge/states/<state>.md`) and the genre files of `/recipe` (`.claude/skills/recipe/genres/<genre>.md`) are supporting files of their command. Skills that are no command: the three contracts of the reviewers, the contract of the documentation agents, and the walkthrough skill. | A command's skill when the command is invoked. A supporting file when its command reads it by path. A contract when an agent that names it is launched. The walkthrough skill whenever a walkthrough or an interview runs. |
| `.claude/agents/` | One file per critic lens, challenger persona and check, and the documentation's planner and writer. | When a command launches that agent as a subagent. |
| `.claude/settings.json` | The two hooks; the deny rules (reading `~/.ssh/**` and `~/.aws/**`, and `git` in PowerShell, the other shell tool); the attribution switched off. | By Claude Code. The per-prompt hook runs at every prompt; the git hook runs before every use of the Bash tool. |
| `templates/` | The skeletons, the player page's skeleton `templates/html-player.html` among them ([Templates](../reference/templates.md)). | When a file is made from one of them. |
| `scripts/` | The forge's Python scripts, the modules they share beside them, and the two hooks among them. Each carries its help in its header. | Run by Claude as `python scripts/<name>.py`; the hooks run by Claude Code. |
| `tests/`, `pytest.ini`, `.github/workflows/tests.yml` | The engine's tests with their fixture; how pytest runs them; the CI workflow that runs them ([The tests](../about/the-tests.md)). | By `/test`, and by CI at every push and pull request. |
| `.gitattributes` | The engine's own ways of merging its derived files, by path. | By git, at a merge. |
| `.mailmap` | Git's own mapping of the author's names in the history to one handle; the history itself stays untouched. | By git, when it shows the history. |
| `tmp/` | The engine's working folder. The folder is in git with its own README and ignore file; its contents never are. | Written by the scripts and commands on the way to a result. No source of truth: read by no check, no ledger and no history. |
| `projects/` | Gitignored but for its own README. Every project is a git repository of its own, which the engine does not track ([Projects and the engine](../about/projects-and-the-engine.md)). | By the commands that work a project. |
| `docs/` | The generated documentation ([The documentation](../about/the-documentation.md)). `docs/videos/` and `docs/articles/` are public folders, not the documentation's ([The public folders of the engine](../about/the-public-folders.md)). | Written by `/document`; its index read by `/man` to answer a question in free words. |
| `SECURITY.md`, `CODE_OF_CONDUCT.md` | The two fixed files at the root beside the renders: the security policy and the code of conduct ([The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md)). | No render; changed only on the principal's word. |

The principal is the person whose thinking is forged, with final
authority on all content. A subagent is a separate run of Claude
that sees only the files it is given, never the working
conversation.

Three rules for files made from `templates/`:

- A skeleton named `<type>-definition.md` is the skeleton of the
  definition of one member of a type the forge can be extended by:
  an artefact, a critic lens, a challenger persona, a check.
- A file made from a skeleton keeps of the skeleton's comments only
  the one line that names it, `<!-- Shape: templates/<name>.md -->`,
  where the skeleton has it.
- It keeps none of the other comments.

The forge's own project, `projects/forge`, is one project among the
others. It is cloned beside the engine by whoever develops the
engine and is needed by no user. A clone of the engine has the
directory `projects/` and a line on what belongs in it, and no
project.

## What happens

One line of flow, from the moment you type a command:

```
CLAUDE.md (always) -> per-prompt hook -> the command's skill -> definitions, templates, reference files read by path -> scripts -> subagents from .claude/agents/ -> Markdown files of the project
```

The steps in order, each one an idea that carries the layer:

1. **One always-on core.** Claude Code loads `CLAUDE.md` into the
   session (one run of Claude Code) and into every subagent.
   Everything else is a file read when its situation arises. The
   core names each file of `.claude/reference/` by its path as text,
   never as an import. An import would load the file with the core.
   The marks of the three parts are comments that open at the first
   column, and Claude Code strips such comments before loading.
   You should now see Claude keep the core's rules from the first
   message on, without being pointed at them.
2. **What must hold in a long conversation is repeated.** At every
   prompt the per-prompt hook, `scripts/hook-walkthrough.py`, adds
   its lines to the context of that turn. They carry the walkthrough
   rule, the pointer to the walkthrough skill, and the lines of
   conduct, among them the pointer to the index of the scripts. A
   walkthrough is the way a list of decisions is worked with the
   principal: one item per message, each proposition closed with the
   verdict line. A hook is context, not enforcement.
   You should now see the same lines when you run
   `python scripts/hook-walkthrough.py` yourself.
3. **The command is a skill.** The typed command loads its
   `SKILL.md`. The skill reads by path what it needs: a definition,
   a genre file, a template, a file of `.claude/reference/`.
   You should now see Claude follow the steps that skill gives,
   the same steps `/man <command>` prints.
4. **Deterministic work is a script.** Git, the conversion of
   documents and the hooks are scripts. The scripts are the door to
   a write of git; reading git is open. The git hook,
   `scripts/hook-git.py`, holds the line between the two before
   every use of the Bash tool, and the deny rule closes git in
   PowerShell.
   You should now see a script's output in the conversation, and a
   write of git tried outside the scripts denied
   ([How the rules are held](../about/how-the-rules-are-held.md)).
5. **Isolation is bought with subagents.** A reviewer, a check and a
   render each run in a subagent. The reviewers and the
   documentation's planner and writer have their agent file in
   `.claude/agents/`. Claude Code injects the contract skill the
   agent's front-matter names at launch. The reviewers declare
   `model: inherit` (the session model), but for the one check whose
   file names another model. The documentation's writer takes a
   faster model for a page that only restates its inputs.
   You should now see the agent's report come back into the
   conversation, filed by the command, not by the agent.
6. **State lives in Markdown files.** The result is written into
   the files of the project, never kept in the conversation or in
   Claude's memory. What is on the way lies in `tmp/`. Every file
   has a way of merging, and the forge tells git which. The
   engine's own ways stand in `.gitattributes`.
   You should now see the changed files in the project's directory.

## What you have afterwards

You know which file owns the part you want to change and at which
moment Claude Code reads it. The change itself goes through
[Make a change to the forge](how-a-change-is-made.md). Any term you
meet here is explained in one line in the [Glossary](../reference/glossary.md).

## If something goes wrong

- **A script is missing from the index of the scripts.** The index,
  `.claude/reference/scripts.md`, is made from the headers by
  `python scripts/forge-scripts.py --write` and nobody edits it. A
  test of the engine (`tests/test_forge_scripts.py`) fails where the
  page and the headers differ. Write the page again in the round
  that adds a script or changes the first sentence of a header.
- **A header is out of shape.** `python scripts/forge-scripts.py`,
  run bare, names every header out of shape below the listing.
- **An agent ignores its contract.** A skill an agent names that
  does not exist is skipped silently. The check `engine` verifies
  that every skill an agent names exists.
- **A command shows the first line of its body as its
  description.** Its front-matter did not parse. A front-matter with
  CRLF line endings and an unquoted `argument-hint` of two bracketed
  items fails. Every `argument-hint` is therefore quoted.
- **The per-prompt hook does not run.** A hook runs in the session's
  current working directory, not the engine root. For that reason
  `.claude/settings.json` hands the hook its path through
  `${CLAUDE_PROJECT_DIR}`. Keep that form when you change a hook.
- **The README of `projects/` is not tracked.** The ignore pattern
  must be `projects/*`, not `projects/`. Otherwise the re-include of
  the README fails silently.

## A worked example

One command traced through the layer: you type
`/document example`, where `example` is the slug of a project.

1. `CLAUDE.md` is already loaded, and the per-prompt hook has added
   its lines to the turn.
2. Claude Code loads `.claude/skills/document/SKILL.md`, the skill
   of the command. It asks nothing.
3. The skill launches the planner, `.claude/agents/docs-planner.md`,
   as a subagent. Claude Code injects the documentation contract,
   `.claude/skills/docs-contract/SKILL.md`, at launch. The planner
   reads the project on disk and writes the documentation map,
   `docs-map.md`, beside the project's ledger (the file of the
   project's state, made at read time by a script). The map is never
   placed in `docs/`.
4. The script `scripts/docs-state.py` computes from the content
   hashes of each entry's inputs which pages are new, to regenerate,
   to keep or to remove. It reads the map through the one reader,
   `scripts/docs_map.py`.
5. For each page to make, the skill writes a task file into `tmp/`
   and launches the writer, `.claude/agents/docs-writer.md`, with the
   same contract preloaded. The writer reads its task and the inputs
   it names, and writes one page.
6. `scripts/docs-check.py` scans the pages for broken links, long
   dashes in prose and instance facts before they are kept.
   `scripts/docs-index.py` derives the index, `docs/README.md`, from
   the map.
7. The pages lie in `docs/` of the project. In the engine,
   `docs/videos/` and `docs/articles/` are left alone.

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

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
