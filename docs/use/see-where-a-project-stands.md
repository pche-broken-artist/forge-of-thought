---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: 94104765fd0a00c2
inputs:
  - .claude/skills/forge/SKILL.md
  - .claude/skills/ledger/SKILL.md
  - scripts/forge-status.py
  - templates/project.md
  - templates/ledger.md#Reports
---

# See where a project stands

This page shows how to ask Claude where a project stands: the bare `/forge` map reports the whole state of a project, and `/ledger` gives the same report from the ledger alone. It is for the principal (whoever's thinking is being forged) who comes back to a project and wants to know what exists, what is stale and what waits on a decision.

## When to use it

- You return to a project and want to know what is there before you work on it.
- You want to know what waits on you, and what the next step could be.
- You want to know whether the engine or the project is behind its origin, or whether something waits on GitHub.

## The command

```
/forge <slug>
```

Without a slug Claude infers the project from the conversation and asks if that is ambiguous. For a ledger-only reading of one project or of all of them:

```
/ledger <slug>
```

Without a slug, `/ledger` reports every project.

## What happens

1. Claude makes the project's [ledger](../about/the-ledger.md) with its script. The ledger is made at the moment of reading, so the report is never older than the files. You should now see Claude reading the ledger and the list of states a target can be worked from.

2. Claude says what kind of project it is. It reads the kind and the language from the project file, and says whether the project is under git, as the status script reports it. A project that is not under git is stated as a fact, not as a defect. You should now see the kind, the language and one line on git.

3. A library is material, not a project waiting for a brief. For a library Claude reports its sources and research and stops after the git line, with no chain, no target states and no next step beyond `/ingest`. You should now see a short report that ends at the git line.

4. For any other project Claude reports the chain:
   - the artefacts that exist, with their versions and status
   - the briefs, with their mining state, a draft, `pending` or `partial` brief named as work waiting
   - the target states that can be worked from here, and what is missing for those that cannot
   - the stale renders and the stale published files (what makes them stale is given in the [ledger reference](../reference/ledger.md))
   - the libraries the project needs, and whether each is cloned alongside

   A layer the project does not have is not reported as missing. You should now see each artefact with its version and status.

5. Claude reports what waits on the principal:
   - of the open threads, those something waits on and the high ones, named in words with the ID following in brackets as an address
   - the rest of the threads as a count by priority; the full list is given by `/thread` (see [Set a matter aside as a thread](set-a-matter-aside.md))
   - of whatever else waits, the few live matters in words and the rest as a count

   You should now see the matters in sentences, not as a table of IDs.

6. Claude recommends the natural next step in words. The recommendation is never a gate. Where more than one matter waits on you, it offers a walkthrough, the way of working a list one item per message (see [Walk through a list](walk-through-a-list.md)). You should now see one recommendation and, where it applies, the offer.

7. The last word of the map is the state of the engine and of the project against the origin. Claude takes it from one run of the status script and says it as a fact:
   - up to date
   - behind
   - ahead
   - diverged
   - no upstream
   - unreachable, with git's own reason
   - no origin

   Each state comes with its one offer. A repository that is behind is dealt with as [Pull from the remote](pull-from-the-remote.md) describes. For the forge's own project the status script shows two repositories, the engine and the project beside it (see [Projects and the engine](../about/projects-and-the-engine.md)). You should now see the state against the origin, one line for each repository.

8. From the same run Claude relays what waits on GitHub outside git, as the script prints it, one line each:
   - the open pull requests
   - the open issues
   - the discussions nobody of the repository has answered

   It also relays how what GitHub ran on the origin's head ended. Where the script could not read them, the one line says so and why. The offer is to look at it before anything is written into the project: an issue or a discussion through `/github <number>` (see [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)), a failing run through a round that fixes it. The map only says it looked and runs none of it. The reason for the reading is given in [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md). You should now see the GitHub lines and the state of the last run, or the one line saying why they could not be read.

## What you have afterwards

You have a spoken report and nothing else. The map writes nothing into the project, except the ledger the script makes, which is never kept in git. The same holds for `/ledger`.

`/ledger` gives the same report from the ledger, for one project or for all. It reads aloud the lines the ledger script could not parse (the `unparsed:` lines of the header) and its Reports section. That section stands only when there is something to say, for example an ID defined twice or a closed thread touched by a later commit. Fixing them is the job of the light check, `/check light`.

## If something goes wrong

- The project is of the shape before the migration: the map says so and nothing more. The way out is in [Migrate a project](migrate-a-project.md).
- The remote is unreachable: the state is reported with git's own reason, and the report goes on. No state is said of an origin that was not just seen.
- GitHub cannot be read (no `gh`, an origin that is not GitHub, no login, no network): the report carries one line saying so, and goes on.
- The ledger has unparsed lines or a Reports section: they are read aloud, and `/check light` is the one that fixes them.

## A worked example

A map for a project with the placeholder slug `my-project`, as Claude might say it:

> `my-project` is a thought project in English, in its own git repository. It has a brief at 0.3 (draft, mined in part), an intent at 0.4 (draft) and one stale render, the pitch. The states that can be worked from here are the intent and the assignment; the assignment waits for an approved intent. The project needs one library, and it is cloned alongside.
>
> Three matters wait on you. The thread on how the pilot is measured (…) is high and something waits on it. The thread on the naming of the roles (…) is high. One finding of the critic on the intent is open. Besides these there are two normal and one low thread; the full list is `/thread`.
>
> I recommend settling the pilot measurement first, because the assignment waits on it. Shall we walk through the three matters, one at a time?
>
> The project is up to date with its origin. On GitHub one issue waits and the last run on the origin's head passed. Looking at the issue is yours to say: `/github <number>`.

In the real report each bracket holds the ID of its thread, as the reader sees it.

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

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
