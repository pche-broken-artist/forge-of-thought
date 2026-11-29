---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 4ae0fe5a8f03eafe
inputs:
  - .claude/reference/commands.md
  - .claude/skills/setup/SKILL.md
  - .claude/skills/new-project/SKILL.md
  - .claude/skills/new-artefact/SKILL.md
  - .claude/skills/new-reviewer/SKILL.md
  - .claude/skills/github/SKILL.md
  - .claude/skills/import-project/SKILL.md
  - .claude/skills/forge/SKILL.md
  - .claude/skills/ingest/SKILL.md
  - .claude/skills/render/SKILL.md
  - .claude/skills/publish/SKILL.md
  - .claude/skills/document/SKILL.md
  - .claude/skills/recipe/SKILL.md
  - .claude/skills/thread/SKILL.md
  - .claude/skills/work/SKILL.md
  - .claude/skills/critique/SKILL.md
  - .claude/skills/challenge/SKILL.md
  - .claude/skills/research/SKILL.md
  - .claude/skills/ledger/SKILL.md
  - .claude/skills/history/SKILL.md
  - .claude/skills/check/SKILL.md
  - .claude/skills/test/SKILL.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/pull/SKILL.md
  - .claude/skills/end/SKILL.md
  - .claude/skills/spinoff/SKILL.md
  - .claude/skills/migrate/SKILL.md
  - .claude/skills/man/SKILL.md
  - .claude/skills/manual/SKILL.md
---

# Commands

This page lists every command of the forge with its signature, its
purpose and its arguments, for the user, the extender and the
evaluator. A command is typed in Claude Code, Anthropic's agent for
the command line, and starts with a slash. In a signature, `<x>` is
required, `[x]` is optional, and `a | b` is a choice. A slug is the
short name of a project under `projects/`; where the slug is left
out, the command takes the project it is run for. The principal is
the person whose thinking is being forged.

The same facts are printed in the session by `/man`; see
[Look up a command, or ask how to do something](../use/look-up-a-command.md).
A new command is added as described in [Add a command](../extend/add-a-command.md).
The terms of the forge are in the [Glossary](glossary.md).

## Overview

| Command | Purpose | Arguments | Skill file |
|---|---|---|---|
| `/setup` | first run after cloning the engine: prepare the instance | none | `.claude/skills/setup/SKILL.md` |
| `/new-project` | scaffold a project by kind: a thought project or a library | `<slug>` | `.claude/skills/new-project/SKILL.md` |
| `/new-artefact` | add a new kind of artefact to the forge | `<name>` | `.claude/skills/new-artefact/SKILL.md` |
| `/new-reviewer` | add a new reviewer to the forge | `<critic \| challenger \| check> <name>` | `.claude/skills/new-reviewer/SKILL.md` |
| `/import-project` | bring an existing project into `projects/` | `<git-url>` | `.claude/skills/import-project/SKILL.md` |
| `/forge` | the state map of a project, or iterate an artefact through its definition | `[target-state] [project-slug]` | `.claude/skills/forge/SKILL.md` |
| `/ingest` | store, register and index external input in `sources/` | `[file-or-path] [project-slug] [--bundle name]` | `.claude/skills/ingest/SKILL.md` |
| `/render` | regenerate a render from its recipe | `<recipe> [project-slug]` | `.claude/skills/render/SKILL.md` |
| `/publish` | make the designed file from a render, through a model | `<recipe> [project-slug]` | `.claude/skills/publish/SKILL.md` |
| `/document` | generate the documentation into `docs/` | `[project-slug]` | `.claude/skills/document/SKILL.md` |
| `/recipe` | compose or iterate a render recipe by genre | `[genre-or-recipe] [project-slug]` | `.claude/skills/recipe/SKILL.md` |
| `/thread` | work the threads of a project | `[text \| THR.NNNN] [project-slug]` | `.claude/skills/thread/SKILL.md` |
| `/work` | work a work product | `[name] [project-slug]` | `.claude/skills/work/SKILL.md` |
| `/critique` | run a critic lens on the quality of the documents | `[lens] [artefact \| path] [project-slug]` | `.claude/skills/critique/SKILL.md` |
| `/challenge` | run a challenger persona against the substance | `[persona] [artefact \| path] [project-slug]` | `.claude/skills/challenge/SKILL.md` |
| `/research` | research a topic from a plan the principal confirms first | `[--quick \| --deep [--engine <name>]] <topic> [project-slug]` | `.claude/skills/research/SKILL.md` |
| `/ledger` | state report from the ledger | `[project-slug]` | `.claude/skills/ledger/SKILL.md` |
| `/history` | the history of one item | `<ID> [project-slug]` | `.claude/skills/history/SKILL.md` |
| `/check` | run a check on a project or on the engine | `[check] [project-slug]` | `.claude/skills/check/SKILL.md` |
| `/test` | run the engine's tests | `[pytest arguments]` | `.claude/skills/test/SKILL.md` |
| `/save` | save one repository, or every one with changes | `[project-slug] [-m "message"] [-F file] [--tag name] [--quick]` | `.claude/skills/save/SKILL.md` |
| `/release` | release one repository from `main` | `[project-slug] [-m "message"] [--tag name] [--auto]` | `.claude/skills/release/SKILL.md` |
| `/pull` | look at the remote and pull a clean repository that is behind | `[project-slug]` | `.claude/skills/pull/SKILL.md` |
| `/github` | take up what a visitor wrote on GitHub | `[number] [project-slug]` | `.claude/skills/github/SKILL.md` |
| `/end` | end a session | none | `.claude/skills/end/SKILL.md` |
| `/spinoff` | split a group into its own project | `<source-project> <group-name> <new-slug>` | `.claude/skills/spinoff/SKILL.md` |
| `/migrate` | bring a project to the shape of a release that changed the shape of files | `[project-slug] [--comments \| --blocker]` | `.claude/skills/migrate/SKILL.md` |
| `/man` | the forge's manual, read from its own definitions | `[command \| method \| question]` | `.claude/skills/man/SKILL.md` |
| `/manual` | alias of `/man` | `[command \| method \| question]` | `.claude/skills/manual/SKILL.md` |

