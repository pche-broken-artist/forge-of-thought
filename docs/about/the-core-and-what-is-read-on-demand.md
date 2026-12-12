---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 2cac9a30f1a3d07e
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

The core is `CLAUDE.md`, the one file of instructions that Claude
always has loaded. This page explains what the core holds, what is
kept out of it and read only when its moment comes, and why the
core's text is sorted into three parts. It is for the extender who
adds to the forge's rules and for the evaluator who wants to judge
how the forge spends Claude's context.

## What it is

`CLAUDE.md` is loaded into every session and into every subagent.
A session is one conversation of Claude Code, Anthropic's agent for
the command line, in which the forge runs. A subagent is an isolated
agent that Claude launches for one job, such as a reviewer or a
documentation writer. Every character of the core is paid for in
each of them.

So the core keeps what must hold in every message:

- the roles, the prime directives and the working methods in short
- the document chain, persistence, versioning and the ID scheme
- the reviewers and the ledger (the state of a project, built from
  its documents)

Whatever does not have to hold in every message leaves the core by
one of three ways:

- A rule of one command lives with its owner: the command's own
  skill, or the definition of one artefact.
- A catalogue that the file tree already says stands nowhere.
- A whole block needed only at a moment at which no owner is read
  goes to a file read on demand.

A file read on demand is named in the core by one sentence. That
sentence gives the file's path together with the moment it is read
at.

## How it works

### The files read on demand

The files read on demand stand in `.claude/reference/`:

- `commands.md`: the table of the commands, read when a command is
  looked for.
- `id-prefixes.md`: the table of the ID prefixes, read when a prefix
  is looked for.
- `repository-layout.md`: the layout of the engine's root, read when
  a file of the engine is looked for.
- `project-layout.md`: the layout of a project and of a library,
  read when a file of a project is made, placed, named or looked
  for.
- `document-kinds.md`: the table of the document kinds, read when
  the kind of a document is looked for.
- `development.md`: what holds only while the forge itself is
  developed, read before a script, a test, a skill, an agent or a
  template of the engine is changed and when the forge's own project
  is worked.
- `scripts.md`: the index of the scripts.

Each of them is named by one sentence of the core, but for the index
of the scripts. The index of the scripts is named by the per-prompt
hook instead: a short text that Claude Code adds to every message
the principal (the person whose thinking is forged) sends.

`development.md` says of itself that whoever only uses the forge
needs none of its rules. The core names it and carries none of them.

### The path as text

The path to a file read on demand is written in the core as plain
text. It is never written as an import. An import would load the
file together with the core, and so nothing would be saved.

### Moving a block out

A block moved into `.claude/reference/` stands there word for word as
it stood in the core. Whoever read it in the core is repointed in
the same step: a check, the manual, a page of the documentation.

### The size of the core

The size of the always-loaded text is said in characters as loaded.
It is never said in lines.

### The three parts

The core's text is sorted into three parts:

- **AI engine**: the general mechanics under every framework.
- **framework**: what makes this forge Forge of Thought.
- **development**: what holds only while the forge itself is
  developed.

A part is opened by a hidden comment, `<!-- part: AI engine -->`,
`<!-- part: framework -->` or `<!-- part: development -->`. The mark
stands on a line of its own, from the first column, above the text
it opens. It stands only where the part changes. Where a part opens
a section, the mark stands under the section's heading, not above
it. The reason is that the script which builds the documentation map
cuts a section from its heading to the next heading. An item of a
list holds one part, since a mark cannot stand inside an item. A
legend in a comment under the title of the core says what the marks
are.

Claude Code strips a comment that opens at the first column before
the file is loaded. So the marks and the legend cost no context.

The marks are a sorting and no rule of conduct. Nothing cites them.
Where the boundary between the parts runs is not decided by the
marks.

### The same pattern at every prompt

A rule that must hold in a long conversation is not trusted to the
core alone. Text loaded once dissolves as the conversation grows.
Such a rule is repeated at every prompt by the per-prompt hook,
together with a pointer to its full shape. This is the first
instance of the same pattern: what is always on is one sentence and
a pointer, and the detail is a file read when its situation arises.

## Why

The sentence that names a file also names its moment. The reason is
that a file pointed at in words is opened only if the model decides
to open it.

Moving a block out of the core makes neither the documentation nor
the manual poorer. What leaves the core stands where they read it.

A file read on demand was chosen against three other ways:

- A skill that is no command: its description can fall out of the
  list Claude sees, where a sentence of the core cannot.
- A rule loaded with a kind of file: it was not tried in an isolated
  agent or after a compaction.
- An import: it saves no context.

The marks let a part be exported later without the file being cut in
two and without a character added to the context. Marks in the one
file were chosen against cutting the file in two with an include.
An include loads with the file that includes it, and so saves
nothing. They were also chosen against an ID on every rule, which is
put off until something needs to cite one rule alone.

### Judged by behaviour

Whether a file is reached for at its moment is seen in use.

### The price

A file read on demand is read only by Claude's own act. Nothing
loads it for Claude.

The stripping of the marks is the behaviour of the harness (Claude
Code, the program that runs Claude and its tools). It is not the
forge's behaviour.

## A worked example

Suppose the core holds a table that Claude needs only when it looks
up one kind of name, and no skill is read at that moment. The table
is moved word for word to a file in `.claude/reference/`, say
`.claude/reference/<table>.md`. In the core, the table is replaced
by one sentence with the path as text and the moment:

```
The <things>, each with what it means, are the table of
`.claude/reference/<table>.md`, read when a <thing> is looked for.
```

In the same step, every check, page of the manual and page of the
documentation that read the table in the core is repointed to the
new file. The core no longer pays for the table in every message.
Claude opens the file when such a name is looked for.

## See also

- [How the rules are held](how-the-rules-are-held.md): the other
  mechanisms that keep the rules in force.
- [What the forge is made of](../extend/what-it-is-made-of.md): every
  file of the operating layer, with when each is loaded.
- [Repository layout](../reference/repository-layout.md): the layout
  of the engine's root, the files read on demand among it.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
