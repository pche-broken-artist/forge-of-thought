---
generated: 2026-12-12
version: 7.41
made: mirrored
inputs-hash: 8097998ec17d42b3
inputs:
  - .claude/skills/test/SKILL.md
  - .claude/skills/release/SKILL.md
  - .claude/skills/save/SKILL.md
  - pytest.ini
  - .github/workflows/tests.yml
---

# Run the tests

The command `/test` runs the engine's tests and gives you the result as pytest prints it. This page is for an extender who has changed a script and for a user who wants to know that the engine still works.

## When to use it

- You changed a script of the engine and want to know whether it still passes.
- You want to run one part of the suite, a file or the tests that carry a word in their name.
- You want to see a red test as pytest prints it, before you decide on the fix.

The tests belong to the engine and stand beside the scripts they test. A project has none, so the command takes no project slug.

## The command

```
/test
```

Whatever you give after `/test` goes to pytest as it stands. The command runs `python -m pytest -q` from the engine root, over the folder `tests/`.

| You type | What runs |
|---|---|
| `/test` | the whole suite |
| `/test -k conflict` | the tests whose name carries the word "conflict" |
| `/test tests/test_git_scripts.py` | one file |
| `/test -x` | the suite, stopping at the first red test |

## What happens

1. Claude runs pytest from the engine root with your arguments.
   You should now see pytest at work, with no question put to you.
2. The tests run on copies of the fixture, a small sample project kept in `tests/fixture`, made in a temporary directory. They run on no repository of the forge, so nothing of the engine or of a project changes.
   You should now see the run end without any file of yours touched.
3. Claude reports the sum as pytest prints it.
   You should now see a line of the shape `N passed in M s`.
4. If a test is red, Claude reports it word for word as pytest printed it, the failing assertion included.
   You should now see the failure exactly as pytest shows it, with nothing summarised and nothing fixed.

## What you have afterwards

You have the sum or the red tests, and nothing else. The command fixes nothing on its own word: the fix is a round of its own, with the script changed together with its test (see [Add a script](../extend/add-a-script.md)).

## If something goes wrong

- **`No module named pytest`.** The tests did not run, and Claude says so. A contributor needs one thing beyond `python`: install it with `python -m pip install pytest`, then run `/test` again.
- **A red test.** It is reported as pytest printed it. Read the assertion, then change the script and its test in a round of their own.

## Where else the tests run

- The same suite runs in continuous integration at every push and every pull request, on Linux and on Windows, with Python 3.8 and with the newest Python.
- A release of the engine runs the tests before anything else, and a red test stops the release. See [Release a version](release-a-version.md).
- A save never runs them. See [Save your work](save-your-work.md).

What is tested, what the fixture is and why the tests are in proportion is explained in [The tests](../about/the-tests.md).

## A worked example

One run of the whole suite that ends green:

```
/test
```

```
N passed in M s
```

One run with a red test. The shape is the one pytest prints, with placeholder names:

```
/test -k example
```

```
FAILED tests/test_example.py::test_example_case - assert 1 == 2
1 failed, N passed in M s
```

Claude gives the failure with its full pytest output and stops there. The fix comes in a round of its own.

## See also

- [The tests](../about/the-tests.md): what is tested, what the fixture is and why the tests are in proportion.
- [Release a version](release-a-version.md): the release that runs the tests first.
- [Save your work](save-your-work.md): the save, which never runs them.
- [Add a script](../extend/add-a-script.md): changing a script with its test.
- [Glossary](../reference/glossary.md): every term of the forge in one line.

Generated on 2026-12-12 for version 7.41 from the files the front-matter names; never edited by hand.
