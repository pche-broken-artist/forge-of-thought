---
generated: 2026-12-04
version: 7.30
made: mirrored
inputs-hash: 3f3470d593b855ee
inputs:
  - .claude/skills/test/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/save/SKILL.md
  - pytest.ini
  - .github/workflows/tests.yml
---

# Run the tests

`/test` is the command that runs the engine's tests and tells you how they ended. This page is for the extender who has changed a script and for the user who wants to know the engine still works. Terms of the forge are in the [Glossary](../reference/glossary.md).

## When to use it

- You have changed a script of the engine and want to know whether it still behaves.
- You want to see the engine's tests for yourself before a release.
- You want to run one file or one group of tests, not the whole suite.

The tests belong to the engine and stand beside the scripts they test, in `tests/`. A project has none, so the command takes no project slug. What the tests cover is explained in [The tests](../about/the-tests.md).

## The command

```
/test
```

Whatever you add is passed to pytest as it stands. Claude runs `python -m pytest -q` from the engine root with your arguments after it.

- `/test` runs the whole suite.
- `/test -k conflict` runs the tests whose name carries the word `conflict`.
- `/test tests/test_git_scripts.py` runs one file.
- `/test -x` stops at the first red test.

## What happens

1. Claude runs pytest over `tests/` from the engine root. The configuration is `pytest.ini`: it names `tests` as the place to look and puts `scripts/` on the import path.
   You should now see pytest's output scroll back in the conversation.
2. The tests work on copies of the fixture `tests/fixture`, a small sample project kept for this purpose, in a temporary directory. They touch no repository of the forge.
   You should now see no change in the engine or in any project.
3. Claude reports the sum as pytest prints it, a line of the shape `N passed in M s`.
   You should now see that line, and no red test above it.
4. If a test is red, Claude reports it word for word as pytest printed it, the failing assertion included.
   You should now see the name of the failing test and the assertion that did not hold.

## What you have afterwards

You have the sum, and for every red test pytest's own account of it. Nothing is fixed on the command's word, and nothing is written. The fix is a round of its own: the script is changed together with its test. How a script is changed is described in [Add a script](../extend/add-a-script.md).

## If something goes wrong

- pytest is not installed and the output says `No module named pytest`. Claude says that the tests did not run. The one thing a contributor installs beyond `python` is pytest:

```
python -m pip install pytest
```

- A test is red. This is not a fault of the command: read the assertion, change the script with its test, and run `/test` again.

## Where else the tests run

- The same suite runs in continuous integration at every push and every pull request, on Linux and on Windows, with Python 3.8 and with the newest Python.
- A release of the engine runs the tests before anything else, and a red test stops it. See [Release a version](release-a-version.md).
- A save never runs them. See [Save your work](save-your-work.md).

## A worked example

A whole run, with placeholder numbers:

```
/test
...
N passed in M s
```

A run with one red test has the shape pytest prints, here with placeholder names:

```
FAILED tests/test_<file>.py::test_<name> - assert <actual> == <expected>
1 failed, N passed in M s
```

Above the `FAILED` line pytest prints the test's body and the assertion with the values it compared. Claude passes all of it on unchanged.

## See also

- [The tests](../about/the-tests.md): what is tested, what the fixture is and why the tests are in proportion.
- [Release a version](release-a-version.md): the release that runs the tests first.
- [Save your work](save-your-work.md): the save, which never runs them.
- [Add a script](../extend/add-a-script.md): changing a script with its test.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-04 for version 7.30 from the files the front-matter names; never edited by hand.
