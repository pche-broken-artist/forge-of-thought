---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 87fa872277a104b5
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

This page lists every command of the forge with its signature, its purpose and its arguments, for the user, the extender and the evaluator. A command is typed in a session (one conversation with Claude) by the principal, the person whose thinking is forged. The same facts are printed in the session by `/man`, as [Look up a command, or ask how to do something](../use/look-up-a-command.md) says.

A command that writes starts on the principal's word, as every command's page says.

In a signature, text in square brackets is optional, text in angle brackets is a placeholder, and a bar separates alternatives. `<ID>` stands for the ID of one item.

## Overview

| Command | Purpose | Skill file |
|---|---|---|
| `/setup` | first run after cloning the engine: prepare the instance | `.claude/skills/setup/SKILL.md` |
| `/new-project` | scaffold a project by kind: a thought project or a library | `.claude/skills/new-project/SKILL.md` |
| `/new-artefact` | add a new kind of artefact to the forge | `.claude/skills/new-artefact/SKILL.md` |
| `/new-reviewer` | add a new reviewer to the forge: a lens of the critic, a persona of the challenger or a check | `.claude/skills/new-reviewer/SKILL.md` |
| `/import-project` | bring an existing project into `projects/` | `.claude/skills/import-project/SKILL.md` |
| `/forge` | the state map of a project | `.claude/skills/forge/SKILL.md` |
| `/forge <state>` | iterate the target artefact through its definition | `.claude/skills/forge/SKILL.md` |
| `/ingest` | store, register and index external input, a file, pasted text or a web page, in sources/; bare = sweep sources/ | `.claude/skills/ingest/SKILL.md` |
| `/render` | regenerate a render from its recipe | `.claude/skills/render/SKILL.md` |
| `/publish` | make the designed file from a render, through a model | `.claude/skills/publish/SKILL.md` |
| `/document` | generate the documentation of the engine or of a project into docs/ | `.claude/skills/document/SKILL.md` |
| `/recipe` | compose or iterate a render recipe by genre; bare = the genre roster | `.claude/skills/recipe/SKILL.md` |
| `/thread` | work the threads of a project: bare = the open threads, a text = the birth of a thread, an ID = that thread taken up | `.claude/skills/thread/SKILL.md` |
| `/work` | work a work product: its specification and its file; bare = the project's work products | `.claude/skills/work/SKILL.md` |
| `/critique` | run a critic lens on the quality of the documents; bare = the lens roster | `.claude/skills/critique/SKILL.md` |
| `/challenge` | run a challenger persona against the substance; bare = the persona roster | `.claude/skills/challenge/SKILL.md` |
| `/research` | research a topic from a plan the principal confirms first, quick or deep; indexed | `.claude/skills/research/SKILL.md` |
| `/ledger` | state report from the ledger | `.claude/skills/ledger/SKILL.md` |
| `/history` | the history of one item: its wording today, its records, the archive rows and the citations, by a script; Claude adds a few sentences | `.claude/skills/history/SKILL.md` |
| `/check` | run a check on a project or on the engine; bare = the check roster | `.claude/skills/check/SKILL.md` |
| `/test` | run the engine's tests; the sum back, a red test as pytest printed it | `.claude/skills/test/SKILL.md` |
| `/save` | save one repository, or every one with changes; `--quick` without the check | `.claude/skills/save/SKILL.md` |
| `/release` | release one repository from `main`, tagged with its version, the engine's also on GitHub; `--auto` asks at the start, stops once before the save and otherwise only at a serious thing | `.claude/skills/release/SKILL.md` |
| `/pull` | look at the remote and, clean and behind, pull one repository or every one with an origin | `.claude/skills/pull/SKILL.md` |
| `/github` | take up what a visitor wrote on GitHub: bare = what waits, a number = that issue or discussion read, then registered, threaded and answered on the principal's word | `.claude/skills/github/SKILL.md` |
| `/end` | end a session: what lives only in the conversation, what is unsaved, what a shutdown would lose | `.claude/skills/end/SKILL.md` |
| `/spinoff` | split a group into its own project | `.claude/skills/spinoff/SKILL.md` |
| `/migrate` | bring a project to the shape of a release that changed the shape of files; `--comments` replaces the skeletons' comments by the line that names the skeleton; `--blocker` brings a TBC's mark of blocking to the one wording | `.claude/skills/migrate/SKILL.md` |
| `/man` | the forge's manual, read from its own definitions; a need in free words gets the way the forge has for it, with `--deep` also how the thing works in general | `.claude/skills/man/SKILL.md` |
| `/manual` | alias of `/man` | `.claude/skills/manual/SKILL.md` |

## Entries

### /setup

