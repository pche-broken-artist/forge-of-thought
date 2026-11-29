---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 1839a944c66a864d
inputs:
  - templates/docs-map.md
  - .claude/agents/docs-planner.md#The map
  - .claude/agents/docs-writer.md#The shape
  - scripts/docs_map.py
  - scripts/docs-state.py
  - scripts/docs-index.py
---

# Documentation map

The documentation map is the file `docs-map.md` that lists every page of a target's documentation and everything the page is made from. This page gives the fields of the map, of a writer's task, of a page's front-matter and of the index, exactly, for the extender who changes a page or the way pages are made. The map is read by the scripts and by the writers, never by the reader of the documentation.

## The map

The map has the shape of the template `templates/docs-map.md`. It is written in parts: the front-matter, the `## Paths` section and the first section of the outline come first, and every further section is appended at the end of the file. Every path in it is relative to the target's root.

### Front-matter

| Key | Holds |
|---|---|
| `target` | `engine`, or the slug of a project; never a path of the machine |
| `owner` | `projects/<slug>` |

The previous map is taken from git when the state is computed, and is never named in the header.

### Heading

`# Documentation map — <target>`

### Sections, in order

1. `## Paths`, which comes first.
2. One section per section of the outline, in the outline's order: `## start`, `## use`, `## about`, `## extend`, `## reference`.
3. `## Unowned`.
4. `## Did not fit`.

### Paths

One line per reader, in the form `- <reader>: <page path>, <page path>`.

| Reader | Line |
|---|---|
| `user` | the pages a user reads, in order |
| `extender` | the pages an extender reads, in order |
| `evaluator` | the pages an evaluator reads, in order |

The index shows these lines before its sections.

### An entry

Each page has one entry in the section of its folder. The entry opens with the heading `### docs/<section>/<page>.md`, followed by one line `- <field>: <value>` per field, in this order. A value may continue on following lines indented by two spaces.

| Field | Holds |
|---|---|
| `title` | the page's title as its heading will carry it, in the reader's words, since a link cites it |
| `line` | one line for the index, the question the page answers, no more than one sentence |
| `kind` | `how-to`, `explanation` or `reference` |
| `reader` | `user`, `extender` or `evaluator` |
| `says` | what the page says, in a few sentences a writer can work from: its one topic and nothing beside it, the commands spelled out as they are typed |
| `inputs` | exact file paths, one per line, no globs and no versions; everything the writer must read and nothing else |
| `links` | few, only pages of this map, each as a path in backticks, then a colon and the one sentence the writer will know of that page |
| `must-not` | what the page must not say of its topic |
| `made` | `mirrored` or `derived` |
| `evidence` | derived pages only: what the page is put together from and by what reasoning |
| `state` | `new`, `keep`, `regenerate` or `remove` |

#### Parts of an input

An input is a file, or a part of a file named after `#`. The part is hashed as that part, so that a change elsewhere in the file leaves the page as it is.

| Part | Written | Covers |
|---|---|---|
| a section | `path#Heading` (the heading may contain spaces) | the heading line to the next heading of the same or a higher level |
| an item | `path#<ID>` | the line that carries the ID in bold to the next line that opens an item at the same indent, or to the next heading |
| a block | `path#Label` | the paragraph opening with the bold label to the next label or heading, where no heading of that name exists |

#### State

| Value | Meaning | Set by |
|---|---|---|
| `new` | no page at the path | the planner where there is no previous map; the state script otherwise |
| `keep` | a page exists and carries the hash the entry and its inputs give now | the planner for a path that still has material; the state script from the hashes |
| `regenerate` | a page exists and its hash differs | the state script only |
| `remove` | the path has no material any more | the planner; the state script also lists a page that no entry names as `remove` |

An entry marked `remove` keeps its state and gets no task, and the index leaves it out. The state script rewrites only the `- state:` line of each entry and leaves the rest of the map as it was.

### Unowned and Did not fit

- `## Unowned`: every fact a page needs and no file supports, with the page that needs it.
- `## Did not fit`: what contradicted itself or the outline, and what was done with it.

## The state and the hash

The state script hashes the entry's text (its `state` line excepted) together with the content of every input the entry names. The writer's definition and the documentation contract are hashed with them, with their whitespace normalised. The result is compared with the `inputs-hash` in the front-matter of the page at the entry's path. An input that the disk does not have, a file or a part, is reported and hashed as missing.

## The writer's task

For every entry that is `new` or `regenerate`, the state script writes one task file. It is the writer's whole prompt. It holds, in this order:

1. The target root, to which the input paths are relative.
2. The page to write, with its path.
3. The date.
4. The version the page is made for: the version of the owning project's intent beside the map.
5. The `inputs-hash` the page is to carry, exactly.
6. The entry, verbatim.
7. The titles of the pages the entry links to, to cite them by.

## The front-matter and the shape of a page

```
---
generated: <date>
version: <the version the task gives>
made: mirrored | derived
inputs-hash: <the value the task gives, copied exactly>
inputs:
  - <path or path#part>
  - <path>
---

# <the entry's title>

<one paragraph: what the page is for and for whom>

<the matter, in the outline of the page's kind>

## See also

- [<the linked entry's title>](<relative path>): <the sentence the entry gives for it>

<closing line>
```

The closing line is: "Generated on `<date>` for version `<version>` from the files the front-matter names; never edited by hand."

## The index

The index is `README.md` in the documentation folder. It is derived from the map by the index script, deterministically and without a model, and is never edited by hand.

Its front-matter has `generated`, `version`, `made: derived` and `inputs`, which names the map as its one input. The `version` is the version of the owning project's intent beside the map, which for the engine is its version; the key is left out where there is no intent.

Its body, in order:

1. The heading `# Documentation` and a fixed opening paragraph, with a line that gives the date and the version.
2. `## Where to start`: one line per reader of the `## Paths` section, each page a link by its title.
3. One section per section of the outline, in the outline's order: Start, Use, About, Extend, Reference. Each entry is one line, `- [<title>](<path relative to the docs folder>): <line>`. Where an entry has no `line`, the first sentence of its `says` stands in its place. Entries marked `remove` are left out.
4. `## Articles`, where the folder `articles/` holds any files: each file's title linked, with its first paragraph as its line. Articles are not pages of the documentation and are not in the map.
5. A closing sentence that names the map and says the index is never edited by hand.

## See also

- [The documentation](../about/the-documentation.md): what the map and the pages are for.
- [Change a documentation page](../extend/change-a-documentation-page.md): changing a page through its owners.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
