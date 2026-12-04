---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: f0ebea13b5e0d1b9
inputs:
  - .claude/skills/ingest/SKILL.md
  - scripts/doc2md.py
  - templates/index.md
  - templates/index-bundle.md
---

# Register a source

This page shows how to store a file, a web page or pasted text as a source of your project with `/ingest`, and how it is catalogued. It is for the principal, the person whose thinking is being forged. A source is external input kept as it arrived, in the project's `sources/` folder.

## When to use it

- You have a document, a web page or a piece of text that the project may later draw on.
- You want it kept unchanged and listed in the project's index, so that Claude and you know it exists and what it is for.
- You do not want its content carried into the intent yet. Registration is not intake: nothing of the source enters any other document until you direct it. The reason is given in [Sources and research](../about/sources-and-research.md).

## The command

```
/ingest [file | address] [slug] [--bundle name]
```

A typed example with a placeholder slug:

```
/ingest sources/offer.docx my-project
```

The second argument is the project slug. Without it, Claude takes it from the context and asks when that is ambiguous.

What the first argument does:

- A file: that document is registered.
- Text pasted into the conversation: the text is stored as `sources/<slug>.md`. The slug is proposed from the content. A two-line header says where it came from (pasted into the conversation) and the date.
- A web address (`http://` or `https://`): the one page behind it is the source. Typing the command is your word for its download. No link on the page is followed.
- `--bundle <name>`: the file goes into a bundle of one origin that keeps arriving.
- Nothing: a sweep, described below.

## What happens

1. Personal matter stops the command. If the text carries a named private person, an identifying detail, health or anything of the kind, Claude stops before storing and asks: store as it is, redact before registration, or drop. You should now see that question, and nothing stored yet.
2. Claude stores the document in `sources/` under a short descriptive slug, without a date in the name. On a name collision it adds the suffix `-2`. You should now see the file in `sources/`.
3. For a binary file (a PDF or a Word, PowerPoint or Excel document, for example) Claude asks one question per file: convert to Markdown?
   - Yes: `scripts/doc2md.py` makes a Markdown extract, and the extract is the source. The original is not copied into the project.
   - No: the binary is the source as a functional thing, such as a deck template or a logo, and is stored as it is with no extract.
   - Text files get no question.

   You should now see either the extract or the binary in `sources/`.
4. For a web address, `scripts/doc2md.py` downloads the page into the engine's working folder and converts it. The extract is the source, with no question of conversion. Claude then cuts it, without asking, to the page's own content. What the site puts around it goes, such as menu, search, tracking images, author's card, newsletter and footer. The content stays word for word, with its title, date and author. You should now see a reply that says what was cut. The settings and formats of the script are in [Scripts](../reference/scripts.md).
5. Claude asks what the source is for. The answer becomes its Role. You can instead tell Claude to infer the role: then it writes what the file itself declares and marks it as inferred. It never infers unasked, and it writes nothing about the source before you answer. You should now see one question, "what is it for?".
6. Claude adds an entry to `sources/00-INDEX.md`, creating the index if it is missing. You should now see the new entry.
7. Claude remakes the ledger, the project's state table made from its documents.

## What the entry holds

Each entry in the index has these fields:

- What: what the source is, in one or two sentences.
- Origin: where it came from, such as an author, an address or a meeting.
- Date: the source's own date, best effort and never asked. It is taken from the content, else from the file, else it is the ingest date, and the field says which. For a web page it is the page's own date where the page gives one.
- Form: text, extract of the original, or binary.
- Role: your answer to "what is it for?".
- Use for: the questions the source answers best.

## Bundles

A related set that arrives whole, such as a downloaded site with its index, is stored as one folder `sources/<slug>/`. It is one source with one index entry that points to the bundle's own index. Bundles go two levels deep and no deeper. If the set arrives without an index, Claude makes one. If it arrives with one, Claude checks it against the actual contents and reports gaps. Claude asks one question about the role for the whole bundle.

A bundle of one origin that keeps arriving is a growing bundle, given with `--bundle <name>`:

- If `sources/<name>/` does not exist, it is born with the first file, and its index says that it grows.
- If it exists and grows, the file is stored inside it, never beside it. The file gets its own entry in the bundle's index, and Claude asks one role question for that file.
- If it exists and arrived whole, Claude refuses and says why.
- Each file is immutable from its own registration.

## Sweep

`/ingest` with no arguments scans `sources/` for files not yet in the index and registers them one by one, asking the questions above for each. A subdirectory is registered as one bundle, and Claude asks whether it grows. A file inside a bundle that has no entry in the bundle's index is offered for registration there.

The sweep also reports files changed since registration, each with a question about what to do. In a thought project a change breaks the immutability of a source. You choose to re-register the file beside the old one as a new source, to restore it, or to accept the change knowingly. In a library a changed document is its owner's ordinary maintenance, so Claude updates the index entry, its date included, and nothing else. Claude never re-registers silently.

## A document of another project

A document that lives in another project, a library's among them, is cited by its path in an index entry and not copied. The entry says what the document is for. The ledger finds the citation by itself. See [Share material through a library](share-material-through-a-library.md).

## What you have afterwards

- The source in `sources/`, never to be changed.
- An entry in the index with its role, date and form.
- A reply of two lines at most: the file stored and its entry, then what the source adds to the intent in one line, or "nothing new". Claude does not analyse the source and does not suggest a next step.

## If something goes wrong

- The download fails: the script prints `FAIL <address> -> could not be downloaded` with the reason. Check the address and run the command again.
- The converter is missing: the script prints `ERROR: markitdown not found` with the install line, and does not install anything itself.
- An old binary format (`.doc`, `.ppt`, `.rtf`, `.odt`, `.odp`, `.ods`) is reported as unsupported. Resave it as `.docx`, `.pptx` or `.xlsx` first.
- An extract with that name already exists: the script prints `SKIP ... already exists`.
- A bundle that arrived whole is refused with `--bundle`.

## A worked example

You have a page at a web address and want it kept.

```
/ingest <address> my-project
```

Claude proposes the slug `pricing-article`, downloads the page and converts it. It cuts the extract to the article, then asks: "what is it for?" You answer: "a counter-example for the pricing section". Claude writes the entry in `sources/00-INDEX.md` with the Origin "extract of `<address>`, downloaded 2026-12-04 (markitdown), cut to the article", the page's own date, and the Form "extract of the page".

The reply:

```
Stored sources/pricing-article.md; cut the menu, footer and author card; indexed.
Adds to the intent: nothing new.
```

## See also

- [Sources and research](../about/sources-and-research.md): why sources are immutable and why registration is not intake.
- [Share material through a library](share-material-through-a-library.md): citing a library's document.
- [Scripts](../reference/scripts.md): `doc2md.py`, its formats, the web address and what it needs.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
