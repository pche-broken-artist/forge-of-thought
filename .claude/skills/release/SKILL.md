---
description: Release one repository from main — its tests, its checks with walkthrough, the documentation, README and release notes, then /save with the release message and the tag of the version, and for the engine its release on GitHub; --auto asks at the start, stops once before the save and only at a serious thing besides; --major carries a major through its test and approval first
argument-hint: '[project-slug] [-m "message"] [--tag name] [--auto] [--major]'
---

Release one repository from `main` (POS.1100): the checks POS.1140
composes, settled by walkthrough (POS.0570), the documentation, the
README and the release notes regenerated from the settled sources
under the principal's eyes (POS.0810, POS.1000), and then `/save`
(`.claude/skills/save/SKILL.md`) with the release message and the
tag of the version, and for the engine its release on GitHub. The
repository is named by its slug, `forge`
meaning the whole, the engine and the forge's own project cloned
beside it, saved as two commits (POS.1980); without a slug, ask which
repository — a release is always one repository, never a sweep.

`--auto` runs the whole release through (POS.1100), and each step
below says what it does under it. What can be asked at the start is
asked there, before anything runs, in one message: whether the
documentation runs (step 4) and, where the intent's version is an
integer, that the release is a major (step 6). The model and the
size of every run of agents are said as information.

`--major` carries a major of the intent through what POS.0300 of the
forge intent asks of it (POS.1100, SOL.0530), for a project with an
intent. After steps 1 and 1a, and in place of steps 2 and 3:

- M1. Ask what the major closes, in the principal's words: the
  package the approval names. Nothing runs before the answer.
- M2. The parked items. Make the ledger (`python
  scripts/forge-ledger.py <slug>`) and read its section "Parked, with
  their decision". For each finding and challenge read the condition
  its decision names and propose whether it has come, marked as
  Claude's own reading, since no script can judge it (POS.1620); an
  item that waits for no event, the principal's reasons for one, is
  named by count. Those proposed as come are settled by walkthrough
  (CLAUDE.md, Working methods): settled, parked again by a new
  decision, or left; the verdicts are carried to the write of M4.
- M3. The test of a major, launched at once and awaited together, the
  model and the size said as information: through the `/check`
  procedure (`.claude/skills/check/SKILL.md`) `engine`, `light`,
  `project`, `single-source-of-truth` and `boundary`, each on what its
  definition takes, for the engine as step 2 places them; through the
  `/critique` procedure (`.claude/skills/critique/SKILL.md`) the
  lenses `clarity` and `essence`; through the `/challenge` procedure
  (`.claude/skills/challenge/SKILL.md`) the persona `cto`. The
  principal's word for the runs is the flag.
- M4. One walkthrough over all the findings and challenges, the
  heaviest first, and one write of the round on the principal's word
  (CLAUDE.md, prime directive 9): the fixes, the verdicts of M2 and
  the approval, through the intent's definition
  (`.claude/skills/forge/states/intent.md`) and
  `scripts/forge-record.py`: the intent at the next integer with
  `status: approved`, its paragraph saying what the major closes, what
  it passed and what is carried on unsettled, and the record of kind
  `approved`. The paragraph is shown before the write.

Then the release goes on at step 4. With `--auto` beside it, steps M1
to M4 stop as written and `--auto` holds from step 4 on.

