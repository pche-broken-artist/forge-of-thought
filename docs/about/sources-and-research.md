---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 480c379bcac6f69b
inputs:
  - CLAUDE.md#Document chain
  - .claude/reference/document-kinds.md
  - templates/index.md
  - templates/index-bundle.md
  - projects/forge/10-intent.md#POS.0050
  - projects/forge/10-intent.md#POS.0180
  - projects/forge/10-intent.md#POS.0840
  - projects/forge/10-intent.md#POS.1040
  - projects/forge/10-intent.md#POS.2060
---

# Sources and research

Sources and research are the two kinds of resource a project of the
forge keeps beside its documents. A source is an external input as it
arrived. A research is a durable answer to one question. This page
explains why both are immutable, why registering a source does not
mean using it, and what a research is for. It is written for the user
who brings material into a project and for the evaluator who wants to
know how outside material is kept apart from the principal's own
thinking. The principal is the person whose thinking is being forged.

## What it is

A **source** is an external input: a transcript, an offer, a
document, a standard. Sources live in the project's `sources/`
directory under plain slug filenames. Each source is immutable from
the moment it is registered.

A source has one form. It is either text or a functional binary,
never both by default:

- text: a file that is text already, or the Markdown extract of a
  binary, made by `scripts/doc2md.py`; the extract is then the
  source, and the original is not copied into the project.
- functional binary: a file used as a thing, such as a deck template,
  a graphic or a logo.

Keeping both forms is the exception, on the principal's explicit
word.

A page behind a web address is taken the same way. The address the
principal gives is his word for the download of that one page, and no
link on it is followed. The page's extract is the source, cut to the
page's own content.

A **bundle** is a set of related files kept as one source in a
subdirectory `sources/<slug>/`, such as a downloaded site with its
index or a document with its attachments. A bundle has one entry in
the directory's index and its own index inside. A bundle is one of
two things:

- a whole that arrived at once, immutable as a whole from its
  registration.
- a stream of one origin that keeps arriving, such as the issues of a
  repository or the minutes of a standing meeting; each new file is
  added with its own entry on the principal's word, and each file is
  immutable from its own registration.

The opening paragraph of the bundle's index says which of the two it
is. What a visitor wrote on GitHub, an issue or a discussion, may be
registered as a file of such a growing bundle ([Take up what a
visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)).

A **research** is a durable answer to one question, stored in
`research/` rather than left in the conversation. It is either a
single note or, for several questions, a bundle. Such a bundle has
the plan and the synthesis at its head and one note per question per
engine. A research is immutable once created. A research is planned
before it is searched ([How a research is made](the-research.md)).

Both kinds are listed in the [Glossary](../reference/glossary.md).

## How it works

### Registration is not intake

Registering a source stores, registers and catalogues it, and nothing
more ([Register a source](../use/register-a-source.md)). What a
source is for is individual. It may be a standard to verify against,
an inspiration, a meeting record or material to absorb.

That purpose is the principal's word. Before the index entry is
written, Claude asks what the source is for. The answer is written as
the free-text Role of the entry. The principal may instead tell
Claude to infer the role, and the inferred role is then written
marked *(inferred)*.

The principal alone directs how and when a source is used. Source
content enters the intent (the central document of a project's chain)
only by the principal's explicit act. It is then cited with
provenance to the file.

### Personal matter stops the store

Before a source is stored, personal matter in it stops the command,
and Claude asks the principal. Personal matter is a named private
person, an identifying detail, health, or anything of the kind.

### A newer state is a new file

A source or a research note is never edited. A newer state of the
world is a new file. A research that should be brought up to date is
run again. A document that arrives in a new version becomes a further
file of a bundle of one origin. The bundle's index then says which
file is the newest and which it supersedes.

### The resource index

Every `sources/` and `research/` directory carries a `00-INDEX.md`,
the resource index, and so does every bundle. It is a light catalogue
in fixed free-text fields. A source's date, origin and form are
fields of its entry. The date is recorded on a best-effort basis and
is never asked of the principal.

The fields of a source entry are:

- What: what the resource is.
- Origin: where it came from.
- Date: from the content, the file or the ingest.
- Form: text, an extract of an original, or a binary.
- Role: what the principal says the source is for.
- Use for: the questions it answers best.

The fields of a research entry are:

- Question: what the note set out to answer.
- Answer in short: the conclusion in a few lines.
- Consult when: the situations in which the note is worth opening.

A bundle appears in the top index as one entry pointing into its own
index. There are two levels and never more, and the top index never
repeats the bundle's contents.

The index tracks nothing: no processing state and no positions. It
is an automatic input of no command. A contradiction between the
intent and a resource is not a finding of a reviewer. Claude reaches
for a file by its own judgement or when the principal asks, for
example "check the assessment against the requirements in file X".
The index is freely rewritten, while the files under it stay
immutable.

How research is run in practice is described in [Research a
topic](../use/research-a-topic.md).

## Why

**One form per source.** The repository carries what the forge works
with, which is text. A binary nobody reads from git is weight without
use. A binary that is used as a thing is kept because it is used.

**A web page cut to its own content.** What a site puts around an
article is not the source. It may also carry personal matter of
people the article does not concern.

**Registration is not intake.** The role is asked before the entry is
written so that the entry carries it from its birth and no later hand
changes it. Source content enters the intent only by the principal's
explicit act so that what someone said, in a meeting for example, is
never silently promoted to the principal's own position.

**Immutability.** A source and a research note record a moment: a
state of the world the forge did not make and has no business
editing. A newer state is therefore a new file, so that every
citation of the intent keeps pointing at the text it was made from.

**Personal matter before the store.** A source is immutable from its
registration and travels into git. What has entered cannot be taken
back. The question must therefore come before the store.

**The index tracks nothing.** A source may be a counter-example, a
mere inspiration or a record of what someone else said. A
contradiction with it is therefore not a defect of the intent, and no
command confronts the chain with the material on its own. One shape
serves every index because Role and Use for are what an index is for,
and a table does not carry them.

**Research is stored.** Claude researches current best practice for
key topics rather than inventing. Durable findings are kept in
`research/` so that they are not left in the conversation.

**Bundles.** The inputs say what a bundle holds and that it is one
source with one entry; the reason a set of related files is gathered
into one source rather than kept as separate sources is not recorded.

## A worked example

A generic entry of a `sources/00-INDEX.md`, in the shape the template
`templates/index.md` gives:

```
### `example-standard`
- **What:** A published standard for the subject of the project, taken as a Markdown extract.
- **Origin:** The standard body's website.
- **Date:** 2026-01-15, from the content
- **Form:** extract of example-standard.pdf
- **Role:** a standard to verify against
- **Use for:** checking whether the intent's requirements cover what the standard demands
```

The Role line is what the principal answered when Claude asked what
the source is for. Had he told Claude to infer it, the line would
carry the mark *(inferred)*.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md): how an issue or a discussion becomes a source.
- [Register a source](../use/register-a-source.md): the ingest procedure.
- [Research a topic](../use/research-a-topic.md): the research procedure.
- [How a research is made](the-research.md): how a research is planned before it is searched and kept honest.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