A command that writes starts on the principal's word, as every
command's page says.

## Entries

### /setup

- Signature: `/setup`
- Purpose: first run after cloning the engine: prepare the instance.
- Description: creates and fills `CLAUDE.local.md` by interview, sets
  the session model to the forge's default, offers the forge's status
  line, the git identity per host, the global guard and the
  registration of the merge driver `ours`, written through
  `scripts/forge-config.py`; never overwrites.
- Arguments: none.

### /new-project

- Signature: `/new-project <slug>`
- Purpose: scaffold a project by kind: a thought project or a library.
- Description: scaffolds a new project from templates, a thought
  project (the chain) or a library (material only); files only, never
  git.
- Arguments: `<slug>`, the slug of the new project.

### /new-artefact

- Signature: `/new-artefact <name>`
- Purpose: add a new kind of artefact to the forge.
- Description: adds its position in the forge intent, its definition
  and template, its prefixes and its reviewers.
- Arguments: `<name>`, the name of the new kind of artefact.

### /new-reviewer

- Signature: `/new-reviewer <critic | challenger | check> <name>`
- Purpose: add a new reviewer to the forge.
- Description: adds a lens of the critic, a persona of the challenger
  or a check, with its decision in the forge intent and its agent file
  from the skeleton.
- Arguments:
  - `critic`: a lens of the critic.
  - `challenger`: a persona of the challenger.
  - `check`: a check.
  - `<name>`: the name of the new reviewer.

### /import-project

- Signature: `/import-project <git-url>`
- Purpose: bring an existing project into `projects/`.
- Description: clones through `scripts/forge-clone.py`, which reports
  the commit identity git resolves.
- Arguments: `<git-url>`, the address of the repository to clone.

### /forge

- Signature: `/forge [slug]` and `/forge <state> [slug]`
- Purpose: the state map of a project; or iterate the target artefact
  through its definition.
- Description: works the document chain. Bare, it gives the state
  map; with a target, it iterates that artefact.
- Arguments:
  - none: the state map of the project.
  - `<state>`: the state, that is the artefact, to iterate.
  - `[project-slug]`: the project.

### /ingest

