"""
forge-github with GitHub stood in for: the one request the script
makes through gh (forge_repos.gh_graphql) is replaced by a function of
the test, so no test touches the network or needs gh. What is tested
is what the header promises: the shape of what is read, every page of
the comments, a refusal instead of a cut text, a file never
overwritten, and one comment posted, or none on a dry run. The
refusal on an origin that is not GitHub is run as the forge runs the
script, on the fixture's throwaway repository. A release is tested
the same way: the two requests through gh (forge_repos.gh_rest,
gh_rest_send) and the three readings of git are functions of the
test, the release notes a file in a temporary directory; what the
log and the origin's tags give is read once on the fixture's
repository. The joining of lines is tested on texts.
"""
import datetime
import json

import pytest

from conftest import git

TODAY = datetime.date.today().isoformat()
ACME = ("acme", "widgets", "https://github.com/acme/widgets.git")


def found(item):
    return {"data": {"viewer": {"login": "owner"}, "repository": {"item": item}}}, None


def not_found(kind):
    said = f"gh: Could not resolve to {kind} with the number of 7."
    return ({"data": {"viewer": {"login": "owner"}, "repository": {"item": None}},
             "errors": [{"type": "NOT_FOUND", "path": ["repository", "item"], "message": said[4:]}]},
            said)


def comment(body, login="owner", at="2026-11-26T09:05:00Z", replies=None, total=None):
    node = {"body": body, "createdAt": at, "author": {"login": login} if login else None}
    if replies is not None:
        node["replies"] = {"totalCount": len(replies) if total is None else total, "nodes": replies}
    return node


def discussion(comments, more=None, **over):
    item = {"id": "D_19", "number": 19, "title": "A way to see the whole list",
            "url": "https://github.com/acme/widgets/discussions/19",
            "body": "First line.\r\n\r\nSecond line.\r\n", "createdAt": "2026-11-25T14:15:22Z",
            "closed": False, "stateReason": None, "author": {"login": "visitor"},
            "category": {"name": "Ideas"},
            "comments": {"pageInfo": {"hasNextPage": bool(more), "endCursor": more}, "nodes": comments}}
    item.update(over)
    return item


def issue(comments):
    return {"id": "I_14", "number": 14, "title": "The origin cannot be reached",
            "url": "https://github.com/acme/widgets/issues/14", "body": "It fails.",
            "createdAt": "2026-11-16T08:00:00Z", "closed": True, "stateReason": "NOT_PLANNED",
            "author": {"login": "visitor"},
            "comments": {"pageInfo": {"hasNextPage": False, "endCursor": None}, "nodes": comments}}


class GitHub:
    """What stands in for gh: `answers` maps a word of the request,
    `discussion`, `issue` or `mutation`, to the answer, or to a list of
    answers given one per call; every call is kept."""

    def __init__(self, **answers):
        self.answers = answers
        self.calls = []

    def __call__(self, query, variables, cwd):
        if "mutation" in query:
            word = "mutation"
        else:
            word = "discussion" if "item: discussion(" in query else "issue"
        self.calls.append((word, dict(variables)))
        answer = self.answers[word]
        return answer.pop(0) if isinstance(answer, list) else answer

    def words(self):
        return [word for word, _ in self.calls]


@pytest.fixture
def script(load_script, monkeypatch):
    """The script as a module, its repository said to be acme/widgets;
    `script.github(...)` puts a GitHub of the test in place of gh."""
    module = load_script("forge-github")
    monkeypatch.setattr(module.fr, "github_origin", lambda path: ACME)

    def github(**answers):
        fake = GitHub(**answers)
        monkeypatch.setattr(module.fr, "gh_graphql", fake)
        return fake

    module.github = github
    return module


def test_a_discussion_is_read_in_the_shape_of_the_bundle(script, capsys):
    script.github(discussion=found(discussion(
        [comment("An answer.", replies=[comment("Thanks.", login=None, at="2026-11-26T10:00:59Z")])],
        closed=True, stateReason="RESOLVED")))
    assert script.main(["read", "19"]) == 0
    two = "  "                                    # the Markdown line break of the bundle's header
    assert capsys.readouterr().out == "\n".join([
        "# GitHub discussion #19: A way to see the whole list",
        "",
        "Source: https://github.com/acme/widgets/discussions/19" + two,
        "Author: visitor" + two,
        "Opened: 2026-11-25" + two,
        "Category: Ideas" + two,
        f"State at download: closed as resolved, 1 comment and 1 reply, downloaded {TODAY}",
        "",
        "First line.",
        "",
        "Second line.",
        "",
        "---",
        "",
        "## Comment by owner, 2026-11-26 09:05 UTC",
        "",
        "An answer.",
        "",
        "### Reply by ghost, 2026-11-26 10:00 UTC",
        "",
        "Thanks.",
        "",
    ])


