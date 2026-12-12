---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: ba32ee93d691cb1b
inputs:
  - .claude/skills/forge/SKILL.md
  - .claude/skills/ledger/SKILL.md
  - scripts/forge-status.py
  - templates/project.md
  - templates/ledger.md#Reports
---

# See where a project stands

This page shows how to ask Claude where a project stands, for the
principal (the person whose thinking is being forged) who wants one
report of the chain, of what waits on him and of the state against the
remote. The bare `/forge` command gives the full map, and `/ledger`
gives the same report from the ledger alone.

The ledger is the file that holds the state of a project, made from
the project's documents each time it is read; nobody writes it by hand
([The ledger, made from the records](../about/the-ledger.md)).

## When to use it

- You open a project and want to know what exists, at what version,
  and what to do next.
- You want to know what waits on you before you start work.
- You want to know whether the repository is behind its origin, or
  whether something waits on GitHub.

## The command

```
/forge <slug>
```

The slug is optional where the project is clear from the context.
For a reading of the ledger only, of one project or of all of them:

```
/ledger <slug>
```

## What happens

1. Claude makes the project's ledger with its script.
   You should now see the report begin from a fresh ledger.
2. Claude reports the project's kind and language, taken from the
   project file, and whether the project is under git, as the status
   script reports it. "Not under git" is stated as a fact, not as a
   defect. You should now see the kind, the language and the git line.
   A library is material, not a project waiting for a brief: its report
   stops after its sources, its research and the git line, with no chain
   and no target states.
3. Claude lists the artefacts of the chain with their version and
   status, and the briefs with their mining state. A layer the project
   does not have is not reported as missing. You should now see each
   artefact with its version and status.
4. Claude says which target states can be worked from here and, for
   those that cannot yet, what is missing. You should now see the
   workable states named.
5. Claude names the renders and the published files that are stale.
   What makes one stale is defined by `/render` and by the ledger
   ([Ledger](../reference/ledger.md)). You should now see the stale
   ones, or none.
6. Claude names the libraries the project needs and says whether each
   is cloned alongside. You should now see each library with its state.
7. Claude says what waits on the principal. Of the open threads, those
   something waits on and the high ones are named in words with the ID
   following in brackets as an address. The rest are a count by
   priority. The full list is the thread command's
   ([Set a matter aside as a thread](set-a-matter-aside.md)). Of
   whatever else waits, the few live matters are named in words and the
   rest are a count. You should now see sentences, not a table of IDs.
8. Claude recommends the natural next step, as a recommendation and
   never as a gate. Where more than one matter waits on you, it offers
   a walkthrough, that is, one item per message with a verdict line
   ([Walk through a list](walk-through-a-list.md)). You should now see
   one recommended step.
9. Claude ends with the state of the engine and of the project against
   the origin, as the status script prints it. The words are:
   - up to date
   - behind
   - ahead
   - diverged
   - no upstream
   - unreachable, with git's own reason
   - no origin

   Each state carries its one offer. For a repository that is behind,
   the offer is described in
   [Pull from the remote](pull-from-the-remote.md). You should now see
   one state line for the engine and one for the project.
10. From the same run of the status script, Claude relays what waits on
    GitHub outside git: the open pull requests, the open issues and the
    discussions nobody of the repository has answered, one line each.
    It also relays how what GitHub ran on the origin's head ended. Where
    the script could not read them, one line says so and why. You should
    now see those lines under the state line.

The offer is to look at a waiting item before anything is written into
the project. An issue, a discussion or a pull request is taken up
through `/github <number>`
([Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md)).
A failing run is taken up through a round that fixes it. The map runs
none of this. Why the map reads GitHub at all is explained in
[What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md).

For the forge's own project, the status script shows two repositories,
the engine and the project beside it. Why `forge` names both is
explained in [Projects and the engine](../about/projects-and-the-engine.md).

## What you have afterwards

- A current ledger of the project, written by the script (it is not
  kept in git).
- One report, read from that ledger. Nothing else is written into the
  project.
- With `/ledger`, the same report for one project or for every project.

## If something goes wrong

- The project is of the shape before the migration (it has no project
  file). The map says so and nothing more. The one remedy is
  [Migrate a project](migrate-a-project.md).
- The ledger script could not parse a document. The ledger's header
  carries a line `unparsed:` for it. Claude reads these lines aloud,
  and fixing them is the work of the light check (`/check light`), not
  of the report.
- The ledger has a Reports section. It stands only where the script
  found something the merged files cannot say: an ID defined twice, a
  closed thread touched by a later commit, or a thread cited with
  neither a thread file nor a closed record. Claude reads it aloud, and
  the light check fixes it.
- The origin could not be reached. The state line says "unreachable"
  with git's own reason. The script goes on to the next repository and
  ends green, because a state reported is no failure of the report.
- GitHub could not be read (no `gh`, an origin that is not GitHub, no
  login, no network). One line says so and the report goes on.

## A worked example

The command, for a project with the placeholder slug `my-project`:

```
/forge my-project
```

A map of a thought project might read as follows.

> `my-project` is a thought project in English, in a repository of its
> own. The brief is at version 1.0, fully mined. The intent is at 0.3,
> a draft. An assignment has not been started. You can work the
> intent and the assignment from here. One render is stale, and no
> published file is.
>
> The project needs one library, which is cloned alongside.
>
> Waiting on you: the thread about the naming of the first layer (ID),
> which is high, and the thread about the review round (ID), which
> something waits on. Three more open threads are low. Two other matters
> are live: the intent has an open question about scope, and a review
> finding is still unanswered.
>
> I recommend working the intent next, since the open question
> shapes the assignment. Several matters wait on you, so I can take
> them as a walkthrough.
>
> The project is behind its origin by two commits; I can pull. On
> GitHub one pull request and one issue are open, and the last run on
> the origin's head passed. I can look at either before anything is
> written.

## See also

- [The ledger, made from the records](../about/the-ledger.md): what the ledger is made from and why nobody writes it.
- [Set a matter aside as a thread](set-a-matter-aside.md): the full list of the open threads, and how a thread is born and taken up.
- [Pull from the remote](pull-from-the-remote.md): the offer the map makes when a repository is behind.
- [Take up what a visitor wrote on GitHub](take-up-what-a-visitor-wrote.md): `/github`, which takes up an issue, a discussion or a pull request the map lists.
- [What the forge reads on GitHub, and what it posts](../about/what-the-forge-reads-on-github.md): why the map says what waits on GitHub and how what it ran ended.
- [Migrate a project](migrate-a-project.md): what to do when the map says a project is of the old shape.
- [Walk through a list](walk-through-a-list.md): how the matters waiting on the principal are worked.
- [Projects and the engine](../about/projects-and-the-engine.md): why `forge` names the engine and the forge's own project beside it.
- [Ledger](../reference/ledger.md): the ledger's tables and state words.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
