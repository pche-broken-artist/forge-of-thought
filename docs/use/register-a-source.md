---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 309cf7f289705c3b
inputs:
  - .claude/skills/ingest/SKILL.md
  - scripts/doc2md.py
  - templates/index.md
  - templates/index-bundle.md
---

# Register a source

This page shows how to store, register and catalogue external input
with `/ingest`: a file, a web page or text pasted into the
conversation. It is for you, the principal (the person whose thinking
is being forged), when material from outside arrives and the project
should know it exists.

## When to use it

Use it when something from outside the project arrives: a transcript,
an offer, a standard, a page on the web, a few pasted lines. Registering
is only storing and cataloguing. It is not intake: nothing of the
source is carried into your documents until you direct it. The reasons
are on [Sources and research](../about/sources-and-research.md).

## The command

```
/ingest [file | address] [slug] [--bundle name]
```

The second argument is the slug of the project; where it is ambiguous,
Claude asks. A typed example for a file:

```
/ingest sources/vendor-offer.docx my-project
```

What the first argument does:

- A file: that document is registered.
- No argument but text pasted into the conversation: the text is
  stored as `sources/<slug>.md`, with a two-line header (origin: pasted
  into the conversation; date).
- A web address starting with `http://` or `https://`: the one page
  behind it is the source. Your command is your word for its download.
  No link on the page is followed.
- `--bundle <name>`: the file goes into a bundle of one origin that
  keeps arriving.
- Nothing: a sweep for files in `sources/` not yet registered, and a
  report of files changed since registration.

## What happens

1. **Personal matter stops the command.** If the text carries personal
   matter (a named private person, an identifying detail, health,
   anything of the kind), Claude stops before storing and asks: store
   as it is, redact before registration, or drop. You should now see
   that question, and nothing stored yet.
2. **The input is stored.** A file is copied into `sources/` under a
   short descriptive slug, with no date in the name. On a name
   collision the slug gets the suffix `-2`. You should now see the file
   under `sources/`.
3. **A web address is downloaded and cut.** `scripts/doc2md.py`
   downloads the page into the engine's working folder and converts
   it. The extract `sources/<slug>.md` is the source, with no question
   of conversion. It is cut without a question to the page's own
   content: what the site puts around it goes (menu, search, tracking
   images, the author's card, the newsletter, the footer). The content
   stays word for word, with its title, date and author. You should now
   see a reply that says what was cut.
4. **Every binary gets one question.** For each PDF, Word, PowerPoint,
   Excel or similar file Claude asks: convert to Markdown?
   - Yes: `scripts/doc2md.py` makes the extract, and the extract is the
     source. The original is not copied into the project.
   - No: the binary is the source as a functional thing (a deck
     template, a graphic, a logo). It is stored and indexed as it is,
     with no extract.

   Text files get no question. You should now see the one question for
   each binary, and for a text file none.
5. **Claude asks what the source is for.** The answer is the source's
   Role in the index. You can instead tell Claude to infer it. Then
   Claude writes what the file itself declares and marks it as
   inferred. Nothing of the source is written to the index before you
   answer. You should now see one question, "what is it for?".
6. **The index entry is written.** It goes into `sources/00-INDEX.md`,
   which is created if missing. The entry holds:
   - What: what the source is.
   - Origin: where it came from.
   - Date: the source's date, found for free, never asked. It comes
     from the content, else from the file, else it is the day of
     registration; the entry says which. For a web page it is the
     page's own date where the page gives one.
   - Form: text, extract of the original, or binary.
   - Role: your answer from the step before.
   - Use for: what to reach for the source for.

   You should now see the new entry in the index.
7. **The reply.** It is two lines at most: the file stored and its
   index entry, and what the source adds to the intent in one line, or
   "nothing new". There is no analysis of the content and no next step
   implied.

### A bundle

A related set that arrives whole, such as a downloaded site with its
index, is stored as `sources/<slug>/`: one source, one entry, pointing
to the bundle's own index. A bundle goes two levels deep and no
deeper. If it arrives without an index, Claude makes one from the
template. If it arrives with one, Claude checks it against the actual
contents and reports gaps. The question of the Role is asked once for
the whole.

A bundle of one origin that keeps arriving grows. With `--bundle
<name>` and no such bundle yet, the bundle is born at its first file,
its index saying that it grows. If it exists and grows, the file is
stored inside it and gets its own entry in the bundle's index. If it
exists and arrived whole, Claude refuses and says why. Each file of a
growing bundle is immutable from its own registration, and each new
file gets one Role question of its own.

### A sweep

With no argument, Claude registers every file in `sources/` that has
no index entry, one source at a time, with the questions above. A
subdirectory is registered as one bundle, never file by file. A file
inside a bundle without an entry is offered for registration in that
bundle. A new subdirectory is asked whether it grows.

Claude also reports files changed since registration, each with a
question of what to do. In a thought project a change is a breach of
immutability. You can register the file beside as a new source, restore
it, or accept the change on your word. In a library a changed document
is its owner's ordinary maintenance: the index entry is updated, its
Date included, and nothing else. A changed source is never silently
re-registered.

### A document of another project

A document that lives in another project, a library's among them, is
not copied. Claude adds an index entry that names its path and says
what it is for. The ledger finds the citation by itself. See
[Share material through a library](share-material-through-a-library.md).

## What you have afterwards

- The source in `sources/`, immutable from its registration. A file
  once in the index is never renamed or modified.
- An entry in `sources/00-INDEX.md` with its Role, Date and Form.
- The ledger remade, so that it sees the new source.

Nothing of the source has entered your intent or any other document.

## If something goes wrong

- Personal matter is found: the command stops before storing. Choose
  to store as it is, redact first, or drop. A registered source cannot
  be redacted afterwards, so the choice comes first.
- `--bundle` names a bundle that arrived whole: Claude refuses and says
  why.
- A file already in the index has changed: Claude asks what to do, as
  described under a sweep.
- The conversion is unsupported: legacy `.doc`, `.ppt`, `.rtf`, `.odt`,
  `.odp` and `.ods` files are reported as unsupported. Resave them as
  `.docx`, `.pptx` or `.xlsx` first. The formats, what the web address
  needs and what must be installed are on [Scripts](../reference/scripts.md).

## A worked example

You type a web address with a placeholder slug:

```
/ingest <address> my-project
```

Claude downloads the page, converts it into `sources/<short-slug>.md`
and cuts it to the article, with no question. It checks the extract for
personal matter, finds none, and asks: "what is it for?" You answer: "a
standard to check our process against." Claude writes the entry into
`sources/00-INDEX.md`, with the Date taken from the page, and replies in
two lines:

```
Stored sources/<short-slug>.md (menu, footer and newsletter cut); indexed as a standard to verify against.
Adds to the intent: nothing new.
```

For the terms of the forge in one line each, see the
[Glossary](../reference/glossary.md).

## See also

- [Sources and research](../about/sources-and-research.md): why sources are immutable and why registration is not intake.
- [Share material through a library](share-material-through-a-library.md): citing a library's document.
- [Scripts](../reference/scripts.md): `doc2md.py`, its formats, the web address and what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
