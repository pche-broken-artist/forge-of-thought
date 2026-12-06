---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: af8536260f599683
inputs:
  - CLAUDE.md#Repository layout
  - .claude/reference/repository-layout.md
  - .claude/reference/project-layout.md
  - .claude/reference/development.md#The system's own project
  - projects/README.md
  - templates/project.md
  - projects/forge/10-intent.md#POS.0550
  - projects/forge/10-intent.md#POS.0760
  - projects/forge/10-intent.md#POS.0940
  - projects/forge/10-intent.md#POS.0950
  - projects/forge/10-intent.md#POS.0960
  - projects/forge/10-intent.md#POS.1590
  - projects/forge/10-intent.md#POS.0970
  - projects/forge/10-intent.md#POS.1020
  - projects/forge/10-intent.md#POS.1030
  - projects/forge/10-intent.md#POS.1540
  - projects/forge/10-intent.md#POS.1980
  - projects/forge/10-intent.md#REJ.0140
  - projects/forge/10-intent.md#REJ.0150
  - projects/forge/40-solution-design.md#SOL.0500
  - projects/forge/40-solution-design.md#SOL.0510
  - projects/forge/40-solution-design.md#SOL.0930
---

# Projects and the engine

The engine is the one public git repository of Forge of Thought.
It holds the core and nothing else, and every project is a git
repository of its own that the engine does not know. This page
explains how the engine and the projects stand to each other: what a
project is under git and outside it, what the project file declares,
what a library is, and why the forge's own project is one repository
among the others. It is written for anyone who uses the forge,
extends it or weighs whether to adopt it.

## What it is

The engine is what you clone. It holds the universal core in its
root:

- `CLAUDE.md`: what Claude, the assistant the forge runs on, is told.
- `README.md` and the other root files: for humans.
- `templates/`: the skeletons every new file is made from.
- `scripts/`: the scripts of the forge.
- `.claude/`: the commands, the agents and what they read on demand.
- `docs/`: this documentation.
- `tests/` and `tmp/`: the engine's tests and its working folder.

It holds no project. The root, file by file, is listed on
[Repository layout](../reference/repository-layout.md).

Every project lives in a directory of its own, `projects/<slug>/`,
and is a git repository of its own. It may have any remote and any
visibility, or none. The engine's `.gitignore` ignores everything
under `projects/` but one file: the directory's own `README.md`.
That file stays in the engine so that a clone of the engine has the
directory and a line on what belongs in it.

The forge's own project, `projects/forge`, holds the thinking behind
the engine. It is one project among the others: a repository of its
own beside the engine, public under the same account.

The diagram shows the three parts as they lie on the disk of
someone who develops the engine. A user who only works with the
forge has the engine and his own projects, and no `projects/forge`.

```
forge-of-thought/                  the engine: one public repository
├── CLAUDE.md, README.md, ...      the root files
├── templates/  scripts/  .claude/  docs/  tests/  tmp/
└── projects/                      ignored by the engine's git
    ├── README.md                  the one file the engine keeps here
    ├── forge/                     the forge's own project:
    │                              a public repository of its own
    ├── <slug>/                    a thought project:
    │                              a repository of its own, any remote
    └── lib-<name>/                a library: a repository of its own
```

## How it works

### A project under git and a project outside git

A project is under git when git names its directory as the top of a
repository. That is the one question the scripts ask. They ask git
for the top of the repository and compare the resolved paths, so a
linked directory is judged the same way as a plain one. They never
look for a `.git` directory themselves. The reason git is asked
instead is not recorded.

A project whose top lies elsewhere is a project outside git. So is a
project with no repository at all. An example of the first is a
project that is a directory inside someone else's larger repository.
For a project outside git, the forge writes its files to disk and
runs no git on it. The repository above it belongs to its owner and
is asked nothing, not even what it tracks.

The engine creates files only. `git init` and the remote are your
own one-off act: `/new-project` never touches git. A project that
starts outside git is a property of that project, not a defect. A
project kept local, with no repository or with a repository and no
origin, is a legitimate shape for a sensitive project. The second
keeps the history that the renders and the recipes rely on. The
first does not.

A project that lives elsewhere comes in by hand, as a copy or a link
into `projects/`. The forge knows it from then on. A project in a
repository of its own is brought in with `/import-project`, as
[Bring in an existing project](../use/bring-in-an-existing-project.md)
shows.

### The project file

Every project has a project file, `project.md`, written once when the
project is created. It declares three things:

- `project`: the slug of the project.
- `kind`: `thought` (a project with the chain of documents) or
  `library` (shared material, no chain). The default is `thought`.
- `language`: the language of the project's artefacts, as an ISO 639-1
  code.

The rules of each kind live in the engine. The project carries only
the marker of its kind. What else a new project is made of is
described on [Start a project](../use/start-a-project.md).

### A library

A library is a project of kind `library`, its slug prefixed `lib-`.
It is a collection of documents used across projects, kept in a
repository of its own and so with a visibility of its own. Its
documents are maintained by an owner who is also their author.

Another project cites a library document by its path. That citation
is a dependency between two repositories, taken knowingly:

- Only someone who has both repositories can read the cited document.
- The citation carries no version, because the library document is a
  moving target by design.
- The citing project registers it in the Dependencies table of its
  ledger (the file of state the forge builds from the documents).

How a library is used is shown on
[Share material through a library](../use/share-material-through-a-library.md).

### The forge's own project beside the engine

The forge's own project is a repository named `forge`. The name
lets `/import-project` bring it into `projects/forge` without a
rename.