- Signature: `/ingest [file] [slug] [--bundle name]`
- Purpose: store, register and index external input in `sources/`;
  bare, sweep `sources/`.
- Description: registers external input, a file or text pasted into
  the conversation, in `sources/`: it stores it, asks what it is for
  and catalogues it, nothing more.
- Arguments:
  - `[file-or-path]`: the input; left out, `sources/` is swept.
  - `[project-slug]`: the project.
  - `--bundle name`: register a set of related files as one bundle
    under that name.

### /render

- Signature: `/render <recipe> [slug]`
- Purpose: regenerate a render from its recipe.
- Description: regenerates a render from its recipe in `recipes/`.
- Arguments: `<recipe>`, the recipe; `[project-slug]`, the project.

### /publish

- Signature: `/publish <recipe> [slug]`
- Purpose: make the designed file from a render, through a model.
- Description: makes the designed `.pptx` or `.docx` from the render
  of a recipe, through a model; started by the principal only.
- Arguments: `<recipe>`, the recipe; `[project-slug]`, the project.

### /document

- Signature: `/document [slug]`
- Purpose: generate the documentation of the engine or of a project
  into `docs/`.
- Description: generates pages of one topic each and their index,
  from a map.
- Arguments: `[project-slug]`, the project.

### /recipe

- Signature: `/recipe [genre] [slug]`
- Purpose: compose or iterate a render recipe by genre; bare, the
  genre roster.
- Description: composes a render recipe by genre. Bare, it shows the
  genre roster; with a genre, a guided composition.
- Arguments: `[genre-or-recipe]`, a genre to compose or a recipe to
  iterate; `[project-slug]`, the project.

### /thread

- Signature: `/thread [text | THR.NNNN] [slug]`
- Purpose: work the threads of a project.
- Description: works the threads of a project, in three forms.
- Arguments:
  - bare: the open threads.
  - a text: the birth of a thread.
  - an ID (`THR.NNNN`): that thread taken up.
  - `[project-slug]`: the project.

### /work

- Signature: `/work [name] [slug]`
- Purpose: work a work product: its specification and its file; bare,
  the project's work products.
- Description: works a work product. Bare, it shows the roster of the
  project's work products; with a name, it iterates its specification
  and makes its file.
- Arguments: `[name]`, the work product; `[project-slug]`, the
  project.

### /critique

- Signature: `/critique [lens] [artefact | path] [slug]`
- Purpose: run a critic lens on the quality of the documents; bare,
  the lens roster.
- Description: runs a critic lens on the quality of a project's
  documents.
- Arguments: `[lens]`, the lens; `[artefact | path]`, the target;
  `[project-slug]`, the project.

### /challenge

- Signature: `/challenge [persona] [artefact | path] [slug]`
- Purpose: run a challenger persona against the substance; bare, the
  persona roster.
- Description: runs a challenger persona against the substance of any
  chain artefact.
- Arguments: `[persona]`, the persona; `[artefact | path]`, the
  target; `[project-slug]`, the project.

### /research

- Signature: `/research [--quick | --deep [--engine <name>]] <topic> [slug]`
- Purpose: research a topic from a plan the principal confirms first,
  quick or deep; indexed.
- Description: researches a topic from a plan the principal confirms
  first, on two model families, into a bundle of notes with a
  synthesis.
- Arguments:
  - `--quick`: one card on the session model alone, shown in one
    message before anything is searched; no plan review, no second
    engine, no synthesis, the note filed as a single note. It takes
    no `--engine`.
  - `--deep`: a plan of several cards, a bundle with a synthesis, on
    the session model.
  - `--deep --engine <name>`: adds a second engine beside the session
    model, which reviews the draft plan and takes every card; `<name>`
    is a row of the engine table of `scripts/forge-engine.py`, and the
    option may be repeated for a third engine.
  - without a depth word: Claude proposes the depth with its reason,
    and the principal decides.
  - `<topic>`: the topic; `[project-slug]`, the project.

### /ledger

- Signature: `/ledger [slug]`
- Purpose: state report from the ledger.
- Description: reports project state from the ledger.
- Arguments: `[project-slug]`, the project.

### /history

- Signature: `/history <ID> [slug]`
- Purpose: the history of one item: its wording today, its records,
  the archive rows and the citations, by a script; Claude adds a few
  sentences.