def test_an_issue_is_found_after_the_discussion_and_has_no_category(script, capsys):
    gh = script.github(discussion=not_found("a Discussion"), issue=found(issue([])))
    assert script.main(["read", "14"]) == 0
    out = capsys.readouterr().out
    assert gh.words() == ["discussion", "issue"]
    assert out.startswith("# GitHub issue #14: The origin cannot be reached\n")
    assert "Category:" not in out
    assert f"State at download: closed as not planned, 0 comments, downloaded {TODAY}" in out


def test_every_page_of_the_comments_is_read(script, capsys):
    gh = script.github(discussion=[found(discussion([comment("one")], more="cursor-1")),
                                   found(discussion([comment("two")]))])
    assert script.main(["read", "19"]) == 0
    out = capsys.readouterr().out
    assert [v.get("after") for _, v in gh.calls] == [None, "cursor-1"]
    assert out.index("\none\n") < out.index("\ntwo\n")
    assert "2 comments, downloaded" in out


def test_replies_that_would_be_cut_refuse_and_nothing_is_written(script, tmp_path, capsys):
    script.github(discussion=found(discussion([comment("one", replies=[comment("a reply")], total=2)])))
    target = tmp_path / "discussion-19.md"
    assert script.main(["read", "19", "-o", str(target)]) == 1
    assert "would be cut" in capsys.readouterr().out
    assert not target.exists()


def test_read_writes_a_new_file_and_never_over_one_that_exists(script, tmp_path, capsys):
    gh = script.github(discussion=found(discussion([])))
    target = tmp_path / "discussion-19.md"
    assert script.main(["read", "19", "-o", str(target)]) == 0
    written = target.read_bytes()
    assert written.startswith(b"# GitHub discussion #19: ") and b"\r" not in written
    assert script.main(["read", "19", "-o", str(target)]) == 1
    assert "nothing is overwritten" in capsys.readouterr().out
    assert target.read_bytes() == written
    assert len(gh.calls) == 1                     # the second run asked GitHub nothing


def test_a_number_that_is_neither_is_refused(script, capsys):
    script.github(discussion=not_found("a Discussion"), issue=not_found("an Issue"))
    assert script.main(["read", "7"]) == 1
    assert "neither an issue nor a discussion of acme/widgets" in capsys.readouterr().out


def test_what_gh_could_not_do_is_said_in_its_words(script, capsys):
    script.github(discussion=(None, "gh: To get started with GitHub CLI, please run:  gh auth login"))
    assert script.main(["read", "19"]) == 1
    assert "gh auth login" in capsys.readouterr().out


