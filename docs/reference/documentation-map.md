---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 793d76f3b3742a37
inputs:
  - templates/docs-map.md
  - .claude/agents/docs-planner.md#The map
  - .claude/agents/docs-writer.md#The shape
  - scripts/docs_map.py
  - scripts/docs-state.py
  - scripts/docs-index.py
  - scripts/docs-check.py
---

# Documentation map

The documentation map is the one file `docs-map.md` that lists every page of a documentation with the fields its writer works from. This page gives the fields of the map, of a writer's task, of a page's front-matter and of the index, exactly, for the extender who changes one of them. Why the map exists is on [The documentation](../about/the-documentation.md), and how a page is changed through its owners is on [Change a documentation page](../extend/change-a-documentation-page.md).

## The map

The map is a Markdown file. It is written by the planner agent, read by the scripts `docs-state`, `docs-index` and `docs-check` through `scripts/docs_map.py`, and read by the writer agents. The reader of the documentation never sees it. Every path in it is relative to the root of the target.

The planner writes it in parts: the front-matter, the `## Paths` section and the first section of the outline in one write, every further section appended at the end of the file.

### Front-matter

| Key | Holds |
|---|---|
| `target` | `engine`, or the slug of the project. Never a path of the machine. |
| `owner` | `projects/<slug>` |

The root that the input paths are relative to is the root of the engine when `target` is `engine`, else the directory of the owning project, where the map lies.

### Order of the file

1. The front-matter.
2. The heading `# Documentation map - <target>`.
3. The section `## Paths`, which comes first.
4. One section per section of the outline, in the outline's order: `## start`, `## use`, `## about`, `## extend`, `## reference`. Each holds one entry per page.
5. `## Unowned`.
6. `## Did not fit`.

### The section Paths

One line per reader, in the form `- <reader>: <page path>, <page path>`. The readers are `user`, `extender` and `evaluator`. The index shows these lines before its sections.

### An entry

An entry opens with the heading `### docs/<section>/<page>.md`. Below it stand the fields as `- <field>: <value>`, a value that runs on continuing on lines indented by two spaces. The fields come in this order:

| Field | Holds |
|---|---|
| `title` | The page's title as its heading carries it, in the reader's words, because a link cites it. |
| `line` | One line for the index: the question the page answers, one sentence at most. |
| `kind` | `how-to`, `explanation` or `reference`. |
| `reader` | `user`, `extender` or `evaluator`. |
| `says` | What the page says, its one topic and nothing beside it, in a few sentences a writer can work from, the commands spelled out as they are typed. |
| `inputs` | Exact file paths, one per line, no globs, no versions. A part of a file is named after `#`: a section by its heading (`path#Heading`), an item by its ID (`path#ID`), a block by its bold label. Everything the writer must read and nothing else. |
| `links` | Few, only pages of this map. Each is written as the page's path in backticks, a colon and one sentence on what that page gives. |
| `must-not` | What the page must not say of its topic. |
| `made` | `mirrored` or `derived`. |
| `evidence` | Derived pages only: what the page is put together from and by what reasoning. |
| `state` | `new`, `keep`, `regenerate` or `remove`. |

The values of `state`:

| Value | Meaning |
|---|---|
| `new` | No page exists at the path. |
| `keep` | A page exists and its hash is the one the entry now gives. |
| `regenerate` | A page exists and its hash differs, because an input or the entry changed. The script `docs-state` sets this value; the planner never does. |
| `remove` | The planner marked the entry because no material for the page is left. |

Without a previous map every entry is `new`. With one, every path that still has material is kept and marked `keep`.

### Parts of an input

A part is hashed as that part, so that a change elsewhere in the file leaves the page as it is.

| Written as | Part |
|---|---|
| `path#Heading` | The heading line to the next heading of the same or a higher level. A heading with spaces is written with the spaces. |
| `path#PREFIX.NNNN` | The item that carries that ID, to the next item at the same indent or the next heading. |
| `path#Label` | The paragraph that opens with the bold label `**Label.**`, to the next label or heading, where no heading of that name exists. |

An input that the disk does not have, a file or a part, is reported by `docs-state` and hashed as missing. The page is then regenerated, and its writer reports the gap.

### Unowned and Did not fit

- `## Unowned` lists every fact a page needs and no file supports, with the page that needs it.
- `## Did not fit` lists what contradicted itself or the outline, and what was done with it.

## A writer's task

