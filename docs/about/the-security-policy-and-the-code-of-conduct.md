---
generated: 2026-12-04
version: 7.30
made: derived
inputs-hash: 423c7cd69214ea37
inputs:
  - projects/forge/10-intent.md#POS.1920
  - CLAUDE.md#Repository layout
---

# The security policy and the code of conduct

The security policy and the code of conduct are the two fixed files
at the root of the engine. Neither is generated from anything. This
page explains what each file is, what the security policy promises
and why neither file is a render. It is written for the user who
works with the forge, for the extender who adds to it and for the
evaluator who wants to understand how it is run.

## What it is

Most files at the root of the engine are renders. A render is an
output generated from the documents of the chain and never edited by
hand (see [Renders and recipes](renders-and-recipes.md)). Two files
stand beside them that are no render and derive from nothing in the
chain:

- `SECURITY.md`: the security policy. It is the principal's own text.
  The principal is the person whose thinking is forged.
- `CODE_OF_CONDUCT.md`: the code of conduct. It is the Contributor
  Covenant 3.0, word for word.

Where the two files stand among the other files of the root is shown
in [Repository layout](../reference/repository-layout.md). The
contributing file a visitor reads points at both of them (see
[Make a change to the forge](../extend/how-a-change-is-made.md)).

## How it works

### The security policy

The policy says, by kind, how a problem is reported, what the forge
promises, what is supported, what the forge does on the machine and
what is in scope.

**Reporting.** A problem is reported through GitHub's private
vulnerability reporting. This is a setting of the repository. It is
switched on before the file points at it. The fallback is the private
way the contributing file names. A problem is never reported as a
public issue. The reason for the private channel is not recorded.

**What the forge promises.** The forge promises these things and
nothing else:

- an acknowledgement within seven days;
- a fix or a decision, at the principal's pace, told to the reporter
  first;
- credit in the advisory, unless the reporter declines it.

There is no bounty, no safe harbour and no form. The reason for these
exact promises is not recorded.

**What is supported.** Only the latest release on `main` is
supported. A fix arrives in the next release.

**What the forge does on the machine.** The policy says this by kind,
not in detail:

- the forge is made of instruction files;
- it runs no server;
- it works with the user's own permissions;
- it calls programs it finds on the PATH;
- it sends nothing but what the user sends;
- the data it reads may carry instructions;
- the permissions are a guard, not a sandbox.

The specifics are left to the documentation pages, which a release
regenerates. So the policy file stays true without a recipe.

**What is in scope.** A problem is in scope when one of these makes
the forge write, run, send or publish what its rules do not say:

- a script;
- a hook;
- a file of the engine;
- a piece of data.

Out of scope are:

- Claude Code itself and the tools the scripts call;
- the user's permission mode;
- the content of the user's projects.

### The code of conduct

The code of conduct is the Contributor Covenant 3.0, unchanged. It
stands under its own licence, CC BY-SA 4.0. The README names that
licence beside the engine's licence, CC BY 4.0. Its reporting
sentence points at the private way the contributing file names. Its
suggested remedies are kept.

### What the two files do not have

Neither file is a render. Neither has the things the forge keeps for
its own documents:

- no companion (the history file beside a versioned document);
- no row in the ledger (the state of a project, made by a script at
  read time);
- no check (the mechanical test of conformance with the conventions).

The same holds for every file that is the principal's own. A change
to either file is made on the principal's word.

Terms of the forge used here are explained in one line each in the
[Glossary](../reference/glossary.md).

## Why

A policy whose threat model is derived from the design stays true
only when it is rendered again. A release renders the documentation
again, but not a policy. So the policy says what the forge does by
kind and leaves the specifics to the documentation pages. Because of
this, the policy needs no recipe to stay true.

A standard that is adopted is worth exactly its unchanged text. So
the code of conduct is the Contributor Covenant word for word.

## A worked example

The policy asks for no form. What follows is one possible shape of a
report, taken from no real report.

A visitor notices that a document they register as a source carries
text that makes a script of the forge run a program the rules do not
say it runs. This is a piece of data making the forge run something
beyond its rules, so it is in scope. The visitor checks that the
problem shows on the latest release on `main`.

The visitor opens a private vulnerability report on the repository.
In it they say:

- which part is involved (the script, and the kind of data that
  triggers it);
- what the forge did that its rules do not say;
- the steps that make it happen again;
- whether they want credit in the advisory.

Within seven days the visitor gets an acknowledgement. Later, at the
principal's pace, the visitor is told first of the fix or of the
decision. A fix arrives in the next release, with the visitor
credited in the advisory unless they declined it.

A different report would be out of scope. One example is a report
that a permission mode the user chose let Claude Code act without
asking. Another is a report about the content of a user's own
project.

## See also

- [Make a change to the forge](../extend/how-a-change-is-made.md): the
  contributing file a visitor reads, which points at both.
- [Renders and recipes](renders-and-recipes.md): what a render is and
  what the principal's own files beside the forge's are.
- [Repository layout](../reference/repository-layout.md): where the
  two files stand among the root's files.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-04 for version 7.30 from the files the
front-matter names; never edited by hand.
