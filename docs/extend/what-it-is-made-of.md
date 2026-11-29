---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 683b804d3dda84f4
inputs:
  - .claude/reference/repository-layout.md
  - CLAUDE.md#Repository layout
  - CLAUDE.md#Templates
  - CLAUDE.md#Portability
  - CLAUDE.md#The system's own project
  - tmp/README.md
  - projects/README.md
  - projects/forge/10-intent.md#POS.1900
  - projects/forge/10-intent.md#POS.1920
  - projects/forge/10-intent.md#POS.1980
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

The forge is a set of instructions that Claude Code reads, with the
deterministic work kept at its edge in scripts; it is not a program.
This page is for whoever wants to change it or add to it. It says which
files make up the operating layer, what each of them is and when it is
loaded. Terms not explained here are in the
[Glossary](../reference/glossary.md), and the root file by file is in
[Repository layout](../reference/repository-layout.md).

## The files

A subagent, in the table, is a separate run of Claude that sees nothing
of the working conversation. A session is one run of Claude Code from
its start to its end. The skeletons and the tests have pages of their
own: [Templates](../reference/templates.md) and
[The tests](../about/the-tests.md).

| Path | What it is | Loaded or used when |
|---|---|---|
| `CLAUDE.md` | the always-on core: what must hold everywhere | in every session and for every subagent |
| `.claude/reference/` | what the core names and leaves out: the table of commands, the table of ID prefixes and the layout of the engine's root | on demand, when one of them is looked for |
| `.claude/skills/<name>/SKILL.md` | one skill per command | the description always, the body when the command is invoked |
| `.claude/skills/forge/states/`, `.claude/skills/recipe/genres/` | the definitions of the artefacts (the state files of `/forge`) and of the genres of a recipe: supporting files, registered as nothing | read by path by their command |
| `.claude/skills/<kind>-contract/SKILL.md` | the three reviewer contracts: what all reviewers of a kind (critic, challenger, check) share; not commands | preloaded whole into each agent of that kind at launch |
| `.claude/skills/docs-contract/SKILL.md` | the documentation contract: what the two documentation agents share; not a command | preloaded into both at launch |
| `.claude/skills/walkthrough/SKILL.md` | the shape of a walkthrough (a list of items decided one per message) and of the interview; not a command | read whenever one of them runs |
| `.claude/agents/` | one file per lens, persona and check, and the documentation's planner and writer | when a command launches that agent |
| `.claude/settings.json` | the two hooks, the deny rules (two sensitive paths of the user, and git in the other shell tool, PowerShell) and the attribution switched off | by Claude Code: one hook at every prompt, the other before every call of the Bash tool |
| `templates/` | the skeletons that files are made from, the player page's skeleton among them | when a command makes a file of that shape, or a check reads one |
| `scripts/` | Python scripts, the two hooks among them, with the shared modules beside them | run by a command or by a hook, as `python scripts/<name>.py` |
| `tests/` | the engine's tests, with the synthetic fixture project that the tests copy | run by `/test`, by a release of the engine and in CI |
| `pytest.ini` | how the tests run: `tests/` as the path, `scripts/` on the import path | read by pytest |
| `.github/workflows/tests.yml` | the CI workflow that runs the tests on Linux and Windows | at every push and pull request |
| `.gitattributes` | the engine's own ways of merging, for its derived files at the root | read by git |
| `.mailmap` | git's own mapping of the author's names in the history to one handle; the history is untouched | read by git |
| `tmp/` | the engine's working folder, in git with its own README and ignore file, its contents never | written by scripts and commands on the way to a result |
| `projects/` | the place of the projects, gitignored but for its own README; every project is a repository of its own | when a command works on a project |
| `docs/` | the generated documentation, made by `/document` from a map of the pages: see [The documentation](../about/the-documentation.md) | read by people, and by `/man` to answer a question |
| `docs/videos/`, `docs/articles/` | [the public folders](../about/the-public-folders.md), which are not the documentation's | written by the forge's scripts and commands; the documentation leaves them alone |
| `README.md`, `RELEASE-NOTES.md`, `CONTRIBUTING.md` | renders at the root: outputs generated from a recipe, never edited by hand | read by people |
| `SECURITY.md`, `CODE_OF_CONDUCT.md` | the two fixed files: [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md); no render | read by people; changed on the principal's word only |

