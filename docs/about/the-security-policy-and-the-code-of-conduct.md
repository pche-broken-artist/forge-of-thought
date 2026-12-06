---
generated: 2026-12-06
version: 7.33
made: derived
inputs-hash: 9714cb1f03ed397e
inputs:
  - projects/forge/10-intent.md#POS.1920
  - .claude/reference/development.md#The files of the public repository
---

# The security policy and the code of conduct

The security policy and the code of conduct are the two files at the
root of the engine that are not made from anything else. This page
explains what each one is, what the security policy promises and
why neither file is regenerated like the other files beside it. It
is for the user who works with the forge, the extender who adds to
it and the evaluator who wants to understand how it is governed.

## What it is

Most files at the root of the engine are renders. A render is an
output generated from the documents of the chain by a recipe, and
it is never edited by hand ([Renders and recipes](renders-and-recipes.md)).
Two files stand beside them that are no render and are made from
nothing in the chain:

- `SECURITY.md`: the security policy, the principal's own text.
- `CODE_OF_CONDUCT.md`: the code of conduct, the Contributor
  Covenant 3.0 word for word.

The principal is the person whose thinking is forged, and the final
authority on everything the forge holds. Where the two files stand
among the other files of the root is shown in
[Repository layout](../reference/repository-layout.md). The
contributing file that a visitor reads points at both
([Make a change to the forge](../extend/how-a-change-is-made.md)).

## How it works

### How a problem is reported

A security problem is reported through GitHub's private
vulnerability reporting. This is a setting of the repository, and
it is switched on before the policy points at it. If that way is
not available, the fallback is the private way that the contributing
file names. A problem is never reported as a public issue. The
reason for the private channel is not recorded.

### What the forge promises

The policy promises three things:

- an acknowledgement of a report within seven days;
- a fix or a decision at the principal's pace, told to the reporter
  first;
- credit in the advisory, unless the reporter declines it.

It promises nothing else. There is no bounty, no safe harbour and
no form to fill in. The reason for these exact promises is not
recorded.

### What is supported

Only the latest release on `main` is supported. A fix arrives in the
next release. The reason is not recorded.

### What the forge does on the machine

The policy says by kind what the forge does on the machine where it
runs:

- it works through instruction files;
- it runs no server;
- it runs with the user's own permissions;
- it calls programs found on the PATH;
- it sends nothing but what the user sends;
- the data it reads may carry instructions;
- permissions are a guard, not a sandbox.

The specifics are left to the documentation pages, which a release
regenerates. The policy names only the kinds, so that it stays true
without a recipe to remake it.

### What is in scope and what is not

In scope is anything of the forge that makes it write, run, send or
publish what its rules do not say:

- a script;
- a hook (a script that Claude Code runs at a fixed moment, such as
  at every prompt);
- a file of the engine;
- a piece of data.

Out of scope are:

- Claude Code (Anthropic's agent for the command line, in which the
  forge runs) and the tools the scripts call;
- the user's permission mode;
- the content of the user's projects.

### The code of conduct

The code of conduct is the Contributor Covenant 3.0, word for word.
It stands under its own licence, CC BY-SA 4.0, which the README
names beside CC BY 4.0. Its sentence on reporting points at the
private way that the contributing file names. Its suggested
remedies are kept as the Covenant has them.

### What neither file has

Neither file is a render. Neither has a companion history, a row in
the ledger (the table of state that a script builds from the
documents when it is read) or a check. The same holds for every file
of the principal's own beside the forge's files. A change to either
file is made only on the principal's word.

## Why

A security policy whose threat model is derived from the design
stays true only while it is re-rendered. A release re-renders the
documentation, not a policy. So the policy is the principal's own
text, and it says what the forge does by kind, while the specifics
live on the pages that a release does regenerate.

A standard that is adopted is worth exactly its unchanged text. That
is why the code of conduct is the Covenant word for word and is not
made from anything of the forge.

## A worked example

A visitor notices that a piece of data in a project could lead a
script of the engine to run a program that no rule of the forge
says it should run. This is in scope: a piece of data making the
forge run what its rules do not say.

The visitor does not open a public issue. They send a private
vulnerability report through GitHub. The report says which version
they used (the latest release on `main`), which script and which
data were involved, what they did, and what the forge ran that it
should not have.

Within seven days the visitor receives an acknowledgement. Later
they are told of the fix or of the decision before anyone else is.
The fix arrives in the next release, and the advisory credits the
visitor unless they decline the credit.

## See also

- [Make a change to the forge](../extend/how-a-change-is-made.md):
  the contributing file a visitor reads, which points at both.
- [Renders and recipes](renders-and-recipes.md): what a render is and
  what the principal's own files beside the forge's are.
- [Repository layout](../reference/repository-layout.md): where the
  two files stand among the root's files.
- [Glossary](../reference/glossary.md): every term of the forge in
  one line.

Generated on 2026-12-06 for version 7.33 from the files the
front-matter names; never edited by hand.
