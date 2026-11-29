---
generated: 2026-11-29
version: 7.26
made: mirrored
inputs-hash: 3ca23924cd1ade4e
inputs:
  - .claude/skills/test/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/save/SKILL.md
  - pytest.ini
  - .github/workflows/tests.yml
---

# Run the tests

`/test` runs the engine's own tests and shows you the result as pytest
prints it. This page is for an extender who has changed a script and
for any user who wants to know whether the engine still works on their
machine. For what the tests cover and why they are in proportion, see
[The tests](../about/the-tests.md).

## When to use it

- After you change a script, to see that nothing else broke.
- Before you hand a change on, to see the whole suite green.
- When a release stopped on a red test and you want to run that test
  again.

The tests belong to the engine and stand beside the scripts they
test, in `tests/`. A project has no tests, so the command takes no
slug.

## The command

```
/test
```

Whatever you add is passed to pytest as it stands:

```
/test -k conflict
/test tests/test_git_scripts.py
/test -x
```

- `/test` runs the whole suite.
- `/test -k conflict` runs the tests whose name carries the word
  "conflict".
- `/test tests/test_git_scripts.py` runs one file.
- `/test -x` stops at the first red test.

## What happens

1. Claude runs `python -m pytest -q` from the engine root, over
   `tests/`, with your arguments added.

   You should now see pytest's progress and its closing line.

2. The tests run on copies of the fixture `tests/fixture` in a
   temporary directory. They touch no repository of the forge, so
   nothing of the engine or of a project changes.

   You should now see no changed file in the engine or in any project.

3. Claude reports the sum as pytest prints it, a line of the shape
   `N passed in M s`.

   You should now see that line, with the real numbers.

## What you have afterwards

You have the verdict on the suite and nothing else. A red test is
reported word for word as pytest printed it, the failing assertion
included. Nothing is fixed on the word of this command. The fix is a
round of its own, in which the script is changed together with its
test. If you want the fix, ask for that round.

## If something goes wrong

- pytest is not installed. The message is `No module named pytest`.
  Claude says that the tests did not run. The one thing a contributor
  installs beyond `python` is pytest:

  ```
  python -m pip install pytest
  ```

  Then run `/test` again.

- A test is red. The output is pytest's own. Read the failing
  assertion, then change the script and its test in a round of their
  own, and run `/test` again.

## Where else the tests run

- The same suite runs in continuous integration at every push and
  every pull request, on Linux and Windows, with Python 3.8 and the
  newest Python.
- A release of the engine runs the tests before anything else, before
  any check or agent, so that a broken script stops the release before
  it costs anything. A red test stops the release. Where pytest is not
  installed, the release goes on only on the principal's word (the
  principal is the person whose thinking is forged). See
  [Release a version](release-a-version.md).
- A save never runs the tests. See
  [Save your work](save-your-work.md).

## A worked example

One run of the whole suite that ends green:

```
/test
```

```
........................................                 [100%]
N passed in M s
```

One run with a red test. The shape is pytest's; the names here are
placeholders:

```
/test -x
```

```
.....F
================================ FAILURES ================================
__________________________ test_some_behaviour ___________________________

    def test_some_behaviour(...):
>       assert result == expected
E       assert 'got' == 'expected'

tests/test_some_script.py:NN: AssertionError
=========================== short test summary info ======================
FAILED tests/test_some_script.py::test_some_behaviour - AssertionError
1 failed, 5 passed in M s
```

Claude gives you this text as it stands and changes nothing. To change
a script together with its test, see [Add a script](../extend/add-a-script.md).
For any term of the forge on this page, see the
[Glossary](../reference/glossary.md).

## See also

- [The tests](../about/the-tests.md): what is tested, what the fixture is and why the tests are in proportion.
- [Release a version](release-a-version.md): the release that runs the tests first.
- [Save your work](save-your-work.md): the save, which never runs them.
- [Add a script](../extend/add-a-script.md): changing a script with its test.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-11-29 for version 7.26 from the files the front-matter names; never edited by hand.
