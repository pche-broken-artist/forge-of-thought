---
generated: 2026-12-06
version: 7.34
made: derived
inputs-hash: 93df69a6395999f9
inputs:
  - CLAUDE.md#Repository layout
  - CLAUDE.md#Commands
  - CLAUDE.md#Document kinds
  - CLAUDE.md#The system's own project
  - .claude/reference/development.md
  - projects/forge/10-intent.md#POS.2110
  - projects/forge/10-intent.md#POS.2120
  - projects/forge/10-intent.md#POS.1170
  - projects/forge/40-solution-design.md#SOL.1060
  - projects/forge/40-solution-design.md#SOL.1070
  - projects/forge/40-solution-design.md#SOL.0010
---

# The core and what is read on demand

The core is `CLAUDE.md` in the root of the engine: the always-loaded
text that keeps what must hold in every message. This page explains
what stays in the core, what moves to files that Claude reads only
when their moment comes, and why the text of the core is sorted into
three parts. It is written for the extender, who changes the
operating layer, and for the evaluator, who judges how it is built.

## What it is

`CLAUDE.md` is loaded into every session and into every subagent. A
session is one conversation of Claude Code with the principal (the
person whose thinking is forged). A subagent is an isolated agent
that Claude launches for one job, such as a reviewer. Every character
of `CLAUDE.md` is paid in each of them. These and the other terms of
the forge are in the [Glossary](../reference/glossary.md).

The core therefore keeps what must hold in every message:

- the roles;
- the prime directives;
- the working methods in short;
- the chain of documents;
- persistence in git;
- versioning;
- the ID scheme;
- the reviewers;
- the ledger (the state of a project, built from its documents).

Everything else leaves the core in one of three ways:

- a rule of one command: it lives with its owner, the command's own
  definition;
- a catalogue the tree of files already says: it stands nowhere;
- a whole block needed only at a moment at which no owner is read: it
  goes to a file read on demand, and one sentence of the core names
  that file together with the moment it is read at.

The size of the always-loaded text is said in characters as it is
loaded, never in lines.

## How it works

### The files read on demand

The files read on demand stand in `.claude/reference/`. Each holds
what Claude needs at a moment and not in every message:

| File | What it holds | When it is read |
|---|---|---|
| `commands.md` | the table of the commands, each with its arguments and its purpose in a line | when a command is looked for |
| `id-prefixes.md` | the table of the ID prefixes | when a prefix is looked for |
| `repository-layout.md` | the root of the engine, file by file | when a file of the engine is looked for |
| `project-layout.md` | the layout of a project and of a library | when a file of a project is made, placed, named or looked for |
| `document-kinds.md` | the table of the kinds of document, and the files that have none | when the kind of a document is looked for |
| `development.md` | what holds only while the forge itself is developed | before a script, a test, a skill, an agent or a template of the engine is changed, and when the forge's own project is worked |
| `scripts.md` | the index of the scripts | named by the per-prompt hook instead of the core |

Each file but the last is named by one sentence of `CLAUDE.md`, and
that sentence gives the moment. The index of the scripts is the
exception. It is named by the hook that runs at every prompt, not by
the core.

The development file says of itself that whoever only uses the forge
needs none of its rules. Its subjects are the portability of the
scripts, the files of the public repository and the forge's own
project.

The path in the naming sentence is written as plain text. It is never
written as an import. An import would load the file together with
`CLAUDE.md`.

A file moved out of the core stands in `.claude/reference/` word for
word as it stood. Whoever read that text in `CLAUDE.md` is repointed
in the same step:

- `CLAUDE.md` itself;
- a check;
- the manual;
- a page of the documentation.

The layout of the engine's root, with these files among it, is on the
page [Repository layout](../reference/repository-layout.md). When
each file of the operating layer is loaded is on the page
[What the forge is made of](../extend/what-it-is-made-of.md).

### The rule repeated at every prompt

The first instance of this pattern is the rule that must hold through
a long conversation. A hook repeats at every prompt:

