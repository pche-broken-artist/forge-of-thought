---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 0561bb2c868464c2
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
arrived, and a research note is a durable answer to one question. This
page explains why both are immutable, why registering a source is not
the same as using it, and what an index of resources is for. It is
written for the user who works a project and for the evaluator who
wants to know how the forge treats outside material.

## What it is

A **source** is an external input: a transcript, an offer, a document,
a standard. It lives in the project's `sources/` directory under a
plain slug filename. It is immutable once registered.

A source has one form:

- text, such as an extract converted to Markdown, which then is the
  source;
- a functional binary, such as a deck template, a graphic or a logo,
  kept as a thing that is used.

Keeping both forms of one source is the exception, and it happens only
on the principal's explicit word. The principal is the person whose
thinking is forged and who has the final word on all content.

A page behind a web address is taken the same way. The address the
principal gives is his word for the download of that one page, and no
link on it is followed. Its extract is the source, cut to the page's
own content.

A **bundle** is a set of related files kept as one source in a
subdirectory `sources/<slug>/`, with one entry in the index. Examples
are a downloaded site with its index, or a document with its
attachments. A bundle is one of two things:

- a whole that arrived at once, immutable as a whole from its
  registration;
- a stream of one origin that keeps arriving (the issues of a
  repository, the minutes of a standing meeting), which grows by a new
  file at a time, each file immutable from its own registration.

What a visitor wrote on GitHub (an issue, a discussion or a pull
request) may be registered as a source in such a growing bundle, as
[Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md)
shows.

A **research** is a durable answer to one question, stored in the
project's `research/` directory rather than left in the conversation.
It is one of two shapes:

- a single note, for one question;
- a bundle, for several questions, with the plan and the synthesis at
  its head and one note per question per engine.

A research is immutable, like a source. A research is planned before
it is searched, as [How a research is made](the-research.md) explains.

Every `sources/` and `research/` directory carries an **index**, a
file named `00-INDEX.md`. It is a light catalogue in fixed free-text
fields, so that Claude and the principal know what resources exist and
what they are for without re-reading them.

## How it works

### Registering a source

A source is registered by `/ingest`, which stores, registers and
catalogues, and nothing more. The procedure is on
[Register a source](../use/register-a-source.md). Extracts are made by
one script of the forge, `scripts/doc2md.py`, never by ad-hoc parsing.
At registration every binary file gets one question: convert it to
Markdown or keep it as it is.

Before anything is stored, personal matter in the input stops the
command and Claude asks. Personal matter means a named private person,
an identifying detail, health, or anything of the kind.

### Registration is not intake

Registering a source does not mean using it. What a source is for is
individual: a standard to verify against, inspiration, a
counter-example, a meeting record, material to absorb. That purpose is
the source's Role, a free-text field of its index entry.

The Role is the principal's word. Claude asks what the source is for
before the entry is written, and never infers it unasked. The
principal answers with the role, or tells Claude to infer it. An
inferred role is written marked *(inferred)*.

The principal alone directs how and when a source is used. Source
content enters the intent (the trunk document of a project's chain)
only by his explicit act, cited with provenance to the file.

### Immutability and newer states

A source and a research note are never edited. A newer state of the
world is a new file:

- a changed situation is a new source beside the old one;
- an outdated research is a research run again;
- a document that arrives in a new version is a further file of a
  bundle of one origin, whose index says which file is the newest and
  which it supersedes.

Where a file in `sources/` changes after registration, `/ingest`
reports it with a question. In a project of kind `thought` this is a
breach of immutability to be settled. In a project of kind `library`
it is the owner's normal maintenance: the index entry is corrected and
its date moved.

### The index

The index tracks nothing: no processing state and no positions. It is
an automatic input of no command. A contradiction between the intent
and a resource is therefore not a finding of a reviewer. Claude reaches
for a file by its own judgement or when the principal asks.

The index is freely rewritten, while the files under it stay
immutable. A source entry carries these fields:

- **What:** what the resource is;
- **Origin:** where it came from;
- **Date:** best effort, from the content, the file or the ingest,
  never asked;
- **Form:** text, an extract of an original, or a binary;
- **Role:** what the source is for, in the principal's word;
- **Use for:** the questions it answers best.

A research entry carries **Question**, **Answer in short** and
**Consult when**.

A bundle keeps its own `00-INDEX.md` inside and appears in the top
index as one entry pointing into it. That makes two levels, never
deeper, and the top index never repeats the bundle's contents. The
bundle's index opens with a short paragraph on what the whole bundle
is, why it entered the sources, and whether it arrived whole or grows.

The ledger (the state of a project, made from its documents each time
it is read) holds registration only: a table of sources and a table of
research, with no content columns.

How a research is run is on
[Research a topic](../use/research-a-topic.md).

## Why

**One form per source.** The repository carries what the forge works
with, which is text. A binary nobody reads from git is weight without
use. A binary that is used as a thing is kept because it is used.

**A web page cut to its own content.** What a site puts around an
article is not the source. It may also carry personal matter of people
the article does not concern.

**Personal matter stops the command before the store.** A source is
immutable from its registration and travels into git. What has entered
cannot be taken back, so the question must come before the store.

**The Role asked before the entry is written.** The entry then carries
its role from its birth, and no later hand changes it.

**Source content enters only by the principal's act.** What someone
said in a meeting is never silently promoted to the principal's own
position.

**Sources and research are immutable.** They record a moment, a state
of the world the forge did not make and has no business editing. A
newer state is a new file so that every citation of the intent keeps
pointing at the text it was made from.

**The index tracks nothing.** It is a working aid, not a record of
thinking. A source may be a counter-example, a mere inspiration or a
record of what someone else said, so a contradiction with it is no
defect of the intent. The ledger holds registration only so that
nothing is described in two places.

**One shape for every index.** Role and Use for are what an index is
for, and a table does not carry them.

**Related files gathered in a bundle.** The inputs say that file-level
detail is not lost in a bundle: provenance in the intent cites
individual files by path. Why related files are gathered into one
source rather than registered one by one, the reason is not recorded.

## A worked example

A generic entry of a sources index, in the shape the template gives:

```markdown
### `<slug>.md`
- **What:** Minutes of a planning meeting on the rollout, two pages.
- **Origin:** <the meeting and who sent the minutes>
- **Date:** YYYY-MM-DD, from the content
- **Form:** extract of <slug>.docx
- **Role:** a meeting record: what others said, not the principal's position
- **Use for:** who raised which concern about the rollout dates
```

A generic entry of a research index:

```markdown
### `YYYY-MM-DD-<topic>.md`
- **Question:** <what the note set out to answer>
- **Answer in short:** <two or three lines of the conclusion>
- **Consult when:** <the situations in which the note is worth opening>
```

## See also

- [Take up what a visitor wrote on GitHub](../use/take-up-what-a-visitor-wrote.md):
  how an issue, a discussion or a pull request becomes a source.
- [Register a source](../use/register-a-source.md): the ingest
  procedure.
- [Research a topic](../use/research-a-topic.md): the research
  procedure.
- [How a research is made](the-research.md): how a research is planned
  before it is searched and kept honest.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
