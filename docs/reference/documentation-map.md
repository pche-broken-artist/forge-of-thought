---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: d6684c77f7bc6835
inputs:
  - templates/docs-map.md
  - .claude/agents/docs-planner.md#The map
  - .claude/agents/docs-writer.md#The shape
  - scripts/docs_map.py
  - scripts/docs-state.py
  - scripts/docs-index.py
---

# Documentation map

The documentation map is the file `docs-map.md`, one per target, that lists every page of the documentation with everything the page is made from. This page gives the fields of the map, of a writer's task, of a page's front-matter and of the index, exactly. It is for the extender who changes the map or reads what the scripts make from it. The map is read by the scripts and by the writers, never by the reader of the documentation. What the map and the pages are for is told in [The documentation](../about/the-documentation.md).

## The map

The map is one Markdown file, written in parts: the front-matter, the `## Paths` section and the first section of the outline, then each further section appended at the end of the file. Every path in it is relative to the root of the target. Its shape is the skeleton `templates/docs-map.md`.

### Front-matter

| Key | Holds |
|---|---|
| `target` | `engine`, or the slug of the project; never a path of the machine |
| `owner` | `projects/<slug>` |

The header names no previous map. The previous map is taken from git (the map as last committed), or is `none` where the map was never committed or the project lies outside git.

### Heading

`# Documentation map - <target>`

### Sections, in order

1. `## Paths`
2. One section per section of the outline, in the outline's order: `## start`, `## use`, `## about`, `## extend`, `## reference`.
3. `## Unowned`
4. `## Did not fit`

### Paths

One line per reader, in the form `- <reader>: <page path>, <page path>`. The readers are `user`, `extender` and `evaluator`. The section comes first.

### Entry

An entry stands in the section of its page, under the heading `### docs/<section>/<page>.md`. Each field is a line `- <field>: <value>`, and a value may continue on following lines indented by two spaces. The fields come in this order:

| Field | Holds |
|---|---|
| `title` | the page's title as its heading will carry it, in the reader's words, since a link cites it |
| `line` | one line for the index: the question the page answers, one sentence at most |
| `kind` | `how-to`, `explanation` or `reference` |
| `reader` | `user`, `extender` or `evaluator` |
| `says` | what the page says, in a few sentences a writer can work from: its one topic and nothing beside it, the commands spelled out as they are typed |
| `inputs` | exact file paths, one per line, no globs, no versions; everything the writer must read and nothing else |
| `links` | few, only pages of this map: each as the page's path in backticks, a colon and one sentence on what that page gives; the glossary and the page of every term the page uses are among them |
| `must-not` | what the page must not say of its topic |
| `made` | `mirrored` or `derived` |
| `evidence` | derived pages only: what the page is put together from and by what reasoning |
| `state` | `new`, `keep`, `regenerate` or `remove` |

A part of a file in `inputs` is named after `#`:

| Part | Named by | Taken as |
|---|---|---|
| a section | its heading, as `path#Heading` | the heading line to the next heading of the same or a higher level |
| an item | its ID, as `path#ID.NNNN` | the line that carries the ID in bold, to the next line that opens an item at the same indent, or to a heading |
| a block | its bold label, as `path#Label`, where no heading of that name exists | the paragraph that opens with the label in bold, to the next label or heading |

A heading with spaces is written with the spaces. A part is hashed as that part, so that a change elsewhere in the file leaves the page as it is.

The `state` is set in this way:

| State | Set by | Meaning |
|---|---|---|
| `new` | the state script | no page at the path |
| `keep` | the state script | a page exists with the same hash |
| `regenerate` | the state script | a page exists and its hash differs, because an input or the entry changed |
| `remove` | the planner | the page has no material any more |

Without a previous map every page is `new`. With one, every path that still has material is kept.

### Unowned and Did not fit

`## Unowned` lists every fact a page needs and no file supports, with the page that needs it. `## Did not fit` lists what contradicted itself or the outline, and what was done with it.

## State and hash

The state script computes the `state` line of each entry from a hash. It rewrites only the `- state:` lines and leaves the rest of the map as it was.

The hash covers:

- the text of the entry, its `state` line excepted;
- the writer's definition and the documentation contract, each with its whitespace normalised, so that a change of a sentence regenerates every page and a re-wrap regenerates none;
- the content of every input, a file whole or the part named after `#`.

An input that the map names and the disk does not have is reported as `missing input` and hashed as missing. The page is regenerated and its writer reports the gap.

The hash is kept in the page: the script compares it with the `inputs-hash` in the page's front-matter. A page under the documentation folder that no entry names is listed as `remove`, and so is the page of an entry marked `remove`; the index `README.md` and the public folders `articles` and `videos` are not counted as pages.

Command:

    python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]
    python scripts/docs-state.py <map> --previous <path>

The second form writes the map as last committed to `<path>` and stops.

## The writer's task

For each entry that is `new` or `regenerate`, the state script writes one file into the tasks folder, named from the page's path (`/` becomes `-`). The folder's earlier `*.md` files are removed first. The file is the whole prompt of one writer. It holds, in this order:

1. The target root, which the input paths are relative to.
2. The page to write, with its path under `docs/`; relative links are computed from that place.
3. The date.
4. The version the page is made for: the version of the owning project's intent beside the map, or `none`.
5. The `inputs-hash` the page is to carry.
6. The entry from the map, verbatim.
7. The links of the pages the entry links to, ready to copy: one line `- [<title>](<relative path>)` for each page the entry names in backticks under `links`, the path computed from the page. A page the map has no title for is named by its path, marked `(no title in the map)`, and given no link.
8. The closing request to write the page and report.

## The page

A page is made from its entry. Its shape:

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

<One paragraph: what the page is for and for whom.>

<The matter, in the outline of the page's kind.>

## See also

- [<the linked entry's title>](<relative path>): <the sentence
  the entry gives for it>

<The fixed closing line: "Generated on <date> for version <version>
from the files the front-matter names; never edited by hand.">
```

The front-matter keys are `generated`, `version`, `made`, `inputs-hash` and `inputs`. The `inputs` list repeats the entry's inputs.

## The index

The index is `README.md` of the documentation folder. It is derived from the map by a script and never edited by hand; a change goes through the map, and the script runs again. No model takes part, and the same map and the same articles give the same index.

Command:

    python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]

Front-matter:

| Key | Holds |
|---|---|
| `generated` | the date |
| `version` | the version of the owning project's intent beside the map (for the engine, its version), left out where there is none |
| `made` | `derived` |
| `inputs` | the map, as its one input |

Body, in this order:

1. The heading `# Documentation` and a fixed opening paragraph owned by the script.
2. Where a version exists, a line giving the date and the version.
3. `## Where to start`: one line per reader of the `## Paths` section, each page a link by its title.
4. One section for each outline section that has pages, in the order start, use, about, extend, reference, headed `## Start`, `## Use`, `## About`, `## Extend`, `## Reference`. Each page is one line: its title linked to its relative path, then a colon and its `line`. Where an entry has no `line`, the first sentence of its `says` is used. An entry marked `remove` is left out.
5. `## Articles`, where the folder `articles` holds any: each file's title (its first heading) linked, then its first paragraph.
6. A closing paragraph that names the map and says the index is derived from it by the script.

## See also

- [The documentation](../about/the-documentation.md): what the map and the pages are for.
- [Change a documentation page](../extend/change-a-documentation-page.md): changing a page through its owners.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
