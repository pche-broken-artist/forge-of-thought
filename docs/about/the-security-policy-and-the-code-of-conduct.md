---
generated: 2026-12-12
version: 7.41
made: derived
inputs-hash: 326637e0b175d3ee
inputs:
  - projects/forge/10-intent.md#POS.1920
  - .claude/reference/development.md#The files of the public repository
---

# The security policy and the code of conduct

The security policy and the code of conduct are the two fixed files
at the root of the forge's repository. They are not generated from
anything. This page explains what each file is, what the security
policy promises and what it leaves out, and why neither file is
regenerated with the rest. It is written for the user who works with
the forge, for the extender who adds to it, and for the evaluator who
wants to understand how the forge treats a security problem.

## What it is

The root of the repository holds renders. A render is a file
generated from the documents of the chain and never edited by hand,
such as the README ([Renders and recipes](renders-and-recipes.md)).
Two files stand beside the renders that are not renders and derive
from nothing in the chain:

- `SECURITY.md`: the security policy. It is the principal's own text.
  The principal is the person whose thinking is forged and who has
  the final word on all content.
- `CODE_OF_CONDUCT.md`: the code of conduct. It is the Contributor
  Covenant 3.0, word for word.

Where the two files stand among the other files of the root is shown
in [Repository layout](../reference/repository-layout.md). A visitor
who wants to contribute reaches both from the contributing file
([Make a change to the forge](../extend/how-a-change-is-made.md)).

## How it works

### How a problem is reported

A security problem is reported through GitHub's private vulnerability
reporting. That is a setting of the repository. It is switched on
before the policy points at it. Where that way is not available, the
fallback is the private way that the contributing file names. A
security problem is never reported as a public issue.

### What the forge promises

The policy promises four things:

- an acknowledgement of the report within seven days;
- a fix or a decision, at the principal's pace, told to the reporter
  first;
- credit in the advisory, unless the reporter declines it;
- nothing else.

The policy says plainly what it does not offer:

- no bounty;
- no safe harbour;
- no form for the report.

The reason for these exact promises is not recorded. The reason for
the private channel is not recorded either.

### What is supported

Only the latest release on `main` is supported. A fix arrives in the
next release.

### What the forge does on the machine

The policy describes what the forge does on the machine by kind, not
in detail:

- it consists of instruction files;
- it runs no server;
- it works with the user's own permissions;
- it calls programs found on the PATH;
- it sends nothing but what the user sends;
- the data it reads may carry instructions;
- the permissions are a guard, not a sandbox.

The specifics are left to the documentation pages that every release
regenerates. This is so that the policy stays true without a recipe
behind it.

### What is in scope and what is not

In scope is anything that makes the forge write, run, send or publish
what its rules do not say. That can be:

- a script;
- a hook;
- a file of the engine;
- a piece of data.

Out of scope are:

- Claude Code and the tools the scripts call;
- the user's permission mode;
- the content of the user's projects.

### The code of conduct

The code of conduct is the Contributor Covenant 3.0 without a change.
It stands under its own licence, CC BY-SA 4.0. The README names that
licence beside CC BY 4.0. The sentence of the covenant on reporting
points at the private way of the contributing file. The remedies the
covenant suggests are kept.

### How the two files are kept

Neither file is a render. Neither has a history companion, a row in
the ledger (the forge's state table, built from the documents at read
time) or a check. The same holds for every file that is the
principal's own. A change to either file happens only on the
principal's word. The terms used here are explained in the
[Glossary](../reference/glossary.md).

## Why

The security policy is not a render because a render stays true only
when it is regenerated. A policy whose threat model were derived from
the design would go stale between renders. A release regenerates the
documentation, not a policy. The policy therefore says by kind what
the forge does, and the documentation pages carry the specifics that
change with each release.

The code of conduct is kept word for word because a standard that is
adopted is worth exactly its unchanged text.

## A worked example

The policy prescribes no form for a report. The following is one
shape a report could take, drawn from what the policy puts in scope.

A visitor notices that a file in a project, read by the forge as
data, carries a sentence that leads a script of the engine to run a
program the forge's rules do not say. This is in scope: a piece of
data makes the forge run what its rules do not say. The visitor does
not open a public issue. They open a private vulnerability report on
the repository. In it they say:

- what they ran, on the latest release on `main`;
- which file carried the data, described in general terms;
- what the forge then did that its rules do not say;
- the steps to reproduce it;
- whether they wish to be credited in the advisory.

Within seven days the visitor receives an acknowledgement. Later they
hear, before anyone else, whether a fix will come in the next release
or what was decided instead.

Had the program run only because the visitor's own permission mode
allowed everything, or because of a fault in Claude Code itself, the
report would be out of scope.

## See also

- [Make a change to the forge](../extend/how-a-change-is-made.md):
  the contributing file a visitor reads, which points at both.
- [Renders and recipes](renders-and-recipes.md): what a render is and
  what the principal's own files beside the forge's are.
- [Repository layout](../reference/repository-layout.md): where the
  two files stand among the root's files.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-12-12 for version 7.41 from the files the
front-matter names; never edited by hand.