The script `docs-state.py <map> <docs-dir> --tasks <tmp-dir>` writes one task file into `<tmp-dir>` for every entry whose state is `new` or `regenerate`. The task is the whole prompt of a writer agent. It is named after the page path without `docs/`, with each `/` replaced by `-`, ending in `.md`. Every `*.md` file in `<tmp-dir>` is removed first.

A task holds, in this order:

1. The target root, which the input paths are relative to.
2. The path of the page to write, and the path of the entry.
3. The date.
4. The version the page is made for: the version of the owning project's intent beside the map, or `none`.
5. The `inputs-hash` the page is to carry.
6. The entry, verbatim.
7. The links of the pages the entry links to, ready to copy: the page's title linked to its relative path, computed from the page. A page the map has no title for is named by its path, with no link.
8. The closing request: write the page, then write a report of a few lines to `<tmp-dir>/reports/<the task's name>` and give the same lines as the answer.

### The hash

The `inputs-hash` is the first 16 hexadecimal digits of a SHA-256 over:

- the text of the entry, its `state` line excepted;
- the writer's definition and the documentation contract, each with its whitespace normalised;
- every input, a whole file or the named part, or the word `<missing>`.

The state is computed by comparing this value with the `inputs-hash` in the front-matter of the page at the entry's path. A page that no entry names, and the page of an entry marked `remove`, are listed as `remove`; the index `README.md` is excepted.

### Reports

Every agent of a run writes its report to a file under `<tmp-dir>/reports/`.

| Agent | File |
|---|---|
| The planner | `planner.md` |
| A writer | The file its task names, which has the task's name. |

The script `docs-state.py --reports <tmp-dir>` prints them: the planner's first, then the writers' by name, each under its file name, empty ones left out. When it writes the tasks, the script removes every report but the planner's.

### The failures the check writes

The script `docs-check.py <map> <docs-dir> --tasks <tmp-dir>` writes the failures of each failing page at the end of its task, as one paragraph that opens `Regeneration:`. The paragraph says that the page made before failed the check with what follows, and asks for it to be written again so that none of it stands, the rules of a page unchanged. Below it, one line per failure.

| Case | What the check prints |
|---|---|
| A failing page whose task has no such paragraph | `failure written into its task: <page>` |
| A failing page whose task already has the paragraph | `failed twice, to be left out: <page>` |
| A failing page with no task, kept from an earlier run | `failed with no task (a page kept from an earlier run): <page>` |

The check verifies:

- every entry not in state `remove` has its page, and no page lies in the documentation directory that no entry names (the index excepted);
- every relative link to a `.md` file resolves;
- no long dash in the prose of a page (a code span and a fenced block are exempt);
- every page opens with a front-matter;
- no instance fact: the values of the instance file at the engine root, an e-mail address other than a placeholder at `example.*`, an absolute path of a machine, and every pattern given with `--fact`.

Exit code 0 means everything holds, 1 means anything fails. The check mends nothing.

## A page

### Front-matter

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
```

### Shape

1. `# <the entry's title>`.
2. One paragraph: what the page is for and for whom. The first sentence says what the thing is.
3. The matter, in the outline of the page's kind.
4. `## See also`: one line per linked entry, `- [<title>](<relative path>): <the sentence the entry gives for it>`.
5. The closing line: "Generated on <date> for version <version> from the files the front-matter names; never edited by hand."

## The index

The index is `README.md` of the documentation directory. It is derived from the map by `docs-index.py <map> <docs-dir>`, which involves no agent, and never edited by hand. The same map and the same articles give the same index.

### Front-matter

| Key | Holds |
|---|---|
| `generated` | The date. |
| `version` | The version of the owning project's intent, where there is one. |
| `made` | `derived` |
| `inputs` | One entry: the path of the map. |

### Body

1. The heading `# Documentation`, and a fixed opening paragraph of the script.
2. Where a version is known, one line with the date and the version.
3. `## Where to start`: one line per reader of the section `## Paths`, each page a link.
4. One section per section of the outline, in the order start, use, about, extend, reference, headed `Start`, `Use`, `About`, `Extend`, `Reference`. Each holds one line per page: `- [<title>](<relative path>): <line>`. Where an entry has no `line`, the first sentence of its `says` stands in. An entry in state `remove` is left out.
5. `## Articles`, where the folder `articles/` of the documentation directory holds files: each file's first heading linked, and its first paragraph as its line. The folders `videos` and `articles` are not pages of the documentation.
6. A closing paragraph that names the map and says the index is derived from it.

## See also

- [The documentation](../about/the-documentation.md): what the map and the pages are for.
- [Change a documentation page](../extend/change-a-documentation-page.md): changing a page through its owners.
- [Glossary](glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