- Signature: `/setup`
- Purpose: first run after cloning the engine: prepare the instance.
- Description: First run after cloning the engine - create and fill CLAUDE.local.md by interview, set the session model to the forge's default, offer the forge's status line, the git identity per host, the global guard and the registration of the merge driver `ours`, written through `scripts/forge-config.py`; never overwrites
- Argument hint: none

### /new-project

- Signature: `/new-project <slug>`
- Purpose: scaffold a project by kind: a thought project or a library.
- Description: Scaffold a new project from templates - a thought project (the chain) or a library (material only); files only, never git
- Argument hint: `"<slug>"`

### /new-artefact

- Signature: `/new-artefact <name>`
- Purpose: add a new kind of artefact to the forge.
- Description: Add a new kind of artefact to the forge - its position in the forge intent, its definition and template, its prefixes, its reviewers
- Argument hint: `"<name>"`

### /new-reviewer

- Signature: `/new-reviewer <critic | challenger | check> <name>`
- Purpose: add a new reviewer to the forge: a lens of the critic, a persona of the challenger or a check.
- Description: Add a new reviewer to the forge - a lens of the critic, a persona of the challenger or a check, with its decision in the forge intent and its agent file from the skeleton
- Argument hint: `"<critic|challenger|check> <name>"`

### /import-project

- Signature: `/import-project <git-url>`
- Purpose: bring an existing project into `projects/`.
- Description: Bring an existing project into projects/ - clone through scripts/forge-clone.py, which reports the commit identity git resolves
- Argument hint: `"<git-url>"`

### /forge

- Signature: `/forge [slug]`
- Purpose: the state map of a project.
- Signature: `/forge <state> [slug]`
- Purpose: iterate the target artefact through its definition.
- Description: Work the document chain - bare = state map, with a target = iterate that artefact
- Argument hint: `"[target-state] [project-slug]"`

### /ingest

- Signature: `/ingest [file | address] [slug] [--bundle name]`
- Purpose: store, register and index external input, a file, pasted text or a web page, in sources/; bare = sweep sources/.
- Description: Register external input (a file, a web page by its address, or text pasted into the conversation) in sources/ - store, ask what it is for, catalogue, nothing more
- Argument hint: `"[file | address] [project-slug] [--bundle name]"`

### /render

- Signature: `/render <recipe> [slug]`
- Purpose: regenerate a render from its recipe.
- Description: Regenerate a render from its recipe in recipes/
- Argument hint: `"<recipe> [project-slug]"`

### /publish

- Signature: `/publish <recipe> [slug]`
- Purpose: make the designed file from a render, through a model.
- Description: Make the designed .pptx or .docx from the render of a recipe, through a model - started by the principal only
- Argument hint: `"<recipe> [project-slug]"`

### /document

- Signature: `/document [slug]`
- Purpose: generate the documentation of the engine or of a project into docs/.
- Description: Generate the documentation of the engine or of a project into docs/ - pages of one topic each and their index, from a map
- Argument hint: `"[project-slug]"`

### /recipe

- Signature: `/recipe [genre | recipe] [slug]`
- Purpose: compose or iterate a render recipe by genre; bare = the genre roster.
- Description: Compose a render recipe by genre - bare = genre roster, with a genre = guided composition
- Argument hint: `"[genre-or-recipe] [project-slug]"`

### /thread

- Signature: `/thread [text | <ID>] [slug]`
- Purpose: work the threads of a project: bare = the open threads, a text = the birth of a thread, an ID = that thread taken up.
- Description: Work the threads of a project - bare = the open threads, with a text = the birth of a thread, with an ID = that thread taken up
- Argument hint: `"[text | <ID>] [project-slug]"`

### /work

- Signature: `/work [name] [slug]`
- Purpose: work a work product: its specification and its file; bare = the project's work products.
- Description: Work a work product - bare = the roster of the project's work products, with a name = iterate its specification and make its file
- Argument hint: `"[name] [project-slug]"`

### /critique

- Signature: `/critique [lens] [artefact | path] [slug]`
- Purpose: run a critic lens on the quality of the documents; bare = the lens roster.
- Description: Run a critic lens on the quality of a project's documents - bare = lens roster
- Argument hint: `"[lens] [artefact|path] [project-slug]"`

### /challenge

- Signature: `/challenge [persona] [artefact | path] [slug]`
- Purpose: run a challenger persona against the substance; bare = the persona roster.
- Description: Run a challenger persona against the substance of any chain artefact - bare = persona roster
- Argument hint: `"[persona] [artefact|path] [project-slug]"`

### /research

- Signature: `/research [--quick | --deep [--engine <name>]] <topic> [slug]`
- Purpose: research a topic from a plan the principal confirms first, quick or deep; indexed.
- Description: Research a topic from a plan the principal confirms first, quick or deep - one note, or a bundle of notes with a synthesis; a second model family where `--engine` names one
- Argument hint: `"[--quick | --deep [--engine <name>]] <topic> [project-slug]"`

