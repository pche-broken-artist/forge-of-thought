---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 0c8f82f4fb21d924
inputs:
  - CLAUDE.md#Prime directives
  - .claude/skills/docs-contract/SKILL.md#What must never reach a page or the map
  - projects/forge/10-intent.md#POS.0060
  - projects/forge/10-intent.md#POS.0250
  - projects/forge/10-intent.md#POS.1450
  - projects/forge/10-intent.md#POS.2010
---

# Languages

The forge gives each project exactly one output language, and it
writes every other document in English. This page explains which
language each kind of document is written in, what stays English in
every language and why. It is for the user who works with the forge
and for the evaluator who wants to understand how it handles more
than one language.

## What it is

A project's output language is the language its artefacts are
written in. The artefacts are the documents of the chain: the
intent, the assignment and every later layer. The project file
(`project.md`) declares this language in its `language` field. A
project whose file declares none writes in English.

The output language is the only language rule the forge sets for a
project. Everything the forge itself reads is in English. The
conversation runs in the language of the principal (the person whose
thinking is being forged). That language belongs to one instance
(one installation of the forge), not to the project.

## How it works

### The documents in the project's language

These documents are written in the project's language:

- the artefacts of the chain: the intent, the assignment and every
  later layer.
- the documentation: its pages are written in the project's
  language, as its artefacts are (see
  [The documentation](the-documentation.md)).
- a work specification: it follows the artefacts.

The file a work specification produces is in the language its
`## Making` section says.

### The documents always in English

These documents are always English, whatever the project's language:

- records: the entries in each versioned document's history.
- state: what the ledger (the table of the state of a project's
  documents, made when it is read) shows.
- research.
- recipes: the files a render is made from.

### English as the notation

English is the notation in every project, whatever its language.
The notation is made up of:

- the ID prefixes.
- the status words.
- the front-matter keys.
- the fixed labels of a user story, such as `Edge cases`, `Risks`,
  `Note`, `Questions` and `Reference`.
- the names of the forge's own things and of what it runs on, such
  as a thread, a hook, a state word, a render and a branch.

A conversation in another language keeps these names as they are.
It translates none of them.

### The verb of a requirement

The verb of a requirement follows the language of the artefact. In
English the obligation is "shall" and "shall not". An artefact in
another language uses that language's own verb of obligation. The
forge names no word of any other language. Why requirements are
written as obligations at all is explained in
[The assignment](the-assignment.md).

### The exceptions

The briefs are the one exception among the artefacts. A brief is
kept in whatever language it is written in.

A render (an output generated from the artefacts for an audience)
may be in any language its recipe declares, or in several. A
translation is itself a render. How a recipe declares its languages
is explained in [Renders and recipes](renders-and-recipes.md).

The README is English only. A translation of the README is a render.

### The conversation language

The conversation language is a setting of one instance, not a rule
of the forge as a system. It is set in the instance's own file
`CLAUDE.local.md` (see [Set up the forge](../start/setup.md)), and
every command reads it from there. It is never written into the
files that tell Claude how to work. It is never presented outward:
the README and the other outward-facing renders state only the
output-language rule.

### Translate on write

The conversation and the documents may be in different languages.
Claude translates on write: what is agreed in the conversation's
language is written into each document in that document's language.

## Why

Records, state, research and recipes are always English. They are
read by Claude, the reviewers and the checks, and never handed to
the recipients. One operating language lets these readers read every
project the same way.

The names of the forge's own things stay untranslated. A translated
name is a second word for one thing, and a second word hides which
mechanism is meant.

Why a project has only one output language is not recorded. Why the
briefs are kept in the language they are written in is not recorded.
Why the README is English only is not recorded.

## A worked example

A project `example-slug` has a project file that says
`language: fr`. The principal converses with Claude in Spanish.

- The intent and the assignment of `example-slug` are written in
  French. Their requirements use the French verb of obligation.
- The documentation pages of `example-slug` are in French.
- The history records of the intent and the assignment are in
  English. The research notes and the recipes are in English too.
- Every ID keeps its English prefix. Every header keeps its English
  status word and its English front-matter keys.
- A brief the principal wrote in Spanish stays in Spanish.
- A recipe for an executive summary may declare English and French.
  Its render is then made in both languages.
- In the Spanish conversation, a thread is still called a thread and
  a hook is still called a hook.
- When the principal agrees a change in Spanish, Claude writes it
  into the intent in French and records it in English.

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

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