A user clones the engine alone, and nothing he runs reads the forge's
own project. Whoever develops the engine clones the project beside
it, because the commands of the engine's author read it:

- `/check engine`
- `/document`
- `/release forge`
- `/new-artefact`
- the renders of the README, the release notes and CONTRIBUTING.

The paths `projects/forge/...` that the documentation cites are the
paths of that clone. How a contributor works with the two
repositories side by side is on
[Make a change to the forge](../extend/how-a-change-is-made.md).

What stays special about the forge's own project lies in its recipes
(the versioned files that say how a render is made), not in the
scripts. The project's root renders, such as the engine's README and
release notes, land in the engine's root by the `output:` path of
their recipe. A release of the engine therefore lands in two commits:

- one in the forge's own project, with its documents;
- one in the engine, with its derived files.

Renders and their recipes are explained on
[Renders and recipes](renders-and-recipes.md).

### What the word `forge` names

The word `forge` names different things in two groups of commands:

- In the commands of git (`/save`, `/pull`, the branch script
  `forge-branch` and `/release`), `forge` names the whole: the
  engine's repository and the forge's own project beside it, where it
  is cloned. Each gets its own commit. A release puts one tag on both
  under one name, so that one release is one tag in both
  repositories. The two are labelled `forge (engine)` and
  `forge (project)`.
- In the commands over documents, `forge` is the project.

### Instance facts and the forge's behaviour

An instance is one installation of the forge. The facts of an
instance (who the principal is, the person whose thinking is forged,
named by role; the language of the conversation; the handle the
principal signs records with) live in `CLAUDE.local.md`. That file
is kept out of the engine's repository. Git identities such as names
and e-mail addresses live in the user's own git configuration,
outside the engine.

The forge's behaviour lives in the engine, never in the assistant's
private memory. Claude Code keeps a memory per directory outside the
repository. Whatever Claude learns there about how the forge should
work is written into `CLAUDE.md`, the commands or the templates and
removed from that memory. The memory keeps only what is personal to
one principal.

### Versions and public files

A project records no engine version: it is measured against the
conventions of the engine as it stands, as
[Upgrades and migration](upgrades-and-migration.md) explains.

The engine is the one public place of an instance, so what a project
shows in public goes out as a file into the engine, as
[The public folders of the engine](the-public-folders.md) describes.

## Why

The engine and the forge's own project hold nothing sensitive and no
instance facts, so both are public. Users keep their projects
wherever they choose. They answer themselves for what those projects
contain and where they live, decks with a company's branding
included. Keeping every project in a repository of its own under an
ignored `projects/` holds both sides apart.

The engine does not know the projects. Upgrading the engine is
therefore a pull of the engine alone, and a project carries no record
of which engine made it.

The project file exists because the slug, the kind and the language
need a home that git keeps. The ledger, where they stood before, is
made at read time and never enters git.

The kind lives in the project file as a marker only. A project's
optional `CLAUDE.md` stays polish and never carries the rules of a
kind, because that would copy the engine into the project.

A library citation is registered in the ledger, because a dependency
taken knowingly means written down where state lives. Otherwise it
is discovered only when a render loses its template.

The forge's behaviour is kept out of the assistant's memory so that
every instance of the forge behaves the same. A new user meets the
same forge as the principal does.

The forge's own project is a repository of its own, chosen against a
filtered branch of the engine for users. The choice became possible
once the ledger was made at read time and nothing on a user's path
read the project. Any further reason for preferring it is not
recorded.

### The shapes rejected

- Git submodules, subtree and worktrees: they model a dependency, and
  the relation between the engine and a project is not one.
- The engine as a template repository, or the engine copied into each
  project: every comparable project that does so ends in manifests,
  override layers and migrations.
- A plugin as the only shape, for now: the reason is not recorded.
- A `local/` folder as the home of files kept off the public
  repository: it existed only to keep such material out of the
  repository, and the ignored `projects/` now does that. Shared files
  such as deck templates live in a library and are named by path.
- A filtered branch of the engine for users, in place of a repository
  of its own for the forge's own project.

## A worked example

You clone the engine. Under `projects/` you find only its
`README.md`.

You run `/new-project my-project`. The forge creates the files of
`projects/my-project/`, its project file among them, and touches no
git. Git names no repository whose top is `projects/my-project/`,
so for the forge this is a project outside git. Its files are
written to disk, and no git runs on it.

You run `git init` inside `projects/my-project/` and give it a
remote of your choice, or none. Git now names that directory as the
top of a repository. The project is under git, and the git scripts
serve it from then on. The engine's own repository still records
nothing of it.

Later you want a project that lives as a directory inside a larger
repository of yours. You link it into `projects/`. Git names the
larger repository's directory as the top, not the project's, so
the forge treats it as a project outside git: it writes the
project's files and asks the larger repository nothing.

## See also

- [Start a project](../use/start-a-project.md): what `/new-project`
  creates for a thought project and for a library.
- [Share material through a library](../use/share-material-through-a-library.md):
  using a library.
- [Bring in an existing project](../use/bring-in-an-existing-project.md):
  cloning a project, the forge's own among them, into `projects/`.
- [Upgrades and migration](upgrades-and-migration.md): why a project
  records no engine version and how it follows the engine.
- [The public folders of the engine](the-public-folders.md): the
  public files a project sends into the engine.
- [Renders and recipes](renders-and-recipes.md): the renders, the
  root renders of the forge's own project among them.
- [Make a change to the forge](../extend/how-a-change-is-made.md): how
  a contributor works with the engine and the forge's own project
  side by side.
- [Repository layout](../reference/repository-layout.md): the layout,
  file by file.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
