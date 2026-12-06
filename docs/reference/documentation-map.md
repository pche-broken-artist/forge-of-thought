---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 144c8ceaac9149cd
inputs:
  - templates/docs-map.md
  - .claude/agents/docs-planner.md#The map
  - .claude/agents/docs-writer.md#The shape
  - scripts/docs_map.py
  - scripts/docs-state.py
  - scripts/docs-index.py
---

# Documentation map

The documentation map is the file `docs-map.md` that lists every page of the documentation with everything the page is made from. This page gives its fields exactly, and with them the task file a writer receives, the front-matter and shape of a page, and the index derived from the map. It is for the extender who changes how the documentation is planned or generated. A glossary entry for each term is in [Glossary](glossary.md).

## The file

The map is one Markdown file. It lies beside the ledger of the owning project. Every path in it is relative to the root of its target. The target is the engine root when `target` is `engine`, and the directory of the owning project otherwise.

The planner agent writes the map. It writes it in parts: the front-matter, the `## Paths` section and the first section of the outline with Write, and every further section appended at the end of the file. The scripts `docs-state`, `docs-index` and `docs-check` read it through `scripts/docs_map.py`. The writer agents read their own entry. The reader of the documentation never sees it.

The skeleton is `templates/docs-map.md`.

### Front-matter

| Key | Holds |
|---|---|
| `target` | `engine`, or the slug of the project. Never a path of the machine. |
| `owner` | `projects/<slug>`, the project that owns the map. |

### Heading

`# Documentation map — <target>`

### Order of the sections

1. `## Paths`
2. one section per section of the outline, in the outline's order: `## start`, `## use`, `## about`, `## extend`, `## reference`
3. `## Unowned`
4. `## Did not fit`

## The Paths section

It comes first. Each line is `- <reader>: <page path>, <page path>`, with the reader one of `user`, `extender` or `evaluator`. Each path is a page of the map. The index prints these lines as "Where to start", in the order written.

## An entry

An entry stands in the section of its page. It opens with a heading `### docs/<section>/<page>.md`. Below it come the fields, each as `- <field>: <value>`. A value may continue on lines indented by two spaces. The fields are in this order.

| Field | Holds |
|---|---|
| `title` | The page's title as its heading carries it, in the reader's words, since a link cites it. |
| `line` | One sentence for the index: the question the page answers. |
| `kind` | `how-to`, `explanation` or `reference`. |
| `reader` | `user`, `extender` or `evaluator`. |
| `says` | The page's one topic and nothing beside it, in a few sentences a writer can work from, the commands spelled out as they are typed. |
| `inputs` | Exact file paths, one per line, no globs and no versions. A part of a file is named after `#`: `path#Heading` for a section, `path#ID.NNNN` for an item. Everything the writer must read and nothing else. |
| `links` | Pages of this map, each as `` `docs/<section>/<page>.md` `` followed by a colon and one sentence on what that page gives. |
| `must-not` | What the page must not say of its topic. |
| `made` | `mirrored` or `derived`. |
| `evidence` | Derived pages only: what the page is put together from and by what reasoning. |
| `state` | `new`, `keep`, `regenerate` or `remove`. |

### Parts of an input

A part is hashed as that part, so that a change elsewhere in the file leaves the page as it is. The reader of the map finds a part in one of three ways.

| Written as | The part is |
|---|---|
| `path#Heading` | The section: the heading line to the next heading of the same or a higher level. A heading with spaces is written with the spaces. |
| `path#ID.NNNN` | The item: the line that carries the ID in bold, to the next line that opens an item at the same indent, or to a heading. |
| `path#Label` | A block by its bold label, where no heading of that name exists: the paragraph opening with `**Label.**`, to the next label or heading. |

A glob cannot be hashed and is not allowed. A part the disk does not have is reported and hashed as missing, and the page is regenerated.

### Links

An entry links only to pages of the same map. The writer sees its own entry only, so the sentence beside a link is all it knows of the target. The script that prepares the task takes the links from the backticked paths in the entry, leaving out the entry's own path.

