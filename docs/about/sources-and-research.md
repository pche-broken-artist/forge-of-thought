---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 2a8341752ac40fda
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
arrived. A research note is a durable answer to one question. This
page explains what each one is, why both are immutable, why
registering a source does not make it part of the thinking, and what
the index of each directory is for. It is written for anyone who uses
the forge and for anyone who weighs whether its way of handling
material can be trusted.

## What it is

**A source** is an external input: a transcript, an offer, a document,
a standard. Sources live in the `sources/` directory of a project,
under plain slug filenames. A source is immutable once it is
registered.

A set of related files is a **bundle**: a subdirectory
`sources/<slug>/` that counts as one source with one entry in the
index. Examples are a downloaded site with its index, or a document
with its attachments. A file that stands alone stays directly in
`sources/`.

**A research note** is a durable answer to one question, made by
Claude through the `/research` command and kept in `research/`. A
research of several questions is a bundle too: the plan and the
synthesis stand at its head, and below them one note per question per
engine. A research note is immutable from the moment it is made.

**A resource index** is the file `00-INDEX.md` that every `sources/`
and `research/` directory carries. It is a light catalogue of what the
directory holds and what each resource is for.

See the [Glossary](../reference/glossary.md) for every term of the
forge in one line.

## How it works

### One form per source

A file in `sources/` is either text or a functional binary, never
both by default.

When a binary file is registered (alone or inside a bundle), Claude
asks one question: convert it to Markdown?

- Yes: the forge's conversion script writes `sources/<slug>.md`. That
  extract is the source, and the original is not copied into the
  project.
- No: the binary is the source as a functional thing, such as a deck
  template, a graphic or a logo.

Keeping both forms is the exception, and it happens only on the
explicit word of the principal (the person whose thinking is being
forged). Extracts are always made by that one script, never by
parsing a file ad hoc.

A page behind a web address is taken the same way. The address in
the principal's command is his word to download that one page. No
link on the page is followed. The extract is the source, and it is cut
to the page's own content.

How a source is registered step by step is on the page
[Register a source](../use/register-a-source.md).

### Personal matter stops the registration

Before anything is stored, personal matter stops the command, and
Claude asks the principal what to do. Personal matter means a named
private person, an identifying detail, health, or anything of the
kind. This holds for a file and for text pasted into the conversation
alike.

### Registration is not intake

Registering a source only stores it, records it and catalogues it.
It does not make the source part of the principal's thinking.

What a source is for differs from source to source. It may be a
standard to verify against, an inspiration, a counter-example, a
meeting record or material to absorb. This purpose is the source's
**Role**, a free-text field of its index entry.

The Role is the principal's word. Before the entry is written, Claude
always asks what the source is for. The principal answers with the
role, or tells Claude to infer it. An inferred role is written marked
*(inferred)*.

The principal alone decides how and when a source is used. When
content of a source does enter the intent (the trunk document of a
project's chain), that is his explicit act. It is cited with
provenance to the file it came from.

### Bundles: whole or growing

A bundle is one of two things:

- A whole that arrived at once: it is immutable as a whole from its
  registration.
- A stream of one origin that keeps arriving, such as the issues of a
  repository or the minutes of a standing meeting: it grows, one new
  file at a time, each added on the principal's word with its own
  entry in the bundle's index, and each file immutable from its own
  registration.

The opening paragraph of the bundle's index says which of the two the
bundle is. Provenance in the intent still cites single files of a
bundle by their path, so no detail is lost by gathering them.

What a visitor wrote on GitHub (an issue or a discussion) may be
registered as a source in such a growing bundle, as the page
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)
describes.

### A newer state is a new file

A source or a research note is never edited. When the world it
recorded moves on, the newer state comes in as something new:

- a new source is registered beside the old one;
- a research is run again;
- a document that arrives in a new version becomes a further file of
  a bundle of one origin, whose index says which file is the newest
  and which one it supersedes.

What happens when a registered file is found changed depends on the
kind of project. In a project of thought it is a breach of
immutability, settled by a new source beside it, by restoring the
original or by accepting the change knowingly. In a library project it
is the normal case: the owner maintains the file, and its index entry
is corrected and its date moved.

### Research

Claude researches current best practice for key topics instead of
inventing. The durable findings are stored in `research/`, not left in
the conversation. A research is planned before it is searched, as the
page [How a research is made](the-research.md) explains. How to run
one is on the page [Research a topic](../use/research-a-topic.md).

### The index

Every `sources/` and `research/` directory carries a `00-INDEX.md`
made from the forge's index template. Each entry has fixed fields in
free text.

- A source entry has the fields What, Origin, Date, Form, Role and Use
  for. The date, the origin and the form of a source are kept here.
- The date is recorded on a best-effort basis, from the content, the
  file or the day of registration, and it is never asked of the
  principal.
- A research entry has the fields Question, Answer in short and
  Consult when.

A bundle keeps its own `00-INDEX.md` inside, and the top index shows
the bundle as one entry pointing into it. There are two levels, never
deeper, and the top index never repeats what the bundle holds.

The index tracks nothing: no state of processing and no positions. It
is an automatic input of no command. Claude reaches for a resource by
its own judgement or when the principal asks for it. The index is
freely rewritten, while the files it lists stay immutable.

## Why

**Why one form per source.** The repository carries what the forge
works with, and that is text. A binary nobody reads from git is weight
without use. A binary that is used as a thing is kept because it is
used.

**Why a web page's extract is cut to the page's own content.** What a
site puts around an article is not the source. It may also carry
personal matter of people the article does not concern.

**Why personal matter stops the command before the store.** A source is
immutable from its registration and travels into git. What has entered
cannot be taken back, so the question must come before the store.

**Why the Role is asked before the entry is written.** So that the
entry carries its role from its birth, and no later hand changes it.

**Why source content enters the intent only by the principal's
explicit act.** So that what someone said, in a meeting for example,
is never silently promoted to the principal's own position.

**Why a source and a research note are immutable.** They record a
moment: a state of the world the forge did not make and has no
business editing. A newer state is therefore a new file. That way
every citation in the intent keeps pointing at the text it was made
from.

**Why research is stored at all.** So that durable findings are kept
in `research/` and not left in a conversation.

**Why a bundle gathers related files.** The reason is not recorded.

**Why the index tracks nothing and feeds no command.** A contradiction
between the intent and a source is not a finding. The source may be a
counter-example, a mere inspiration or a record of what someone else
said. The index exists so that Claude and the principal know what
resources exist and what they are for without re-reading the files.

**Why every index has one shape of free-text fields.** Role and Use
for are what an index is for, and a table does not carry them.

## A worked example

A source entry in the index `sources/00-INDEX.md`, made from the
template, for an imagined standard registered as a Markdown extract:

```markdown
### `example-standard.md`
- **What:** A published standard for writing requirements, converted from its PDF.
- **Origin:** The standard's publisher, downloaded as a PDF.
- **Date:** 2026-01-15, from the content
- **Form:** extract of example-standard.pdf
- **Role:** a standard to verify against
- **Use for:** checking whether the wording of requirements follows the standard.
```

The Role says the principal wants the intent checked against this
standard. Registering it did not make it part of the intent. Had he
answered "infer it", the Role would end with *(inferred)*.

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md):
  how an issue or a discussion becomes a source.
- [Register a source](../use/register-a-source.md): the ingest
  procedure.
- [Research a topic](../use/research-a-topic.md): the research
  procedure.
- [How a research is made](the-research.md): how a research is planned
  before it is searched and kept honest.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