- the rule that a list for the principal's decision is worked one item
  per message, with the verdict line (the fixed line of answers that
  closes each proposition);
- a pointer to the full shape of that rule;
- the principal's rules of conduct.

The always-on part is one sentence and a pointer. The detail is a file
read when its situation arises. The other mechanisms that keep the
rules in force are on the page
[How the rules are held](how-the-rules-are-held.md).

### The three parts of the core

What the core says belongs to one of three parts:

- the AI engine: the general mechanics under every framework;
- the framework: what makes this forge Forge of Thought;
- development: what holds only while the forge itself is developed.

The part is marked in the file itself. A mark is a hidden comment that
names the part. It stands on a line of its own from the first column,
above the text it opens. It stands only where the part changes. Where
a part opens a section, the mark stands under the heading, not above
it. A short comment under the title of `CLAUDE.md` says what the marks
are.

Claude Code strips a comment that opens at the first column before the
file is loaded. The marks and their explanation therefore cost no
context.

An item of a list holds one part. The reason is that a mark cannot
stand inside an item.

The marks are a sorting and no rule of conduct. Nothing cites them.
Where the boundary between the parts runs is not decided by the
marks.

## Why

A file pointed at in words is opened only if the model decides to open
it. So the sentence that names a file also names its moment.

The rule of conduct is repeated at every prompt for a reason of its
own. Text loaded once dissolves as the conversation grows.

Moving a block out of the core makes neither the documentation nor
the manual poorer. What leaves the core stands where they read it.

A file read on demand was chosen over three other ways:

- a skill that is no command: its description can fall out of the
  list Claude sees, where a sentence of `CLAUDE.md` cannot;
- a rule loaded with a kind of file: it is not known to hold in an
  isolated agent or after the conversation is compacted;
- an import: it loads the file with the core and saves no context.

The marks let a part be exported later without the file being cut in
two and without a character added to the context. They were chosen
over two other ways:

- the file cut in two with an include: the included file loads with
  the file that includes it, and nothing is saved;
- an ID on every rule: this is put off until something needs to cite
  one rule alone.

A mark stands under a heading and not above it. The reason is that
`scripts/docs_map.py` cuts a section from its heading to the next.

Why the size of the core is said in characters and not in lines: the
reason is not recorded. Why a catalogue that the tree already says
stands nowhere: the reason is not recorded.

### Judged by behaviour

Whether a file is reached for at its moment is seen in use.

### The price

- A file read on demand is read by Claude's own act.
- The stripping of the marks is the behaviour of Claude Code, the
  agent the forge runs in, and not the forge's own.

## A worked example

Suppose the core held a block of generic text: a table of the short
labels a report may carry, needed only when a report is written. At
no other moment is it needed, and no owner is read at that moment.

Before, the whole table stands in `CLAUDE.md`. It is paid in every
message of every session and every subagent.

After, the table moves word for word to
`.claude/reference/report-labels.md`. The core keeps one sentence in
its place:

```
The labels a report may carry are the table of
`.claude/reference/report-labels.md`, read when a report is written.
```

In the same step, every check, page of the manual and page of the
documentation that read the table in `CLAUDE.md` is repointed to the
new file.

```
CLAUDE.md (always loaded)
  "... is `.claude/reference/report-labels.md`, read when a report is written."
        |
        |  Claude reaches for it at that moment, by its own act
        v
.claude/reference/report-labels.md (read on demand)
  the table, word for word as it stood
```

The sentence carries the path as text, not as an import. The table is
therefore not loaded with the core.

## See also

- [How the rules are held](how-the-rules-are-held.md): the other
  mechanisms that keep the rules in force.
- [What the forge is made of](../extend/what-it-is-made-of.md): every
  file of the operating layer, with when each is loaded.
- [Repository layout](../reference/repository-layout.md): the layout
  of the engine's root, the files read on demand among it.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-06 for version 7.34 from the files the
front-matter names; never edited by hand.