### State

The planner sets `new` for a page without a previous map, `keep` for a path that still has material and `remove` for a page that has none. `regenerate` is set only by `scripts/docs-state.py`, from the hashes. The script rewrites only the `- state:` line of each entry and leaves the rest of the map byte for byte.

| State | Meaning |
|---|---|
| `new` | No page exists at the path. |
| `regenerate` | A page exists and its hash differs: an input or the entry changed. |
| `keep` | A page exists with the same hash. |
| `remove` | The page has no material. Such an entry gets no task. |

A page under the documentation directory that no entry names is also listed as `remove`. The index `README.md` is excepted.

### The hash

The script hashes the entry's text without its `state` line, the text of the writer's definition and of the documentation contract with their whitespace normalised, and the content of every input or part. A re-wrap of the contract or the writer's definition regenerates nothing. A change of a sentence regenerates every page. The page carries the hash in its front-matter as `inputs-hash`. The state is computed from the comparison and is never judged.

## Unowned and Did not fit

`## Unowned` lists every fact a page needs and no file supports, with the page that needs it. The writer leaves such a fact out.

`## Did not fit` lists what the planner read that contradicts itself or the outline, and what it did with it.

## The writer's task

Where the state is `new` or `regenerate`, `scripts/docs-state.py` writes one task file for the entry into the directory named by `--tasks`, every `.md` file there removed first. The file name is the page's path below `docs/` with the slashes made hyphens. The task is the whole prompt of a documentation writer. It holds, in this order:

1. The target root, to which the input paths are relative.
2. The path of the page to write.
3. The date.
4. The version the page is made for: the version of the owning project's intent beside the map, or `none`.
5. The `inputs-hash` the page is to carry, exactly.
6. The entry, verbatim.
7. The links of the pages it names, ready to copy: each page's title linked by a path computed from the page, or the path with "(no title in the map)" where the map has no title for it.
8. The closing request to write the page and report in a few lines.

Its command line is `python scripts/docs-state.py <map> <docs-dir> --tasks <tmp-dir> [--date YYYY-MM-DD]`. With `--previous <path>` it writes instead the map as last committed to that path and prints the path, or prints `none` where the map was never committed or the project is outside git.

## The page

Front-matter and shape of every page the writer makes:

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

Generated on <date> for version <version> from the files the
front-matter names; never edited by hand.
```

| Key | Holds |
|---|---|
| `generated` | The date of the task. |
| `version` | The version the page is made for. |
| `made` | `mirrored`: the page restates what its inputs say. `derived`: it puts together what no single file says, from evidence in several. |
| `inputs-hash` | The hash the task gives, which the state script later compares. |
| `inputs` | The entry's inputs, one per line. |

## The index

The index is the file `README.md` of the documentation directory. It is derived from the map by `scripts/docs-index.py` and never edited by hand. No model takes part, and the same map and the same articles give the same index. Its command line is `python scripts/docs-index.py <map> <docs-dir> [--date YYYY-MM-DD]`.

Its front-matter has `generated`, `version` (the version of the owning project's intent, where there is one), `made: derived` and one input, the map.

Its body, in this order:

1. The heading `# Documentation` and a fixed opening paragraph.
2. A line saying the date and version it was generated for, where a version exists.
3. `## Where to start`: one line per reader of the `## Paths` section, each page a link by its title.
4. One section per section of the outline in the order `start`, `use`, `about`, `extend`, `reference`, headed Start, Use, About, Extend and Reference. Each page is a line with its title linked to its relative path and the entry's `line`, or the first sentence of `says` where an entry has no `line`. An entry marked `remove` is left out.
5. `## Articles`, where the folder `articles/` of the documentation directory holds any: each file's first heading linked, its first paragraph after it as the line.
6. A closing paragraph naming the map and the script.

## See also

- [The documentation](../about/the-documentation.md): what the map and the pages are for.
- [Change a documentation page](../extend/change-a-documentation-page.md): changing a page through its owners.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