### /ledger

- Signature: `/ledger [slug]`
- Purpose: state report from the ledger.
- Description: Report project state from the ledger
- Argument hint: `"[project-slug]"`

### /history

- Signature: `/history <ID> [slug]`
- Purpose: the history of one item: its wording today, its records, the archive rows and the citations, by a script; Claude adds a few sentences.
- Description: The history of one item by its ID - its wording today, its records, the archive rows that mention it and every citation, gathered by a script; Claude adds a few sentences of its own
- Argument hint: `"<ID> [project-slug]"`

### /check

- Signature: `/check [check] [slug]`
- Purpose: run a check on a project or on the engine; bare = the check roster.
- Description: Run a check on the conformance of a project or the engine with the conventions - bare = check roster
- Argument hint: `"[check] [project-slug]"`

### /test

- Signature: `/test [pytest arguments]`
- Purpose: run the engine's tests; the sum back, a red test as pytest printed it.
- Description: Run the engine's tests - pytest over tests/, the sum back, a red test as pytest printed it; nothing fixed, nothing written
- Argument hint: `"[pytest arguments]"`

### /save

- Signature: `/save [slug] [-m "message"] [-F file] [--tag name] [--quick]`
- Purpose: save one repository, or every one with changes; `--quick` without the check.
- Description: Save the forge to git - the light check, then commit and push, then how the runs on the remote ended; no renders; --quick leaves the light check out
- Argument hint: `'[project-slug] [-m "message"] [-F file] [--tag name] [--quick]'`

### /release

- Signature: `/release [slug] [-m "message"] [--tag name] [--auto]`
- Purpose: release one repository from `main`, tagged with its version, the engine's also on GitHub; `--auto` asks at the start, stops once before the save and otherwise only at a serious thing.
- Description: Release one repository from main - its tests, its checks with walkthrough, the documentation, README and release notes, then /save with the release message and the tag of the version, and for the engine its release on GitHub; --auto asks at the start, stops once before the save and only at a serious thing besides
- Argument hint: `'[project-slug] [-m "message"] [--tag name] [--auto]'`

### /pull

- Signature: `/pull [slug]`
- Purpose: look at the remote and, clean and behind, pull one repository or every one with an origin.
- Description: Look at the remote and pull a clean repository that is behind; after a pull of the engine, the Action required lines crossed and the offer of the checks
- Argument hint: `"[project-slug]"`

### /github

- Signature: `/github [number] [slug]`
- Purpose: take up what a visitor wrote on GitHub: bare = what waits, a number = that issue or discussion read, then registered, threaded and answered on the principal's word.
- Description: Take up what a visitor wrote on GitHub - bare = what waits, with a number = that issue or discussion read, and on the principal's word registered, threaded and answered
- Argument hint: `"[number] [project-slug]"`

### /end

- Signature: `/end`
- Purpose: end a session: what lives only in the conversation, what is unsaved, what a shutdown would lose.
- Description: End a session - what lives only in the conversation, what is unsaved, what a shutdown would lose
- Argument hint: none

### /spinoff

- Signature: `/spinoff <project> <group> <slug>`
- Purpose: split a group into its own project.
- Description: Spin a requirement group off into its own project (principal's explicit decision only)
- Argument hint: `"<source-project> <group-name> <new-slug>"`

### /migrate

- Signature: `/migrate [slug] [--comments | --blocker]`
- Purpose: bring a project to the shape of a release that changed the shape of files; `--comments` replaces the skeletons' comments by the line that names the skeleton; `--blocker` brings a TBC's mark of blocking to the one wording.
- Description: Bring a project to the shape of a release that changed the shape of files - a dry run first, the migration on the principal's word, the threads' origins judged, then /save
- Argument hint: `"[project-slug] [--comments | --blocker]"`

### /man

- Signature: `/man [command | method | [--deep] question]`
- Purpose: the forge's manual, read from its own definitions; a need in free words gets the way the forge has for it, with `--deep` also how the thing works in general.
- Description: The forge's manual, read from its own definitions - bare = the commands and the working methods, with a command = its purpose, arguments and roster, with a method = its paragraph and skill, with a need in free words = the way the forge has for it, with --deep before it also how the thing works in general
- Argument hint: `"[command | method | [--deep] question]"`

### /manual

- Signature: `/manual …`
- Purpose: alias of `/man`.
- Description: Alias of /man - the forge's manual, read from its own definitions
- Argument hint: `"[command | method | [--deep] question]"`

## See also

- [Look up a command, or ask how to do something](../use/look-up-a-command.md): the same, printed in the session by `/man`, which also answers a need said in free words.
- [Add a command](../extend/add-a-command.md): adding a command of one's own, and how a command that writes waits for the principal's word.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
