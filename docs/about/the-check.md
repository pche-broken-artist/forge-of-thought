---
generated: 2026-11-29
version: 7.26
made: derived
inputs-hash: 90cb3ab5f6e4f22c
inputs:
  - .claude/skills/check-contract/SKILL.md
  - .claude/skills/check/SKILL.md
  - .claude/skills/save/SKILL.md
  - .claude/skills/release/SKILL.md
  - projects/forge/10-intent.md#POS.0540
  - projects/forge/10-intent.md#POS.0570
  - projects/forge/10-intent.md#POS.1140
---

# The check

A check is an isolated reviewer that verifies whether files follow the
current conventions of the engine, mechanically and nothing more. This
page is for anyone who wants to know what a check looks at, why it
changes nothing itself, who files what it reports and when a check
runs.

## What it is

A check is a subagent: a separate run of Claude that sees nothing of
the conversation and reads what it needs from disk. It is one of the
three kinds of [isolated reviewers](isolated-reviewers.md). The three
have separate jobs:

- the check: mechanical conformance with the conventions
- the critic: the quality of the documents
- the challenger: the substance of the thinking

A document that is wrong or unclear but conforms draws no word from a
check. Whether a rule should be tightened is no matter for a check
either: it belongs to the intent, the document that says what is
wanted.

Each check owns one concern and none another's. The target of a check
is a project or the engine itself, and the check says which of the two
it takes. The set of checks is open: the members are described in
[Checks](../reference/checks.md), and a new one is made as
[Add a check](../extend/add-a-check.md) says.

## How it works

### It reads the rules at their owners

The rules a check verifies have owners:

- `CLAUDE.md`
- a template
- a position of the forge's own intent

A check names the owner of each rule and reads the rule there. It
never restates it.

### It is read-only

A check changes nothing: no document, no ledger, no index. (The ledger
is the one file of a project that states where everything stands, made
from the documents when it is read.) It returns its report and writes
no file.

The command `/check` does the rest:

1. It remakes the ledger first. The check then reads a current one.
2. It launches the check on the target, with nothing else said to it.
   The light check runs on a model of its own, named in its file, every
   other on the session model, the one the conversation runs on (see
   [The isolated reviewers](isolated-reviewers.md)).
3. When the report has findings, it files the report in the `reviews/`
   directory of the project and gives each new finding its ID. The
   report of the engine lands in the engine's own project.
4. It presents the report and offers the fixes.

A report that says "conforms" is filed nowhere.

### It reports findings only

What conforms is not reported, under no label. A few states count as
facts and not as findings, where the check says so, such as a project
without a repository. Each is named once, in one line.

Every finding carries:

- the place: the file and the line
- the rule it breaks, with the rule's owner
- one proposed fix, in a sentence

The findings are ranked by severity: what would mislead or break first
comes first.

### It remembers

Before it reports, a check reads the findings in the target's ledger
and its own earlier reports. What it does with a known finding depends
on its state:

- A finding already filed is reported under the ID it has, as still
  open or reopened.
- A finding rejected by a recorded decision is not raised again. At
  most it is named once as a fact, with the decision cited.

### It is advisory

Nothing blocks. The findings are settled by walkthrough, one finding
per message, each closed with a verdict. The verdicts belong to the
principal (the person whose thinking is forged, who decides on
everything). A pure matter of bookkeeping, such as a missing field of
an index entry, may be marked "immediate fix". Claude then offers it
at once, as a step of its own, and applies it on the principal's word.

### Who runs which check

Which checks run together is the caller's choice. Checks never call
each other, and none runs on Claude's own judgement.

| Caller | What it runs |
|---|---|
| `/save` | `light`; with `--quick`, none |
| `/release` of a project | `light` and `project` on it |
| `/release` of the engine | `engine` on the engine, `light` and `project` on the engine's own project |
| the principal's word, through `/check` | any check |

A finding does not stop a save unless the principal asks for its fix.
A release by hand settles the findings before it goes on. When the
principal orders it to go on first, what he has not settled is parked
by that word. A release with `--auto` differs in two ways:

- A fix in the operating layer (the files Claude works by) or in
  bookkeeping that changes no position and no meaning of a rule is made
  by Claude and listed before the save.
- A finding that is severe, whose fix would change a position or a
  rule, or that calls for a decision stops the release. Nothing is
  parked on the principal's behalf.

## Why

- **One mechanism for every reviewer.** The check runs on the mechanism
  of the critic and the challenger. It can take further kinds of check
  as they come.
- **A finding has an ID.** A finding without one has no place for its
  verdict. A rejected one would return at the next run, and nobody
  could tell why one reviewer's findings are kept and another's are
  not.
- **The command files, not the check.** IDs are given in one place. Two
  reviewers run at once would otherwise take the same ID. A check that
  every save runs would otherwise write into the project at every save.
- **The save runs only the light check.** The full check left the save
  because it cost minutes and a walkthrough every time.
- **The checks of a release come before its renders.** A render is an
  output generated from the documents. A fix made in the walkthrough is
  then already in what the renders are made from.
- **A stale render is no finding.** A release regenerates the README
  and the release notes anyway. The finding was void at every release
  and noise everywhere else.

Why a check leaves substance and quality alone is told only as a
division of work among the three reviewers; a further reason is not
recorded. Why each check owns one concern: the reason is not recorded.

## A worked example

A project `my-project` has an index of its sources. One entry was
written without the field that says what the source is for, and the
version in the header of one document differs from the one in the
document's history.

The principal types `/check light my-project`. The check reads its
rules at their owners and returns two findings:

1. The version in the header and the version in the history disagree.
   It stands first, because it would mislead a reader. The finding
   names the file and the line, the rule with its owner, and the fix:
   set the header to the version the history has.
2. The index entry lacks a field. The finding is marked "immediate
   fix".

The command files the report in the project's `reviews/` and gives
both findings an ID. Claude presents them in that order. It offers the
missing field at once, and the principal says yes. The walkthrough then
takes the header, and the principal rejects the finding with a reason.
That rejection is recorded as a decision.

At the next save the light check runs again. The index conforms and is
not mentioned. The header still differs, but the check reads in the
ledger that this was decided and raises no finding. The run finds
nothing, and nothing is filed.

## See also

- [Check conformance](../use/check-conformance.md): running a check.
- [The isolated reviewers](isolated-reviewers.md): what the three kinds
  of reviewer share, the model they run on among it.
- [Checks](../reference/checks.md): the checks and what each verifies.
- [Add a check](../extend/add-a-check.md): adding a check of one's own.
- [The documentation](the-documentation.md): the documentation run,
  which files what it cannot place as a check's report.
- [Glossary](../reference/glossary.md): every term of the forge in one
  line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
