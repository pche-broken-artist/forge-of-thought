---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 39793f0b6324a003
inputs:
  - CLAUDE.md#Prime directives
  - .claude/skills/docs-contract/SKILL.md#What must never reach a page or the map
  - projects/forge/10-intent.md#POS.0060
  - projects/forge/10-intent.md#POS.0250
  - projects/forge/10-intent.md#POS.1450
  - projects/forge/10-intent.md#POS.2010
---

# Languages

The forge sets one output language per project, and this page says
which language each kind of document carries and why. It is for the
user who starts a project in a language other than English and for
the evaluator who wants to know how the forge keeps several languages
apart.

## What it is

A project has one output language. It is declared in the project
file (`project.md`) under the key `language`, as an ISO 639-1 code.
Where the key is absent, the language is English.

The documents of a project fall into two groups by language:

- The documents handed to people (the recipients of an assignment,
  the readers of the documentation) are in the project's language.
- The documents the forge works with itself are always in English,
  whatever the project's language.

Beside these two groups stands the conversation language: the
language in which the principal (the person whose thinking is being
forged) talks with Claude. It belongs to one installation, not to a
project, and it is set where the forge is set up on a machine (see
[Set up the forge](../start/setup.md)).

## How it works

### In the project's language

- **The artefacts of the chain:** the intent, the assignment and
  every later layer.
- **A work specification:** it follows the artefacts.
- **The file of a work product:** it is in the language that the
  `## Making` section of its specification says.
- **The pages of the documentation:** they are written in the
  project's language, as its artefacts are (see
  [The documentation](the-documentation.md)).

The verb of a requirement follows the language of the artefact. In
English the obligation is "shall" and "shall not". An artefact in
another language uses that language's own verb of obligation. The
forge names no word of any other language. Why a requirement is
written as an obligation is explained in
[The assignment](the-assignment.md).

### Always in English

- **Records:** what changed in a document and why, and what was
  decided.
- **State:** what says where a project stands, the ledger among it
  (the file that holds the state of a project).
- **Research:** the durable answers to questions.
- **Recipes:** the versioned files that say how a render is made.

### English as the notation

English is the notation throughout, in every project and every
document. This covers:

- the prefixes of IDs;
- the status words, such as `draft` and `approved`;
- the keys of the front-matter;
- the fixed labels of a user story: `Edge cases`, `Risks`, `Note`,
  `Questions` and `Reference`;
- the names of the forge's own things and of what it runs on, such
  as a thread, a hook, a state word, a render and a branch.

A conversation in another language keeps these names as they are.
It translates none of them.

### The exceptions and the outputs

The briefs (`00-brief*.md`) are the one exception among the
artefacts. A brief is kept in whatever language it is written in.

A render (an output made for one audience from the artefacts) may be
in any language its recipe declares; how a recipe declares one or
several languages is told in
[Renders and recipes](renders-and-recipes.md). A translation is a
render.

The README is English only. A translation of the README is a render.

The conversation language never reaches a document of the project.
The README and the other renders that face outward state only the
rule of the output language.

What is said in the conversation is translated when it is written.
A document receives the language its kind carries, whatever language
the words arrived in.

## Why

Records, state, research and recipes are always English because they
are read by Claude, the reviewers and the checks. They are never
handed to the recipients. One operating language is what lets Claude,
the reviewers and the checks read every project the same way.

The names of the forge's own things stay untranslated because a
translated name is a second word for one thing. A second word hides
which mechanism is meant.

The conversation language is not a rule of the system. It is a fact
of one installation, set there and read from there, and it is never
presented outward.

The reason why a project has exactly one output language, rather than
several, is not recorded. The reason why the briefs are kept in the
language they are written in is not recorded. The reason why the
README is English only is not recorded.

## A worked example

A project `example-project` has a project file that declares
`language: de`. The principal talks with Claude in another language,
set for the installation.

- The brief stays in whatever language the principal wrote it in.
- The intent and the assignment are written in German. A requirement
  in them uses the German verb of obligation, never "shall".
- The IDs in the intent keep their English prefixes, its header says
  `status: draft`, and its front-matter keys stay English.
- A user story in a later layer is written in German, but its labels
  read `Edge cases`, `Risks` and `Reference`.
- The records of every change, the ledger and the research notes are
  written in English.
- A recipe is written in English. It declares that its render is in
  English, so the render is a translation of the German intent.
- The pages of the project's documentation are generated in German.
- When the principal speaks of "the thread" or "the render" in his
  conversation language, Claude keeps those words in English.
- No document of the project names the conversation language.

## See also

- [Set up the forge](../start/setup.md): where the conversation
  language is set.
- [Renders and recipes](renders-and-recipes.md): a recipe in several
  languages.
- [The documentation](the-documentation.md): the pages, generated in
  the project's language.
- [The assignment](the-assignment.md): the obligation of a
  requirement and why its verb follows the artefact's language.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
