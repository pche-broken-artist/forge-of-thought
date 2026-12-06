---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 498676b656fe4f99
inputs:
  - CLAUDE.md#Document chain
  - CLAUDE.md#Document kinds
  - templates/index.md
  - templates/index-bundle.md
  - projects/forge/10-intent.md#POS.0050
  - projects/forge/10-intent.md#POS.0180
  - projects/forge/10-intent.md#POS.0840
  - projects/forge/10-intent.md#POS.1040
  - projects/forge/10-intent.md#POS.2060
---

# Sources and research

A source is an external input kept in a project as it arrived, and a
research is a durable answer to one question that Claude worked out.
This page explains why both are immutable, why registering a source
does not mean using it, and what the index beside them is for. It is
written for anyone who uses the forge and for anyone who weighs
whether its way of handling material can be trusted. The terms of
the forge are explained in one line each in the
[Glossary](../reference/glossary.md).

## What it is

The principal is the person whose thinking is being forged. He
decides what enters his work, and the two resource directories of a
project hold what he works from:

- `sources/`: external inputs, such as transcripts, offers,
  documents and standards.
- `research/`: answers Claude found to questions of the project.

A source is immutable once it is registered. It has a plain slug
filename, which is a short lower-case name joined by hyphens.

A source has one form. It is either text or a functional binary,
never both by default:

- Text: a file that is text already, or the Markdown extract of a
  binary, made by `scripts/doc2md.py` and never by ad-hoc parsing.
- A functional binary: a file kept as a thing that is used as it
  is, such as a deck template, a graphic or a logo.

Keeping both the original and its extract is the exception, and it
needs the principal's explicit word.

A page behind a web address is taken the same way. The address in
the principal's command is his word for downloading that one page.
No link on the page is followed. The extract is the source, cut to
the page's own content.

A set of related files is a bundle: a subdirectory
`sources/<slug>/` that counts as one source with one entry in the
index. Examples are a downloaded site with its index, or a document
with its attachments. A bundle is one of two things:

- A whole that arrived at once: immutable as a whole from its
  registration.
- A stream of one origin that keeps arriving, such as the issues of
  a repository or the minutes of a standing meeting: it grows, each
  new file added on the principal's word with its own entry, each
  file immutable from its own registration.

What a visitor wrote on GitHub, an issue or a discussion, may be
registered as a source in such a growing bundle, as
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)
describes.

A research is a durable answer to one question. A research of one
question is a single note. A research of several questions is a
bundle: the plan and the synthesis stand at its head, and below them
one note per question per engine (an engine here is the model family
that searched). A research note is immutable from its creation. A
research is planned before it is searched, as
[How a research is made](the-research.md) explains.

## How it works

### Registration is not intake

A source is registered through the ingest command, which stores,
registers and catalogues it and does nothing more; the steps are in
[Register a source](../use/register-a-source.md). Registering a
source does not mean that its content is used.

What a source is for is individual. It may be a standard to verify
against, an inspiration, a counter-example, a meeting record or
material to absorb. That purpose is the source's Role, a free-text
field of its index entry.

The Role is the principal's word. Before the entry is written,
Claude asks what the source is for. The principal answers with the
role, or tells Claude to infer it. An inferred role is written
marked *(inferred)*.

The principal alone directs how and when a source is used. When the
content of a source enters the intent (the project's central
artefact), it is his explicit act. That content is cited with
provenance to the file it came from.

Before a source is stored, personal matter stops the command, and
Claude asks the principal what to do. Personal matter is a named
private person, an identifying detail, health or anything of the
kind.

### A source that changes

A file dropped into `sources/` by hand is registered by the next
sweep of the ingest command. A file changed since its registration
is reported with a question. In a project of the kind `thought` a
changed source is a breach of immutability to be settled: a new
source beside it, the original restored, or the change knowingly
accepted. In a project of the kind `library` a change is the
owner's normal maintenance, and the index entry is corrected.

A newer state of anything recorded is a new file:

- A newer state of the world is a new source.
- A newer answer is a research run again.
- A document that arrives in a new version is a further file of a
  bundle of one origin, and the bundle's index says which file is the
  newest and which it supersedes.

### The index

Every `sources/` and `research/` directory carries a `00-INDEX.md`,
the resource index. It is a light catalogue of what exists there and
what it is for, in fixed fields of free text. A source's date,
origin and form are fields of its entry. The date is recorded on a
best-effort basis and never demanded from the principal.

A bundle keeps its own `00-INDEX.md` inside. It appears in the top
index as one entry pointing into it. There are two levels, never
deeper, and the top index never repeats what the bundle holds. The
opening paragraph of a bundle's index says whether the bundle
arrived whole or grows.

The index tracks nothing: no state of processing and no positions.
It is an automatic input of no command. A contradiction between the
intent and a resource is not a finding (a finding is the result of a
reviewer). Claude reaches for a file by its own judgement or when the
principal asks for it. The index is freely rewritten, while the files
under it stay immutable.

A research is made through the research command, as
[Research a topic](../use/research-a-topic.md) describes; its index
entry says the question, the answer in short and when to consult
it.

## Why

**One form per source.** The repository carries what the forge works
with, which is text. A binary nobody reads from git is weight without
use. A binary that is used as a thing is kept because it is used.

**A web page cut to its own content.** What a site puts around an
article is not the source. It may also carry personal matter of
people the article does not concern.

**Personal matter stops the command before the store.** A source is
immutable from its registration and travels into git. What has
entered cannot be taken back, so the question must come before the
store.

**The Role asked before the entry is written.** The entry then
carries its role from its birth, and no later hand changes it.

**Source content enters the intent only by the principal's act.** In
this way what someone said in a meeting is never silently promoted
to the principal's own position.

**Sources and research notes are immutable.** They record a moment:
a state of the world the forge did not make and has no business
editing. A newer state therefore goes into a new file. So every
citation of the intent keeps pointing at the text it was made from.

**Research is stored.** Durable findings are kept in `research/` and
not left in the conversation, because for key topics Claude looks up
current best practice rather than inventing.

**A bundle is one source.** The detail of single files is not lost:
provenance in the intent cites individual files by path, and the
bundle's index lists its contents. Why related files are gathered as
one source rather than registered one by one, the reason is not
recorded.

**The index tracks nothing and is read by no command.** It is a
working aid, not a record of thinking. A contradiction with a source
is not a finding, because the source may be a counter-example, a
mere inspiration or a record of what someone else said.

**One shape for every index.** Role and Use for are what an index is
for, and a table does not carry them.

## A worked example

A generic entry of a `sources/00-INDEX.md`, in the shape the
template gives, for a standard the principal wants to check his
work against:

```markdown
### `example-standard.md`
- **What:** A published standard for the structure of requirement
  documents, as a Markdown extract.
- **Origin:** The standard's publisher, downloaded as a PDF.
- **Date:** 2026-01-15, from the content
- **Form:** extract of example-standard.pdf
- **Role:** a standard to verify against
- **Use for:** checking whether the sections of an artefact match
  what the standard expects
```

The Form says the extract is the source and the PDF was not kept.
The Role is what the principal answered when Claude asked what the
source is for. Nothing in the entry says whether the standard has
been read or applied, because the index tracks nothing.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md):
  how an issue or a discussion becomes a source.
- [Register a source](../use/register-a-source.md): the ingest
  procedure.
- [Research a topic](../use/research-a-topic.md): the research
  procedure.
- [How a research is made](the-research.md): how a research is
  planned before it is searched and kept honest.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
