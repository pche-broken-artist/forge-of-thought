---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: d09448957ee73502
inputs:
  - .claude/skills/forge/SKILL.md
  - .claude/skills/ledger/SKILL.md
  - scripts/forge-status.py
  - templates/project.md
  - templates/ledger.md#Reports
---

# See where a project stands

This page is for the principal (whoever's thinking is being forged) who wants to know the state of a project. It says what the bare `/forge` map and `/ledger` report, and what you do with them. Both are read-only: they write nothing into the project except the ledger, which is made fresh each time.

## When to use it

- You open a project and want to know what exists, what is stale and what waits on you.
- You want to know, before you write anything, whether the project is behind its origin.
- You want the state of every project at once (`/ledger` without a slug).

## The command

```
/forge my-project
```

The slug is a placeholder. Without a slug, Claude infers the project from the context and asks if that is ambiguous. For a ledger-only reading of one project or of all of them:

```
/ledger my-project
```

## What happens

1. Claude makes the project's [ledger](../about/the-ledger.md) with its script and reads it. The ledger is the single record of state, made at read time; nobody writes it.
   You should now see the report begin from a fresh ledger.

2. It reports the project's kind and language from the project file, and whether the project is under git. The git fact comes from the status script: a repository of its own, or "not under git". It is stated as a fact, never as a defect.
   You should now see the kind, the language and the git line.

3. If the project is a library, the report stops after its material (sources and research) and the git line. A library has no chain, so there are no target states and no next step beyond `/ingest`.
   You should now see a short report that ends at the git line.

4. For any other project, Claude lists:
   - the artefacts that exist, with version and status
   - the briefs, with their mining state; a draft brief, or one marked `pending` or `partial`, is named as work waiting
   - which target states can be worked from here, and for the others what is missing
   - which renders are stale, and which published files are stale
   - the libraries the project needs, and whether each is cloned alongside

   A layer the project does not have is not reported as missing. How staleness is defined is the business of the render and publish commands; the map only reports it.
   You should now see the artefacts and the states you can work.

5. It says what waits on you:
   - of the open threads, those something waits on and the high ones, named in words with the ID in brackets after as an address
   - the other open threads as a count by priority; the full list is the one `/thread` gives (see [Set a matter aside as a thread](set-a-matter-aside.md))
   - of whatever else waits, the few live matters in words and the rest as a count

   You should now see the matters as sentences, not as a table of IDs.

6. Claude recommends the natural next step in words. It is a recommendation, never a gate. Where more than one matter waits on you, it offers a walkthrough (see [Walk through a list](walk-through-a-list.md)).
   You should now see one recommended step and, if several matters wait, the offer.

7. The last word is the state of the engine and of the project against the origin, from the status script run with its remote option. It is one of:
   - up to date
   - behind
   - ahead
   - diverged
   - no upstream
   - unreachable, with git's own reason
   - no origin

   Each state comes with its one offer; when a repository is behind, that is the one described in [Pull from the remote](pull-from-the-remote.md).
   You should now see the state against the origin.

8. From the same run, the report relays what waits on GitHub outside git: the open pull requests, the open issues and the discussions nobody of the repository has answered, one line each. It also relays how what GitHub ran on the origin's head ended. If the script cannot read these, it prints one line saying so and why (no `gh`, an origin that is not GitHub, no login, no network). Why the map says this is explained in [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).
   You should now see a `github:` line and, where something ran, a `ci:` line.

The offer is to look at it before anything is written into the project. An issue or a discussion is taken up through `/github <number>` (see [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)). A failing run is taken up in a round that fixes it. The map itself runs none of this.

For the forge's own project the status script shows two repositories, the engine and the project beside it, because `forge` names the whole in git commands (see [Projects and the engine](../about/projects-and-the-engine.md)).

## What `/ledger` adds

`/ledger [slug]` makes the ledger and gives the same report from it, for one project or for all. It reads aloud two things:

- the lines the ledger script could not parse (the `unparsed:` lines of its header)
- the ledger's Reports section, which the script writes only when it finds something: an ID defined twice, a closed thread touched by a later commit, or a thread cited with neither a thread file nor a closed record

It does not fix them. Fixing them is the job of the light check (`/check light`). The tables and state words of the ledger are in [Ledger](../reference/ledger.md).

## What you have afterwards

A fresh ledger, a report of where the project stands, a recommended next step and the state of the repository against its origin. Nothing else is changed.

## If something goes wrong

- The report says the project is of the shape before the migration, and nothing more. It has no project file, and the one remedy is the migration (see [Migrate a project](migrate-a-project.md)).
- The origin is "unreachable": the status script says it with git's own reason and goes on. No state is claimed for an origin it has not just seen.
- The `github:` line says it could not read GitHub: the cause is one of no `gh`, an origin that is not GitHub, no login or no network. The rest of the report stands.
- The status script stops with "Project '<slug>' not found": the slug names no directory under `projects/`.

## A worked example

You type `/forge my-project`. The map reads, in shortened form:

```
my-project: kind thought, language en, own git repository.

Artefacts: brief 1.0 approved (mined), intent 0.4 draft.
Can be worked from here: assignment. Not yet: nothing missing.
Stale: the readme render. No stale published file.
Libraries: one needed, cloned alongside.

Waiting on you:
- A thread about the choice of the pilot team, which the intent
  waits on, and a high thread about the budget owner ([the ID of
  each stands here as an address]).
- Three more open threads: two normal, one low.
- Two live matters besides: an unanswered review finding and a
  draft brief.

Next step: settle the pilot team first, since the intent waits on
it. Several matters wait, so a walkthrough is on offer.

Origin: behind 2. Offer: /pull.
github: could not read (not logged in to gh).
```

You answer the offer. Claude pulls first, and then takes the matters one at a time.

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

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
