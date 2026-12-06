---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: aaffbaa60ea77c70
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

This page lists every command of the forge with its signature, its purpose and its arguments, for the user, the extender and the evaluator. A command is typed in Claude Code (Anthropic's agent for the command line) as a slash and a name, and its definition is a skill file in `.claude/skills/<command>/SKILL.md`. In the signatures, `<x>` is an argument that must be given, `[x]` one that may be left out, and `|` separates alternatives. A project is named by its slug. The principal is whoever's thinking is being forged.

## The commands

| Command | Purpose | The skill file |
|---|---|---|
| `/setup` | First run after cloning the engine: prepare the instance | `.claude/skills/setup/SKILL.md` |
| `/new-project` | Scaffold a project by kind | `.claude/skills/new-project/SKILL.md` |
| `/new-artefact` | Add a new kind of artefact to the forge | `.claude/skills/new-artefact/SKILL.md` |
| `/new-reviewer` | Add a new reviewer to the forge | `.claude/skills/new-reviewer/SKILL.md` |
| `/import-project` | Bring an existing project into `projects/` | `.claude/skills/import-project/SKILL.md` |
| `/forge` | The state map of a project, or iterate one artefact | `.claude/skills/forge/SKILL.md` |
| `/ingest` | Store, register and index external input in sources/ | `.claude/skills/ingest/SKILL.md` |
| `/render` | Regenerate a render from its recipe | `.claude/skills/render/SKILL.md` |
| `/publish` | Make the designed file from a render, through a model | `.claude/skills/publish/SKILL.md` |
| `/document` | Generate the documentation into docs/ | `.claude/skills/document/SKILL.md` |
| `/recipe` | Compose or iterate a render recipe by genre | `.claude/skills/recipe/SKILL.md` |
| `/thread` | Work the threads of a project | `.claude/skills/thread/SKILL.md` |
| `/work` | Work a work product | `.claude/skills/work/SKILL.md` |
| `/critique` | Run a critic lens on the quality of the documents | `.claude/skills/critique/SKILL.md` |
| `/challenge` | Run a challenger persona against the substance | `.claude/skills/challenge/SKILL.md` |
| `/research` | Research a topic from a plan the principal confirms first | `.claude/skills/research/SKILL.md` |
| `/ledger` | State report from the ledger | `.claude/skills/ledger/SKILL.md` |
| `/history` | The history of one item | `.claude/skills/history/SKILL.md` |
| `/check` | Run a check on a project or on the engine | `.claude/skills/check/SKILL.md` |
| `/test` | Run the engine's tests | `.claude/skills/test/SKILL.md` |
| `/save` | Save one repository, or every one with changes | `.claude/skills/save/SKILL.md` |
| `/release` | Release one repository from `main` | `.claude/skills/release/SKILL.md` |
| `/pull` | Look at the remote and pull | `.claude/skills/pull/SKILL.md` |
| `/github` | Take up what a visitor wrote on GitHub | `.claude/skills/github/SKILL.md` |
| `/end` | End a session | `.claude/skills/end/SKILL.md` |
| `/spinoff` | Split a group into its own project | `.claude/skills/spinoff/SKILL.md` |
| `/migrate` | Bring a project to the shape of a release that changed the shape of files | `.claude/skills/migrate/SKILL.md` |
| `/man` | The forge's manual, read from its own definitions | `.claude/skills/man/SKILL.md` |
| `/manual` | Alias of `/man` | `.claude/skills/manual/SKILL.md` |

A command that writes starts on the principal's word, as every command's page says.

## Each command

### /setup

- Signature: `/setup`
- Purpose: first run after cloning the engine: prepare the instance.
- Description: first run after cloning the engine. It creates and fills `CLAUDE.local.md` by interview, sets the session model to the forge's default, and offers the forge's status line, the git identity per host, the global guard and the registration of the merge driver `ours`, written through `scripts/forge-config.py`. It never overwrites.
- Argument hint: none.

### /new-project

- Signature: `/new-project <slug>`
- Purpose: scaffold a project by kind: a thought project or a library.
- Description: scaffold a new project from templates, a thought project (the chain) or a library (material only). Files only, never git.
- Argument hint: `<slug>`

### /new-artefact

- Signature: `/new-artefact <name>`
- Purpose: add a new kind of artefact to the forge.
- Description: add a new kind of artefact to the forge: its position in the forge intent, its definition and template, its prefixes and its reviewers.
- Argument hint: `<name>`

### /new-reviewer

- Signature: `/new-reviewer <critic | challenger | check> <name>`
- Purpose: add a new reviewer to the forge: a lens of the critic, a persona of the challenger or a check.
- Description: add a new reviewer to the forge, with its decision in the forge intent and its agent file from the skeleton.
- Argument hint: `<critic|challenger|check> <name>`

### /import-project

- Signature: `/import-project <git-url>`
- Purpose: bring an existing project into `projects/`.
- Description: bring an existing project into projects/ by cloning through `scripts/forge-clone.py`, which reports the commit identity git resolves.
- Argument hint: `<git-url>`

### /forge

- Signature: `/forge [slug]` and `/forge <state> [slug]`
- Purpose: with no state, the state map of a project; with a state, iterate the target artefact through its definition.
- Description: work the document chain. Bare, it gives the state map; with a target, it iterates that artefact.
- Argument hint: `[target-state] [project-slug]`

### /ingest

- Signature: `/ingest [file | address] [slug] [--bundle name]`
- Purpose: store, register and index external input (a file, pasted text or a web page) in sources/; bare, it sweeps sources/.
- Description: register external input (a file, a web page by its address, or text pasted into the conversation) in sources/: store, ask what it is for, catalogue, nothing more.
- Argument hint: `[file | address] [project-slug] [--bundle name]`

### /render

- Signature: `/render <recipe> [slug]`
- Purpose: regenerate a render from its recipe.
- Description: regenerate a render from its recipe in recipes/.
- Argument hint: `<recipe> [project-slug]`

### /publish

- Signature: `/publish <recipe> [slug]`
- Purpose: make the designed file from a render, through a model.
- Description: make the designed .pptx or .docx from the render of a recipe, through a model. Started by the principal only.
- Argument hint: `<recipe> [project-slug]`

### /document

- Signature: `/document [slug]`
- Purpose: generate the documentation of the engine or of a project into docs/.
- Description: generate the documentation of the engine or of a project into docs/: pages of one topic each and their index, from a map.
- Argument hint: `[project-slug]`

### /recipe

- Signature: `/recipe [genre | recipe] [slug]`
- Purpose: compose or iterate a render recipe by genre; bare, it gives the genre roster.
- Description: compose a render recipe by genre. Bare, it gives the genre roster; with a genre, a guided composition.
- Argument hint: `[genre-or-recipe] [project-slug]`

### /thread

- Signature: `/thread [text | <ID>] [slug]`
- Purpose: work the threads of a project. Bare, it gives the open threads; a text is the birth of a thread; an ID takes that thread up.
- Description: work the threads of a project. Bare, the open threads; with a text, the birth of a thread; with an ID, that thread taken up.
- Argument hint: `[text | <ID>] [project-slug]`

### /work

- Signature: `/work [name] [slug]`
- Purpose: work a work product: its specification and its file; bare, it gives the project's work products.
- Description: work a work product. Bare, the roster of the project's work products; with a name, it iterates the specification and makes the file.
- Argument hint: `[name] [project-slug]`

### /critique

- Signature: `/critique [lens] [artefact | path] [slug]`
- Purpose: run a critic lens on the quality of the documents; bare, it gives the lens roster.
- Description: run a critic lens on the quality of a project's documents. Bare, the lens roster.
- Argument hint: `[lens] [artefact|path] [project-slug]`

### /challenge

- Signature: `/challenge [persona] [artefact | path] [slug]`
- Purpose: run a challenger persona against the substance; bare, it gives the persona roster.
- Description: run a challenger persona against the substance of any chain artefact. Bare, the persona roster.
- Argument hint: `[persona] [artefact|path] [project-slug]`

### /research

- Signature: `/research [--quick | --deep [--engine <name>]] <topic> [slug]`
- Purpose: research a topic from a plan the principal confirms first, quick or deep; the result is indexed.
- Description: research a topic from a plan the principal confirms first, quick or deep: one note, or a bundle of notes with a synthesis; a second model family where `--engine` names one.
- Argument hint: `[--quick | --deep [--engine <name>]] <topic> [project-slug]`

### /ledger

- Signature: `/ledger [slug]`
- Purpose: state report from the ledger.
- Description: report project state from the ledger.
- Argument hint: `[project-slug]`

### /history

- Signature: `/history <ID> [slug]`
- Purpose: the history of one item: its wording today, its records, the archive rows and the citations, by a script; Claude adds a few sentences.
- Description: the history of one item by its ID: its wording today, its records, the archive rows that mention it and every citation, gathered by a script. Claude adds a few sentences of its own.
- Argument hint: `<ID> [project-slug]`

### /check

- Signature: `/check [check] [slug]`
- Purpose: run a check on a project or on the engine; bare, it gives the check roster.
- Description: run a check on the conformance of a project or the engine with the conventions. Bare, the check roster.
- Argument hint: `[check] [project-slug]`

### /test

- Signature: `/test [pytest arguments]`
- Purpose: run the engine's tests; the sum back, a red test as pytest printed it.
- Description: run the engine's tests with pytest over tests/. It gives the sum back and a red test as pytest printed it; nothing is fixed, nothing written.
- Argument hint: `[pytest arguments]`

### /save

- Signature: `/save [slug] [-m "message"] [-F file] [--tag name] [--quick]`
- Purpose: save one repository, or every one with changes; `--quick` leaves out the check.
- Description: save the forge to git: the light check, then commit and push, then how the runs on the remote ended; no renders. `--quick` leaves the light check out.
- Argument hint: `[project-slug] [-m "message"] [-F file] [--tag name] [--quick]`

### /release

- Signature: `/release [slug] [-m "message"] [--tag name] [--auto]`
- Purpose: release one repository from `main`; `--auto` runs through and stops only at a serious thing.
- Description: release one repository from main: its tests, its checks with walkthrough, the documentation, README and release notes, then `/save` with the release message and the tag at an approved major. `--auto` runs through and stops only at a serious thing.
- Argument hint: `[project-slug] [-m "message"] [--tag name] [--auto]`

### /pull

- Signature: `/pull [slug]`
- Purpose: look at the remote and, when the repository is clean and behind, pull one repository or every one with an origin.
- Description: look at the remote and pull a clean repository that is behind; after a pull of the engine, the Action required lines are crossed and the checks are offered.
- Argument hint: `[project-slug]`

### /github

- Signature: `/github [number] [slug]`
- Purpose: take up what a visitor wrote on GitHub. Bare, it gives what waits; a number reads that issue or discussion, which is then registered, threaded and answered on the principal's word.
- Description: take up what a visitor wrote on GitHub. Bare, what waits; with a number, that issue or discussion read, and on the principal's word registered, threaded and answered.
- Argument hint: `[number] [project-slug]`

### /end

- Signature: `/end`
- Purpose: end a session: what lives only in the conversation, what is unsaved, what a shutdown would lose.
- Description: end a session: what lives only in the conversation, what is unsaved, what a shutdown would lose.
- Argument hint: none.

### /spinoff

- Signature: `/spinoff <project> <group> <slug>`
- Purpose: split a group into its own project.
- Description: spin a requirement group off into its own project, on the principal's explicit decision only.
- Argument hint: `<source-project> <group-name> <new-slug>`

### /migrate

- Signature: `/migrate [slug] [--comments | --blocker]`
- Purpose: bring a project to the shape of a release that changed the shape of files. `--comments` replaces the skeletons' comments by the line that names the skeleton; `--blocker` brings a TBC's mark of blocking to the one wording.
- Description: bring a project to the shape of a release that changed the shape of files: a dry run first, the migration on the principal's word, the threads' origins judged, then `/save`.
- Argument hint: `[project-slug] [--comments | --blocker]`

### /man

- Signature: `/man [command | method | [--deep] question]`
- Purpose: the forge's manual, read from its own definitions. A need in free words gets the way the forge has for it; with `--deep` before the question, also how the thing works in general.
- Description: the forge's manual, read from its own definitions. Bare, the commands and the working methods; with a command, its purpose, arguments and roster; with a method, its paragraph and skill; with a need in free words, the way the forge has for it; with `--deep` before it, also how the thing works in general.
- Argument hint: `[command | method | [--deep] question]`

### /manual

- Signature: `/manual …`
- Purpose: alias of `/man`; it takes the same arguments.
- Description: alias of `/man`, the forge's manual, read from its own definitions.
- Argument hint: `[command | method | [--deep] question]`

## See also

- [Look up a command, or ask how to do something](../use/look-up-a-command.md): the same, printed in the session by `/man`, which also answers a need said in free words.
- [Add a command](../extend/add-a-command.md): adding a command of one's own, and how a command that writes waits for the principal's word.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