- Description: the history of one item by its ID, gathered by a
  script.
- Arguments: `<ID>`, the ID of the item; `[project-slug]`, the
  project.

### /check

- Signature: `/check [check] [slug]`
- Purpose: run a check on a project or on the engine; bare, the check
  roster.
- Description: runs a check on the conformance of a project or the
  engine with the conventions.
- Arguments: `[check]`, the check; `[project-slug]`, the project.

### /test

- Signature: `/test [pytest arguments]`
- Purpose: run the engine's tests; the sum back, a red test as pytest
  printed it.
- Description: runs pytest over `tests/`; nothing fixed, nothing
  written.
- Arguments: `[pytest arguments]`, passed on to pytest.

### /save

- Signature: `/save [slug] [-m "message"] [-F file] [--tag name] [--quick]`
- Purpose: save one repository, or every one with changes.
- Description: saves the forge to git: the light check, then commit
  and push, then how the runs on the remote ended; no renders.
- Arguments:
  - `[project-slug]`: the repository; left out, every one with
    changes.
  - `-m "message"`: the commit message, for a subject alone.
  - `-F file`: the commit message read from a file, for a message with
    a body.
  - `--tag name`: a tag.
  - `--quick`: leaves the light check out.

### /release

- Signature: `/release [slug] [-m "message"] [--tag name] [--auto]`
- Purpose: release one repository from `main`.
- Description: runs its tests, its checks with a walkthrough, the
  documentation, the README and the release notes, then `/save` with
  the release message and the tag at an approved major.
- Arguments:
  - `[project-slug]`: the repository.
  - `-m "message"`: the release message.
  - `--tag name`: a tag.
  - `--auto`: runs through and stops only at a serious thing.

### /pull

- Signature: `/pull [slug]`
- Purpose: look at the remote and, clean and behind, pull one
  repository or every one with an origin.
- Description: after a pull of the engine, the lines marked Action
  required are crossed and the checks are offered.
- Arguments: `[project-slug]`, the repository.

### /github

- Signature: `/github [number] [slug]`
- Purpose: take up what a visitor wrote on GitHub.
- Description: bare, it shows what waits; with a number, that issue or
  discussion is read and, on the principal's word, registered,
  threaded and answered.
- Arguments:
  - bare: what waits.
  - `[number]`: the issue or discussion to read.
  - `[project-slug]`: the project.

### /end

- Signature: `/end`
- Purpose: end a session: what lives only in the conversation, what is
  unsaved, what a shutdown would lose.
- Description: the same as the purpose.
- Arguments: none.

### /spinoff

- Signature: `/spinoff <project> <group> <slug>`
- Purpose: split a group into its own project.
- Description: spins a requirement group off into its own project, on
  the principal's explicit decision only.
- Arguments: `<source-project>`, the project; `<group-name>`, the
  group; `<new-slug>`, the slug of the new project.

### /migrate

- Signature: `/migrate [slug] [--comments | --blocker]`
- Purpose: bring a project to the shape of a release that changed the
  shape of files.
- Description: a dry run first, the migration on the principal's
  word, the origins of the threads judged, then `/save`.
- Arguments:
  - `[project-slug]`: the project.
  - `--comments`: replaces the skeletons' comments by the line that
    names the skeleton.
  - `--blocker`: brings a TBC's mark of blocking to the one wording.

### /man

- Signature: `/man [command | method | question]`
- Purpose: the forge's manual, read from its own definitions.
- Description: three forms of argument, and bare.
- Arguments:
  - bare: the commands and the working methods.
  - a command: its purpose, arguments and roster.
  - a method: its paragraph and skill.
  - a question in free words: the way the forge has for the need.

### /manual

- Signature: `/manual [command | method | question]`
- Purpose: alias of `/man`.
- Description: the forge's manual, read from its own definitions.
- Arguments: the same as `/man`.

## See also

- [Look up a command, or ask how to do something](../use/look-up-a-command.md): the same, printed in the session by `/man`, which also answers a need said in free words.
- [Add a command](../extend/add-a-command.md): adding a command of one's own, and how a command that writes waits for the principal's word.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
