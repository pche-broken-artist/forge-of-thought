---
generated: 2026-12-06
version: 7.33
made: mirrored
inputs-hash: f6dfbddbf98c99b4
inputs:
  - .claude/skills/test/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/save/SKILL.md
  - pytest.ini
  - .github/workflows/tests.yml
---

# Run the tests

`/test` runs the tests of the engine, the part of the forge that holds
its scripts and definitions (see the [Glossary](../reference/glossary.md)
for the terms of the forge). This page is for an extender who has
changed a script and for a user who wants to know that the engine
still works. What the tests cover is explained in
[The tests](../about/the-tests.md).

## When to use it

- After you change a script, to see that it and its test still agree.
- Before you hand a change on, to see the whole suite pass.
- When you want to try one part of the suite: one file, or the tests
  whose name carries a word.

The tests belong to the engine and stand beside the scripts they
test. A project has none, so the command takes no project slug.

## The command

```
/test [pytest arguments]
```

Claude runs `python -m pytest -q` from the engine root, over `tests/`.
Whatever you give is passed to pytest as it stands:

- `/test` runs the whole suite.
- `/test -k conflict` runs the tests whose name carries the word
  "conflict".
- `/test tests/test_git_scripts.py` runs one file.
- `/test -x` stops at the first red test.

## What happens

1. Claude runs pytest from the engine root. The tests work on copies
   of the fixture `tests/fixture` in a temporary directory and on no
   repository of the forge. You should now see that nothing of the
   engine or of a project has changed.
2. Claude reports the sum as pytest prints it. You should now see a
   line of the shape "N passed in M s".
3. If a test is red, Claude reports it word for word as pytest printed
   it, the failing assertion included. You should now see the test
   name and the assertion that failed.

## What you have afterwards

The sum, and for a red test pytest's own report. Nothing is fixed on
this command's word: the fix is a round of its own, in which the script
is changed together with its test (see [Add a script](../extend/add-a-script.md)).

## If something goes wrong

- pytest is not installed. The message is `No module named pytest`.
  Claude says that the tests did not run. The one thing a contributor
  installs beyond `python` is pytest:

  ```
  python -m pip install pytest
  ```

## Where else the tests run

- In CI, at every push and pull request, on Linux and Windows, with
  Python 3.8 and the newest Python.
- In a release of the engine. The release runs the tests before
  anything else, and a red test stops it (see
  [Release a version](release-a-version.md)). A project's release runs
  none.
- Never in a save (see [Save your work](save-your-work.md)).

## A worked example

You have changed a script and run the whole suite:

```
/test
```

Claude reports the sum, with placeholder numbers:

```
N passed in M s
```

Now a run with one red test. The shape pytest prints is this, with
placeholder names:

```
FAILED tests/test_<file>.py::test_<name> - assert <got> == <expected>
1 failed, N passed in M s
```

Claude gives the failure as pytest printed it, with the assertion, and
stops there. You change the script and its test in a round of their own,
then run `/test` again.

## See also

- [The tests](../about/the-tests.md): what is tested, what the fixture is and why the tests are in proportion.
- [Release a version](release-a-version.md): the release that runs the tests first.
- [Save your work](save-your-work.md): the save, which never runs them.
- [Add a script](../extend/add-a-script.md): changing a script with its test.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.33 from the files the front-matter names; never edited by hand.
