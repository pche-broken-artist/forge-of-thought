---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 8c8ba80fbb1ee381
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
has loaded at all times. This page explains what the core keeps,
what leaves it for a file that is read only when its moment comes,
and why the core's text is sorted into three parts. It is written
for whoever extends the forge and for whoever evaluates it.

## What it is

`CLAUDE.md` in the engine's root is loaded into every session and
every subagent. A session is one conversation with Claude from its
start to its end. A subagent is a separate run of Claude with a
context of its own, which sees nothing of the conversation. Every
character of the core is paid in each of them: it takes room in the
context of every run, whether the run needs it or not.

So the core keeps what must hold in every message. Among it are the
roles of the principal (the person whose thinking is forged) and of
Claude, the prime directives, the working methods in short, the
chain of documents, persistence, versioning, the scheme of IDs, the
reviewers and the ledger (the file that holds the state of a
project, made from the documents when it is read).

Everything else leaves the core by one of three ways:

- A rule of one command: it lives with its owner, the command's own
  definition.
- A catalogue the tree of files already says: it stands nowhere.
  The tree itself is the catalogue.
- A whole block needed only at a moment at which no owner is read:
  it goes to a file read on demand.

A file read on demand is named in the core by one sentence. That
sentence gives the path of the file together with the moment at
which it is read.

The size of the always-loaded text is said in characters as
loaded, never in lines.

## How it works

### The files read on demand

The files read on demand stand in `.claude/reference/`. Each holds
what Claude needs at a moment and not in every message:

- `commands.md`: the table of the commands, each with its arguments
  and its purpose in a line. The core names it to be read when a
  command is looked for.
- `id-prefixes.md`: the table of the ID prefixes. The core names it
  to be read when a prefix is looked for.
- `repository-layout.md`: the root of the engine, file by file. The
  core names it to be read when a file of the engine is looked for.
- `project-layout.md`: the layout of a project and of a library.
  The core names it to be read when a file of a project is made,
  placed, named or looked for.
- `document-kinds.md`: the table of the kinds of document, and the
  files that have none. The core names it to be read when the kind
  of a document is looked for.
- `development.md`: what holds only while the forge itself is
  developed. Whoever only uses the forge needs none of it. The core
  names it to be read before a script, a test, a skill, an agent or
  a template of the engine is changed, and when the forge's own
  project is worked.
- `scripts.md`: the index of the scripts. This one file is not
  named by the core. The per-prompt hook names it instead: a script
  that Claude Code runs at every message the principal sends.

Claude Code is Anthropic's agent for the command line, in which the
forge runs.

The path of each file is written in the core as text, never as an
import. An import would load the file together with the core, and
so would save nothing.

A file moved out of the core stands in its new place word for word
as it stood. Whoever read it in the core is repointed in the same
step: a check, the manual or a page of the documentation.

The same pattern is older than these files. A rule that must hold in
a long conversation is repeated at every prompt by the per-prompt
hook, not trusted to the core alone. That was the first instance of
the pattern: what is always on is one sentence and a pointer, and
the detail is a file read when its situation arises.

### The three parts of the core

What the core says belongs to one of three parts:

- The AI engine: the general mechanics under every framework.
- The framework: what makes this forge Forge of Thought.
- Development: what holds only while the forge itself is developed.

The part is marked in the file itself. A hidden comment opens a
part, such as `<!-- part: development -->`. It stands on a line of
its own from the first column, above the text it opens. Where a part
opens a section, the mark stands under the section's heading. A mark
stands only where the part changes. One item of a list holds one
part, since a mark cannot stand inside an item.

Claude Code strips a comment that opens at the first column before
the file is loaded. The marks therefore cost no context.

The marks are a sorting and no rule of conduct. Nothing cites them,
and they do not decide where the boundary between the parts runs.

## Why

A file pointed at in words is opened only if the model decides to
open it. So the sentence that names a file also names its moment:
the moment is what tells Claude to reach for it.

Neither the documentation nor the manual grows poorer when a block
leaves the core. What leaves stands where they read it.

A file read on demand was chosen against other ways of holding the
same text:

- Against a skill that is no command: the description of such a
  skill can fall out of the list Claude sees, where a sentence of
  the core cannot.
- Against a rule loaded with a kind of file: such a rule was not
  tried in an isolated agent or after a compaction of the
  conversation.
- Against an import: an import saves no context.

The marks let a part be exported later without the file being cut
in two, and without a character added to the context. Cutting the
file in two with an include was not chosen, because the included
file loads with the file that includes it and saves nothing. An ID
on every rule was put off until something needs to cite one rule
alone.

The design is judged by behaviour. Whether a file is reached for at
its moment is seen in use.

The price is twofold:

- A file read on demand is read by Claude's own act. Nothing loads
  it for Claude.
- The stripping of the marks is the behaviour of Claude Code, not
  of the forge.

## A worked example

Take a generic rule needed only at one moment: how a file is named
when it is placed in a project. Standing in the core, it is paid in
every message, though it matters only when a file is placed.

Before, the core carries the whole block:

```
## Naming
<the whole rule on how a file of a project is named, with its
cases and its exceptions>
```

After, the block stands word for word in a file of
`.claude/reference/`, and the core carries one sentence:

```
How a file of a project is named is
`.claude/reference/<name>.md`, read when a file of a project is
made, placed or named.
```

In the same step, every check, page of the manual or page of the
documentation that read the block in the core is repointed to the
new file. The path stays plain text, so the file is not loaded with
the core. When Claude comes to place a file, the sentence names both
the file and the moment, and Claude opens it.

## See also

- [How the rules are held](how-the-rules-are-held.md): the other
  mechanisms that keep the rules in force.
- [What the forge is made of](../extend/what-it-is-made-of.md):
  every file of the operating layer, with when each is loaded.
- [Repository layout](../reference/repository-layout.md): the layout
  of the engine's root, the files read on demand among it.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
