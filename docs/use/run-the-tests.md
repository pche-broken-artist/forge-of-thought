---
generated: 2026-12-06
version: 7.34
made: mirrored
inputs-hash: 8c27fabcc08f3f52
inputs:
  - .claude/skills/test/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/save/SKILL.md
  - pytest.ini
  - .github/workflows/tests.yml
---

# Run the tests

`/test` runs the engine's tests and reports the result. This page is for
the extender who has changed a script and for the user who wants to know
that the engine still works. The tests are the engine's own, kept in
`tests/` beside the scripts they test (see [The tests](../about/the-tests.md)
for what is tested and why); a project has none, so the command takes no
slug. Terms of the forge are explained in the [Glossary](../reference/glossary.md).

## When to use it

- After you have changed a script or its test, to see that both still agree.
- Before you hand a change on, to see the sum for yourself.
- When a release stopped on a red test and you want to run it again after
  the fix.

## The command

```
/test [pytest arguments]
```

Claude runs `python -m pytest -q` from the engine root, over `tests/`, and
passes whatever you give to pytest as it stands.

| You type | What runs |
| --- | --- |
| `/test` | the whole suite |
| `/test -k conflict` | the tests whose name carries the word `conflict` |
| `/test tests/test_git_scripts.py` | that one file |
| `/test -x` | the suite, stopping at the first red test |

## What happens

1. Claude runs pytest from the engine root. The tests run on copies of the
   fixture `tests/fixture` in a temporary directory and on no repository of
   the forge, so nothing of the engine or of a project changes.
   You should now see pytest's output scroll past, without any file of the
   engine changed.
2. Claude reports the sum as pytest prints it, a line of the shape
   "N passed in M s".
   You should now see that line, with the numbers of your run.
3. If a test is red, Claude reports it word for word as pytest printed it,
   the failing assertion included. It fixes nothing on this command's word.
   You should now see the red test and its assertion, unchanged.

## What you have afterwards

The sum, or the red tests as pytest printed them. Nothing is written and
nothing is fixed. A fix is a round of its own: the script is changed
together with its test (see [Add a script](../extend/add-a-script.md)).

## If something goes wrong

- pytest is not installed. The output says `No module named pytest`, and
  Claude says that the tests did not run. Install the one thing a
  contributor needs beyond `python`:

  ```
  python -m pip install pytest
  ```

  Then run `/test` again.
- A test is red. This is the result, not a failure of the command: read the
  assertion, then change the script with its test in a round of its own.

## Where else the tests run

- The same suite runs in continuous integration at every push and pull
  request, on Linux and Windows, with Python 3.8 and the newest Python.
- A release of the engine runs the tests before anything else, and a red
  test stops it. Where pytest is missing, the release goes on only on the
  principal's word (the principal is whoever's thinking is being forged).
  See [Release a version](release-a-version.md).
- A save never runs them. See [Save your work](save-your-work.md).

## A worked example

```
/test -x
```

All green, the sum has the shape:

```
N passed in M s
```

One red test shows as pytest prints it, here with placeholder names:

```
FAILED tests/test_example.py::test_something - assert 1 == 2
1 failed, N passed in M s
```

Claude reports this as it stands and stops there. You then fix the script
with its test, and run `/test` again.

## See also

- [The tests](../about/the-tests.md): what is tested, what the fixture is and why the tests are in proportion.
- [Release a version](release-a-version.md): the release that runs the tests first.
- [Save your work](save-your-work.md): the save, which never runs them.
- [Add a script](../extend/add-a-script.md): changing a script with its test.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-06 for version 7.34 from the files the front-matter names; never edited by hand.
