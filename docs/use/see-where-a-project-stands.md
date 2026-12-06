---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 0657b6a46cfd77a5
inputs:
  - .claude/skills/forge/SKILL.md
  - .claude/skills/ledger/SKILL.md
  - scripts/forge-status.py
  - templates/project.md
  - templates/ledger.md#Reports
---

# See where a project stands

This page is for the principal (the person whose thinking is being
forged) who wants to know where a project stands. It shows what the
bare `/forge` map reports, what `/ledger` reports, and how to read
both. Both commands only read: the one thing they write is the
ledger, a state file that is made again at every reading.

## When to use it

- You open a project and want to know what exists, what is stale and
  what waits on you.
- You come back after a break and want a recommended next step.
- You want the same report for every project at once (`/ledger`).
- You want to know whether the project is level with its origin
  (the remote repository it was cloned from) before you write
  anything into it.

## The command

```
/forge <slug>
```

With no slug, Claude takes the project from the context and asks
where that is ambiguous. For a report from the ledger alone, for one
project or for all:

```
/ledger <slug>
```

## What happens

1. Claude makes the project's ledger with its script, then reads it
   and the list of states that can be worked.

   You should now see the report begin with the project's kind and
   language, taken from the project file, and a line saying whether
   the project is under git. "Not under git" is stated as a fact, not
   as a defect, as the status script reports it.

2. A library is material, not a project waiting for a brief. For a
   library the report gives its sources and research, stops after the
   git line, and offers `/ingest` as the only next step.

   You should now see no chain, no target states and no next step
   beyond that.

3. For any other project Claude reports the chain.

   - The artefacts that exist, each with its version and status.
   - The briefs, each with its mining state. A draft brief, or one
     that is `pending` or `partial`, is named as work waiting.
   - A layer the project does not have is not reported as missing.
   - Which target states can be worked from here, and for those that
     cannot, what is missing.
   - Which renders are stale, and which published files are.
   - Which libraries the project needs, and whether each is cloned
     alongside.

   You should now see each of these as a short group of lines.

4. Claude reports what waits on the principal.

   - Of the open threads, those something waits on and the high ones
     are named in words, with the thread's ID following in brackets
     as an address. The rest are a count by priority. The full list
     is `/thread`'s (see [Set a matter aside as a thread](set-a-matter-aside.md)).
   - Of whatever else waits, the few live matters are named in words
     and the rest are a count.

   You should now see sentences, not a table of IDs.

5. Claude recommends a next step in words. The recommendation is
   never a gate. Where more than one matter waits, it also offers a
   walkthrough, which works the matters one item per message (see
   [Walk through a list](walk-through-a-list.md)).

   You should now see one recommendation and, if several matters
   wait, the offer.

6. The last word of the map is the state of the engine and of the
   project against the origin, from one run of the status script
   with its remote option. The state is one of:

   - up to date
   - behind
   - ahead
   - diverged
   - no upstream (the origin was reached and has no such branch)
   - unreachable, with git's own reason
   - no origin

   Each state comes with its one offer. Where a repository is
   behind, the offer is described in
   [Pull from the remote](pull-from-the-remote.md).

   You should now see one state line per repository.

7. From the same run, Claude relays what waits on GitHub outside git
   and how what GitHub ran on the origin's head ended.

   - The open pull requests, the open issues and the discussions
     nobody of the repository has answered, one line each.
   - A line saying how the runs ended: passing, failing or running.
   - Where the script could not read them, one line saying why: no
     `gh` (GitHub's command-line tool), an origin that is not GitHub,
     no login or no network.

   The offer is to look at it before anything is written into the
   project. An issue or a discussion is taken up through
   `/github <number>` (see
   [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)).
   A failing run is taken up through a round that fixes it. The map
   itself runs none of this. Why the map says it is explained in
   [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

   You should now see the GitHub lines under the state line, or the
   one line that says why they are missing.

For the forge's own project the status script shows two repositories,
the engine and the project beside it, because `forge` names the whole
in the commands of git (see
[Projects and the engine](../about/projects-and-the-engine.md)).

## What `/ledger` adds

`/ledger <slug>` makes the ledger and gives the same report from it.
Without a slug it does so for every project. It is the door for a
reading of the ledger alone.

Claude reads aloud two things from the ledger:

- the lines the ledger script could not parse, which stand in the
  ledger's header as `unparsed:` lines
- the Reports section, which stands only when there is something to
  report, such as an ID defined twice

Fixing them belongs to the light check (`/check light`), not to
`/ledger`. What the ledger is made from is in
[The ledger, made from the records](../about/the-ledger.md), and its
tables and state words are in [Ledger](../reference/ledger.md).

## What you have afterwards

You have a report and a refreshed ledger. Nothing else is written. No
repository is pulled, merged or changed.

## If something goes wrong

- A project of the shape before the migration is said so, and
  nothing more is reported. The one remedy is `/migrate` (see
  [Migrate a project](migrate-a-project.md)).
- A remote that could not be reached is reported as "unreachable"
  with git's reason, and the report goes on to the next repository.
  A state is said only of an origin the script has just seen.
- When GitHub cannot be read, the report says so in one line and goes
  on.
- A merge or a rebase left standing in a repository is shown as a
  line saying how many files are in conflict.

## A worked example

A map for a project called `<slug>`, kind thought, language en,
under git:

```
Project <slug>: thought, en, its own git repository.

Chain: the brief at 1.0 (approved, mined), the intent at 0.4 (draft).
Can be worked from here: the assignment. Cannot yet: none.
Stale: one render. No published file is stale.
Libraries needed: one, cloned alongside.

Waiting on you: two threads. The question of how the pilot is
scoped is high and something waits on it [thread ID]. The thread on
reviewer wording is also high [thread ID]. Three more are open: two
normal, one low; the full list is /thread. Of the rest, one finding
is open on the intent, and one render is stale.

Next step: settle the scoping question first. Several matters wait,
so shall I walk you through them one at a time?

Remote: behind by 2 on the project; the engine is up to date.
Offer: pull before writing anything.
GitHub: one open issue, no unanswered discussion. The last run on
the origin's head passed.
```

## See also

- [The ledger, made from the records](../about/the-ledger.md): what the ledger is made from and why nobody writes it.
- [Set a matter aside as a thread](set-a-matter-aside.md): the full list of the open threads, and how a thread is born and taken up.
- [Pull from the remote](pull-from-the-remote.md): the offer the map makes when a repository is behind.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue or a discussion the map lists.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): why the map says what waits on GitHub and how what it ran ended.
- [Migrate a project](migrate-a-project.md): what to do when the map says a project is of the old shape.
- [Walk through a list](walk-through-a-list.md): how the matters waiting on the principal are worked.
- [Projects and the engine](../about/projects-and-the-engine.md): why `forge` names the engine and the forge's own project beside it.
- [Ledger](../reference/ledger.md): the ledger's tables and state words.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