1. Determine the state from `python scripts/forge-status.py --remote`
   (the forge reads state by its script). A
   release runs on `main` only: on any other branch, stop and report the
   branch the repository is on and how to get back
   (`python scripts/forge-branch.py <slug> main`, after saving). A
   repository behind or diverged from its origin is refused with the
   offer of `/pull` (CLAUDE.md, Persistence): the renders a release
   makes are taken as `ours` at a merge, and that turns round in the
   rebase of the save (POS.1710, SOL.0530). A repository whose origin
   could not be reached (`unreachable`) is refused as well, with that
   state's offer (POS.1490): a release cannot finish without the origin.
   The same run says how what GitHub ran on the origin's head ended
   (the `ci:` line, POS.2070): a failing head stops the release, said
   as the script printed it, and the release goes on only on the
   principal's word; a running one is waited for (`python
   scripts/forge-ci.py <slug> --wait`). `--auto` stops at a failing
   head as at any serious thing.
   Merging a branch into `main`
   is git's business, by hand or by merge request, never this command's
   (POS.1110). `--auto` stops here as any release does.
1a. The engine's tests through `/test` (`.claude/skills/test/SKILL.md`),
   when the repository released is the engine (`forge`), before any
   check or agent runs, so that a script that broke stops the
   release before it costs anything
   (projects/forge/00-brief-tests.md). A red test stops the release:
   the failures reported as `/test` reports them, back to the fix,
   the release does not run (POS.1750). Where pytest is not
   installed, say that the tests did not run and go on only on the
   principal's word. A project's release runs no tests: the tests are
   the engine's. `--auto` stops at a red test and at a missing pytest
   alike, since each is the principal's to decide.
2. Run the checks over the sources through the `/check` procedure
   (`.claude/skills/check/SKILL.md`) and report the result to the
   principal — always, even when clean. A project: `light` and `project`
   on it. The engine: `engine` on the engine root, and `light` and
   `project` on `projects/forge`, the forge's own project. Launched at
   once, awaited together. Clean: state that the checks passed.
   Findings: settle them by walkthrough (CLAUDE.md, Working methods); a
   finding may be parked, as the `/check` procedure says, and the
   release proceeds. Never fix silently; a finding the principal has not
   settled when he orders the release to go on is parked by that word,
   said aloud, since the check is advisory (POS.0430). The check runs
   before the renders so that a fix of the walkthrough — an intent bump,
   a changed convention — is already in the inputs the renders derive
   from (POS.0570). With `--auto`, a finding whose fix lies in the
   operating layer or in bookkeeping and changes no position and no
   rule's meaning is fixed and recorded by Claude without a walkthrough,
   as an immediate fix is today, and listed in the one proposition
   before the save (step 6); a finding of severity high, one whose fix
   would change a position or a rule's meaning, or one the report calls
   a decision, stops the release and is put to the principal. Nothing is
   parked on his behalf.
3. Offer `/critique essence` once, in one sentence: the lens that
   guards what a release publishes, the drift of the chain
   (POS.0400). On the principal's word run it through its own
   definition (`.claude/skills/critique/SKILL.md`) and settle its
   findings by walkthrough before going on; on his no, or silence,
   run nothing — no reviewer ever runs at a release on Claude's own
   judgement. With `--auto` the lens is neither offered nor run.
4. Report the age of the documentation: the `version` in the
   front-matter of the repository's `docs/README.md` against the
   intent's version (a repository without `docs/` has none, and that
   is no finding), and offer `/document` in one sentence. On the
   principal's word run it through its own definition
   (`.claude/skills/document/SKILL.md`) before the renders, so that
   the release carries current pages and the README reads the
   current index; on his no, or silence, run nothing. A release by
   hand never regenerates the documentation on its own (POS.1450);
   with `--auto` the release asks at its start, before anything runs,
   whether the documentation runs, the default yes, and on yes runs it as a
   part of the release, the models and the number of pages said
   before the writers are launched.
5. Only once the findings are settled and the documentation stands,
   regenerate the repository's README and release notes from their
   recipes — unconditionally, no staleness test, always through the
   `/render` procedure (`.claude/skills/render/SKILL.md`), never through
   an ad-hoc subagent prompt (POS.1070). The release notes are rendered
   first and the README after them, each through the `/render`
   procedure: the README's recipe reads `RELEASE-NOTES.md`, and a
   render launched beside the one it reads derives from the previous
   edition.
   Report the steps, including a short summary of what materially
   changed in the regenerated files (POS.0810, POS.1000): the principal
   rules on the delta before the commit. A render made from the settled
   sources is current by construction; its verification is `/render`
   step 6 (the file, its provenance), not a check. Which renders a
   repository has is its layout's:
   `.claude/reference/repository-layout.md` for the engine,
   `.claude/reference/project-layout.md` for a project. A project
   whose recipe is missing is reported (a `/check` finding) and released
   without the render. Other renders are never regenerated here; their
   staleness is the principal's business, shown by the `/forge` map
   (POS.0570). Then the state render: `python scripts/forge-ledger.py
   <slug> --out projects/<slug>/renders/state.md` (for the engine the
   slug is `forge`, the file in the project's repository), the
   ledger as a tracked render, made only on main, so that the state is
   on the remote where it is wanted (POS.1650); the Renders table does
   not list it, it being the ledger itself. With `--auto` the delta of
   the regenerated files is not ruled on here but carried into the one
   proposition before the save (step 6); the one stop here is a hit of
   the scan (`/render` step 6) that the released version did not already
   carry. A hit the released version carried stands as before. What the
   released version carried is read by `python scripts/docs-check.py
   --file <render> --since <ref>`, the ref the tag of the last release,
   or, where that tag is missing from the clone, the commit of the last
   release by its subject (`git log --grep="^release " -1`).
6. Then run `/save --quick` for this repository through its own
   definition (`.claude/skills/save/SKILL.md`): without the `light`
   check, which step 2 ran already and which nothing made since reads,
   with two things decided here: the commit message, in the shape of
   `/save` step 2, its subject `release <intent version>: <what the
   release brings>` and its body the rounds since the last release,
   from the records of the intent's history since the last release,
   and the rows of its archive where the span reaches before the log,
   the primary record (POS.0310), unless `-m` was supplied; for a
   library, whose history is git, the version is omitted and the
   subject says what changed — and the tag `v<intent version>`, at
   every release and a major alike, which is told by its zero after the
   dot (`v8.0`); a library, without a version, has none (a rule of the
   procedure, not a gate in the script). Before the release of a major
   of the forge intent, name what POS.0300 of that intent asks a major
   to pass — a reminder on the principal's word, never a gate. Any other
   tag is his request, as `/save` has it. Where the engine is released,
   the same proposition carries the summary of the release on GitHub
   (step 7), drafted by Claude in a few sentences of plain speech for
   the people who use the forge: what the release brings them and what
   they have to do, if anything. With `--auto` the release stops here
   once: one proposition carrying what it fixed on its own (step 2), one
   line each, what materially changed in the regenerated files (step 5),
   the drafted message, the tag and the summary; the push and all after
   it on the principal's word (POS.1100, CHL.0700).
7. Where the engine is released, its release on GitHub, a matter of the
   forge's development (`.claude/reference/development.md`): once the
   save has pushed and the run GitHub started on the pushed commit has
   passed (`python scripts/forge-ci.py forge --wait`), the summary is
   written to `tmp/release-summary-<version>.md` and `python
   scripts/forge-github.py release v<version> -F
   tmp/release-summary-<version>.md --announce` makes the release, its
   body the summary and the sections of `RELEASE-NOTES.md` since the
   last release, and its announcement in the Discussions; the two
   addresses it prints are reported. A failed run on GitHub stops the
   release before this step and is said as the script printed it; the
   release on GitHub is made on the principal's word once the run is
   mended. A project's release has no release on GitHub.