The principal is the person whose thinking is forged.

## How it flows

you type a command -> its skill is read -> the skill reads what it needs
(a definition, a template, a reference) or launches a subagent with its
contract -> a script does the deterministic work -> the result is a file
on disk.

## The ideas that carry it

- **One always-on core, everything else on demand.** Only `CLAUDE.md`
  is loaded everywhere. A command, a definition, a contract or a
  template is read when its situation arises. A rule of one artefact
  stands in that artefact's definition. What must hold through a long
  conversation is repeated by a hook at every prompt.
  [How the rules are held](../about/how-the-rules-are-held.md) says
  why.
- **State in files.** The state of a project lives in its Markdown
  files, never in the conversation and never in the assistant's memory.
- **Isolation by subagent.** A reviewer, a check and a render each run
  in a subagent. It sees the files it is given and never the working
  conversation.
- **Scripts at the edge.** Git, the conversion of documents and the
  hooks are scripts. Writing git goes through them. Reading git is
  open, and a hook holds the line between the two.
- **A way of merging for every file.** Composed text and records merge
  as text. Derived state is made when it is read and kept out of git,
  or made on `main` only. Immutable files never conflict. Where git
  leaves a conflict, Claude lays out both sides and the principal
  decides.

Four rules follow you when you touch the files:

- **A skeleton for a member.** A skeleton named `<type>-definition.md`
  is that of one member of a type the forge can be extended by: an
  artefact, a critic lens, a challenger persona, a check.
- **One line kept.** A file made from a skeleton keeps of its comments
  only the line that names it, `<!-- Shape: templates/<name>.md -->`,
  where the skeleton has it.
- **Nothing in `tmp/` counts.** It is no source of truth. No check, no
  ledger (the computed state of a project) and no history reads from
  it. Its contents are kept for inspection and emptied by hand, never
  by a script.
- **The forge's own project is beside the engine.** `projects/forge` is
  a repository of its own, cloned there by whoever develops the engine.
  No user needs it. See
  [Projects and the engine](../about/projects-and-the-engine.md).

To change any of these files, follow
[Make a change to the forge](how-a-change-is-made.md).

## A worked example

You run a check on a project with the placeholder slug `my-idea`:

```
/check light my-idea
```

1. Claude Code has `CLAUDE.md` in the context already, and the prompt
   hook of `.claude/settings.json` adds its lines to your message.
   You should now see nothing yet: both are silent.
2. The command's skill, `.claude/skills/check/SKILL.md`, is read.
   You should now see Claude start the check.
3. The skill launches the agent file `.claude/agents/check-light.md` as
   a subagent. Its contract, `.claude/skills/check-contract/SKILL.md`,
   is preloaded into it, and `CLAUDE.md` is in its context.
   You should now see a subagent running.
4. The subagent reads the project from disk. It reads the files a save
   adds against the template each of them names. It has no right to
   write, and returns its report.
   You should now see Claude come back with the result.
5. Where there is something to find, the command files the report word
   for word in `projects/my-idea/reviews/` and gives the findings their
   IDs. The script `scripts/forge-report.py` gives the report its
   unique name.
   You should now see a new dated file in `reviews/`.

One command has used the core, a hook, a skill, an agent, a contract,
the templates and a script, each loaded only when it was needed but for
the core and the hook.

## See also

- [Repository layout](../reference/repository-layout.md): the layout
  block.
- [Templates](../reference/templates.md): every skeleton.
- [How the rules are held](../about/how-the-rules-are-held.md): why the
  core is small and the rest on demand.
- [The tests](../about/the-tests.md): what the tests cover and what the
  fixture is.
- [The security policy and the code of conduct](../about/the-security-policy-and-the-code-of-conduct.md):
  the two fixed files of the root.
- [Projects and the engine](../about/projects-and-the-engine.md): why
  every project, the forge's own among them, is a repository of its own.
- [Make a change to the forge](how-a-change-is-made.md): changing any of
  it.
- [The documentation](../about/the-documentation.md): what `docs/` and
  the map are.
- [The public folders of the engine](../about/the-public-folders.md):
  the two folders under `docs/` that are not the documentation's.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the
front-matter names; never edited by hand.