def test_a_dry_run_posts_nothing(script, tmp_path, capsys):
    gh = script.github(discussion=found(discussion([])))
    text = tmp_path / "reply.md"
    text.write_text("Thank you.\n\nWe opened a thread.\n", encoding="utf-8")
    assert script.main(["reply", "19", "-F", str(text), "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert gh.words() == ["discussion"]           # looked up, never posted
    assert 'would post to discussion #19 of acme/widgets, "A way to see the whole list", as owner' in out
    assert out.rstrip().endswith("Thank you.\n\nWe opened a thread.")


@pytest.mark.parametrize("kind", ["discussion", "issue"])
def test_a_reply_is_one_comment_with_the_text_of_the_file(script, tmp_path, capsys, kind):
    url = "https://github.com/acme/widgets/x#comment-1"
    if kind == "discussion":
        posted = {"data": {"addDiscussionComment": {"comment": {"url": url}}}}
        gh = script.github(discussion=found(discussion([])), mutation=(posted, None))
        number, node = "19", "D_19"
    else:
        posted = {"data": {"addComment": {"commentEdge": {"node": {"url": url}}}}}
        gh = script.github(discussion=not_found("a Discussion"), issue=found(issue([])),
                           mutation=(posted, None))
        number, node = "14", "I_14"
    text = tmp_path / "reply.md"
    text.write_bytes("﻿Thank you.\r\nIt is fixed.\r\n".encode("utf-8"))
    assert script.main(["reply", number, "-F", str(text)]) == 0
    assert gh.words().count("mutation") == 1
    # one paragraph wrapped over two lines goes out as one line
    assert gh.calls[-1] == ("mutation", {"id": node, "body": "Thank you. It is fixed."})
    assert capsys.readouterr().out.rstrip().endswith(url)


def test_a_reply_that_did_not_land_is_said_as_not_posted(script, tmp_path, capsys):
    script.github(discussion=found(discussion([])), mutation=(None, "gh: HTTP 502"))
    text = tmp_path / "reply.md"
    text.write_text("Thank you.", encoding="utf-8")
    assert script.main(["reply", "19", "-F", str(text)]) == 1
    assert "the reply was not posted: gh: HTTP 502" in capsys.readouterr().out


def test_an_empty_or_a_missing_file_is_refused_before_github_is_asked(script, tmp_path, capsys):
    gh = script.github()
    empty = tmp_path / "empty.md"
    empty.write_text(" \n\n", encoding="utf-8")
    assert script.main(["reply", "19", "-F", str(empty)]) == 1
    assert script.main(["reply", "19", "-F", str(tmp_path / "none.md")]) == 1
    out = capsys.readouterr().out
    assert "is empty: nothing to post" in out and "no file" in out
    assert gh.calls == []


def test_an_origin_that_is_not_github_is_refused(repo, git_env, run_script):
    # The fixture's origin is a local bare repository: refused before gh
    # is looked for, so the same on a machine with gh and without one.
    r = run_script("forge-github", "read", "1", "--project", repo, env=git_env)
    assert r.returncode == 1
    assert "is not on GitHub" in r.stdout


def test_the_address_of_github_is_read_from_the_origin(repo, git_env, monkeypatch):
    import forge_repos as fr
    for name, value in git_env.items():
        monkeypatch.setenv(name, value)
    assert fr.github_origin(repo)[:2] == (None, None)
    for address in ("https://github.com/acme/widgets.git", "git@github.com:acme/widgets.git",
                    "https://github.com/acme/widgets"):
        git(["remote", "set-url", "origin", address], repo, git_env)
        assert fr.github_origin(repo) == ("acme", "widgets", address)


# --- the joining of lines -------------------------------------------------

def test_the_lines_of_a_paragraph_and_of_a_list_item_are_joined(script):
    text = "\n".join([
        "A paragraph wrapped",
        "over three",
        "lines.",
        "",
        "- an item that runs",
        "  over two lines",
        "- a second item",
        "  1. a numbered one inside,",
        "     wrapped too",
        "",
        "  a paragraph of the list,",
        "  wrapped",
        "",
        "> a quoted thought",
        "> that goes on",
        "and ends lazily",
    ])
    assert script.joined(text) == "\n".join([
        "A paragraph wrapped over three lines.",
        "",
        "- an item that runs over two lines",
        "- a second item",
        "  1. a numbered one inside, wrapped too",
        "",
        "  a paragraph of the list, wrapped",
        "",
        "> a quoted thought that goes on and ends lazily",
    ])


def test_what_is_not_prose_stays_as_it_stands(script):
    text = "\n".join([
        "## A heading",
        "under it a line",
        "and one more",
        "",
        "| a | b |",
        "|---|---|",
        "| 1 | 2 |",
        "",
        "```",
        "python scripts/x.py",
        "  --flag",
        "```",
        "",
        "    code by indentation",
        "    its second line",
        "",
        "A line with a hard break  ",
        "and the next one",
        "wrapped.",
        "",
        "Title",
        "---",
        "> - a list",
        "> - in a quote",
    ])
    assert script.joined(text) == "\n".join([
        "## A heading",
        "under it a line and one more",
        "",
        "| a | b |",
        "|---|---|",
        "| 1 | 2 |",
        "",
        "```",
        "python scripts/x.py",
        "  --flag",
        "```",
        "",
        "    code by indentation",
        "    its second line",
        "",
        "A line with a hard break  ",
        "and the next one wrapped.",
        "",
        "Title",
        "---",
        "> - a list",
        "> - in a quote",
    ])


def test_a_text_that_is_not_wrapped_comes_out_unchanged(script):
    text = "One line.\n\nAnother.\n\n- a\n- b"
    assert script.joined(text) == text


# --- a release ------------------------------------------------------------

NOTES = """---
render: release-notes
---

# Widgets - Release Notes

One section per release.

## 2.3 - 2026-12-05

### Added
- A thing that is new and whose line
  is wrapped. For you: nothing
  to do.

## 2.2 - 2026-12-04

### Fixed
- A thing mended.

## 2.1 - 2026-12-01

### Changed
- An older thing.

## 2.0 - 2026-11-20

### Added
- The major.
"""

BODY_23 = "\n".join([
    "## 2.3 - 2026-12-05",
    "",
    "### Added",
    "- A thing that is new and whose line is wrapped. For you: nothing to do.",
    "",
    "## 2.2 - 2026-12-04",
    "",
    "### Fixed",
    "- A thing mended.",
])

SHA = "0b830da" + "0" * 33


class Releases:
    """What stands in for GitHub's releases: `existing` is what the
    reading of the tag's release answers, the 404 of gh where the tag
    has none; `made` is what the POST answers; every call is kept."""

    NONE = (None, "gh: Not Found (HTTP 404)")

    def __init__(self, existing=NONE, made=None):
        self.existing = existing
        self.made = made if made is not None else (
            {"html_url": "https://github.com/acme/widgets/releases/tag/v2.3",
             "discussion_url": "https://github.com/acme/widgets/discussions/30"}, None)
        self.read, self.sent = [], []

    def get(self, path, cwd):
        self.read.append(path)
        return self.existing

    def send(self, path, payload, cwd):
        self.sent.append((path, payload))
        return self.made


@pytest.fixture
def releasing(script, monkeypatch, tmp_path):
    """The script with a repository of the test: the release notes
    above in a temporary root, the log holding the releases 2.0, 2.1
    and 2.3, the origin holding the tags named; returns a function
    that puts a `Releases` in place of gh and returns it."""
    (tmp_path / "RELEASE-NOTES.md").write_text(NOTES, encoding="utf-8")
    monkeypatch.setattr(script.fr, "ENGINE_ROOT", tmp_path)
    log = {(2, 0): "the major", (2, 1): "an older thing", (2, 3): "a thing that is new"}
    monkeypatch.setattr(script, "released", lambda root: dict(log))
    monkeypatch.setattr(script, "commit_of", lambda ref, root: SHA)

    def put(tags=("v2.3",), log_too=None, **kw):
        if log_too:
            log.update(log_too)
        monkeypatch.setattr(script, "tag_on_origin", lambda tag, root: tag in tags)
        fake = Releases(**kw)
        monkeypatch.setattr(script.fr, "gh_rest", fake.get)
        monkeypatch.setattr(script.fr, "gh_rest_send", fake.send)
        return fake

    return put


def test_a_release_takes_its_title_from_the_log_and_its_text_from_the_notes(script, releasing, capsys):
    gh = releasing()
    assert script.main(["release", "v2.3", "--announce"]) == 0
    assert gh.read == ["repos/acme/widgets/releases/tags/v2.3"]
    # 2.2 has no release commit, so its section goes out with 2.3; 2.1 was released
    assert gh.sent == [("repos/acme/widgets/releases", {
        "tag_name": "v2.3", "name": "v2.3 - a thing that is new", "body": BODY_23,
        "make_latest": "true", "discussion_category_name": "Announcements"})]
    out = capsys.readouterr().out
    assert 'released v2.3 of acme/widgets, "v2.3 - a thing that is new", announced in Announcements:' in out
    assert out.rstrip().endswith("https://github.com/acme/widgets/releases/tag/v2.3\n"
                                 "https://github.com/acme/widgets/discussions/30")


def test_a_dry_run_makes_no_release(script, releasing, capsys):
    gh = releasing()
    assert script.main(["release", "v2.3", "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert gh.sent == []
    assert out.startswith('would release v2.3 of acme/widgets, "v2.3 - a thing that is new":\n\n')
    assert out.rstrip().endswith(BODY_23)


def test_a_summary_opens_the_release_above_the_notes(script, releasing, tmp_path, capsys):
    gh = releasing()
    summary = tmp_path / "summary.md"
    summary.write_text("This release brings\na new thing.\n\nNothing to do.\n", encoding="utf-8")
    assert script.main(["release", "v2.3", "-F", str(summary)]) == 0
    assert gh.sent[0][1]["body"] == "This release brings a new thing.\n\nNothing to do.\n\n" + BODY_23
    empty = tmp_path / "empty.md"
    empty.write_text("\n", encoding="utf-8")
    assert script.main(["release", "v2.3", "-F", str(empty)]) == 1
    assert "is empty: nothing to post" in capsys.readouterr().out
    assert len(gh.sent) == 1


def test_a_release_made_up_late_names_its_commit_and_is_not_the_latest(script, releasing, capsys):
    gh = releasing(tags=())
    assert script.main(["release", "v2.1", "--target", "0b830da", "--title", "v2.1 - late"]) == 0
    path, payload = gh.sent[0]
    assert payload == {"tag_name": "v2.1", "name": "v2.1 - late", "make_latest": "false",
                       "target_commitish": SHA,
                       "body": "## 2.1 - 2026-12-01\n\n### Changed\n- An older thing."}
    assert "the tag made at 0b830da, not the latest:" in capsys.readouterr().out


@pytest.mark.parametrize("argv, tags, said", [
    (["release", "2.3"], ("v2.3",), "is no tag of a release"),
    (["release", "v2.3"], (), "the origin has no tag v2.3"),
    (["release", "v2.3", "--target", "0b830da"], ("v2.3",), "has the tag v2.3 already"),
    (["release", "v2.2"], ("v2.2",), "no commit `release 2.2: ...`"),
    (["release", "v2.4", "--title", "v2.4 - x"], ("v2.4",), "has no section 2.4"),
])
def test_a_release_that_cannot_be_made_is_refused_before_github_is_asked(
        script, releasing, capsys, argv, tags, said):
    gh = releasing(tags=tags)
    assert script.main(argv) == 1
    assert said in capsys.readouterr().out
    assert gh.read == [] and gh.sent == []


def test_a_tag_that_has_a_release_is_refused(script, releasing, capsys):
    there = json.dumps({"html_url": "https://github.com/acme/widgets/releases/tag/v2.3"})
    gh = releasing(existing=(there, None))
    assert script.main(["release", "v2.3"]) == 1
    assert "v2.3 has a release already: https://github.com/acme/widgets/releases/tag/v2.3" \
        in capsys.readouterr().out
    assert gh.sent == []


def test_what_gh_could_not_read_or_make_of_a_release_is_said(script, releasing, capsys):
    gh = releasing(existing=(None, "gh: To get started with GitHub CLI, please run:  gh auth login"))
    assert script.main(["release", "v2.3"]) == 1
    assert "gh auth login" in capsys.readouterr().out and gh.sent == []
    releasing(made=({"message": "Validation Failed"}, "gh: Validation Failed (HTTP 422)"))
    assert script.main(["release", "v2.3"]) == 1
    assert "the release was not made: gh: Validation Failed (HTTP 422)" in capsys.readouterr().out
    releasing(made=({"html_url": "https://github.com/acme/widgets/releases/tag/v2.3"}, None))
    assert script.main(["release", "v2.3", "--announce"]) == 0
    assert "no address of an announcement came back" in capsys.readouterr().out


def test_the_log_and_the_tags_of_the_origin_are_read_from_git(load_script, repo, git_env, monkeypatch):
    module = load_script("forge-github")
    for name, value in git_env.items():
        monkeypatch.setenv(name, value)
    for subject in ("release 1.2: the first thing", "mend a word", "release 1.10: the tenth, later"):
        git(["commit", "-q", "--allow-empty", "-m", subject], repo, git_env)
    assert module.released(repo) == {(1, 2): "the first thing", (1, 10): "the tenth, later"}
    assert module.tag_on_origin("v1.10", repo) is False
    git(["tag", "v1.10"], repo, git_env)
    git(["push", "-q", "origin", "v1.10"], repo, git_env)
    assert module.tag_on_origin("v1.10", repo) is True
    assert module.commit_of("v1.10", repo) == git(["rev-parse", "HEAD"], repo, git_env)
    with pytest.raises(module.Refusal):
        module.commit_of("no-such-thing", repo)
    git(["remote", "set-url", "origin", str(repo.parent / "gone.git")], repo, git_env)
    with pytest.raises(module.Refusal, match="could not be asked"):
        module.tag_on_origin("v1.10", repo)
