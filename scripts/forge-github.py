#!/usr/bin/env python3
"""
forge-github.py - read one issue, discussion or pull request of a
repository on GitHub with its comments, post one reply to it, or make
the GitHub release of a tag with its announcement; nothing else on
GitHub.

SYNOPSIS
    python scripts/forge-github.py read <number> [--project <slug | path>]
        [-o <file>]
    python scripts/forge-github.py reply <number> -F <file>
        [--project <slug | path>] [--dry-run]
    python scripts/forge-github.py release <tag> [-F <file>] [--announce]
        [--title <text>] [--target <commit>]
        [--project <slug | path>] [--dry-run]

WHAT IT DOES
    Writes: with `read -o` one new file; with `read` of a pull
    request the commits of its head and the ref `refs/pull/<number>/
    head` in the repository here, no branch and nothing in the working
    tree; with `reply` one comment on GitHub; with `release` one
    release on GitHub, with --announce its discussion too, and with
    --target the tag it hangs on. Nothing with `read` of an issue or a
    discussion alone, or with --dry-run.

    No model; of git it reads the log and the tags of the origin, and
    fetches the head of a pull request. The repository is the one the origin of the
    engine names, or with --project the origin of that project, a slug
    or the path of its directory (forge_repos.project_path). The
    script carries no address and takes none, so it reaches no
    repository but one cloned here. GitHub is asked through gh
    (forge_repos.gh_graphql, gh_rest, gh_rest_send).

    What it posts is not wrapped. GitHub keeps every line break of a
    comment, a release and a discussion, and the forge's prose is
    hard-wrapped at about 72 columns, so before a text goes out the
    lines of every paragraph, list item and quoted paragraph are
    joined into one (`joined`). A fenced or indented block of code, a
    table row, a heading, a rule, a line of HTML and a line that ends
    in a hard break, two spaces or a backslash, stay as they are. The
    file a text is read from may stay wrapped. This is the one place
    the rule lives, for `reply` and `release` alike.

    read finds what carries the number, a discussion, an issue or a
    pull request, and
    prints it as Markdown in the shape of a file of the bundle
    `sources/github-issues/`: a heading with the kind, the number and
    the title; Source, Author, Opened, for a discussion its Category,
    and the State at download with the count of the comments and the
    day; the text as its author wrote it, the line breaks alone
    brought to one form; every comment under `## Comment by <login>,
    <day> <time> UTC`, a reply to a comment under `### Reply by ...`
    after it. With -o it writes that to a new file and refuses one
    that exists. Every comment is read, page by page; where a comment
    carries more replies than one request returns, the script refuses
    and writes nothing, never a file that is cut.

    A pull request is printed in the same shape with what it changes:
    under Opened its Branch, `<owner>:<branch> into <base>`, its Head,
    its Changes, the counts of the commits, the files and the lines,
    and On GitHub, whether GitHub can merge it and how its checks
    ended; after the text `## Commits` and `## Files`, the first
    hundred of each and a line saying how many are not listed, git
    having them all; then the reviews and the comments in the order
    they were written, a review under `## Review by <login>, <day>
    <time> UTC: <state>` and what it says at a line under `### On
    <path>:<line> by ...`. More reviews, or more comments of one
    review, than one request returns are refused like the replies. The
    change itself is read with git: read fetches the head from the
    origin into `refs/pull/<number>/head`, which GitHub offers for
    every pull request, a fork's too, and prints below the item, never
    into the file of -o, the ref and its commit, how many commits the
    pull request has of its own and how many of the base it lacks,
    whether a merge into the base as it stands here would be clean or
    which files would conflict, tried in memory by `git merge-tree`
    with nothing checked out, and the two commands that read it, `git
    log <base>..pull/<number>/head` and `git diff <base>...pull/
    <number>/head`. The base is the branch of that name here, else
    the origin's as last fetched. A head that could not be fetched,
    or a git too old to try a merge in memory, is said in a line and
    the item is printed all the same. Where the text names a pull
    request or an issue of another repository, `<owner>/<name>#
    <number>` or its address, a line names it with the command that
    reads it where that repository is cloned here, and says so where
    it is not. The merge itself is git's and the integrator's
    (CLAUDE.md, Persistence): the script merges nothing.

    reply posts the text of the file -F names, its lines joined as
    said above and nothing else changed, as one
    comment on that issue, discussion or pull request, under the login
    gh carries,
    and prints the address of the comment. A reply cannot be taken
    back in silence: the session posts one on the principal's word
    (CLAUDE.md, Working methods, Step by step). --dry-run prints where
    the text would go, under which login, and the text, and posts
    nothing.

    release makes the GitHub release of the tag `v<version>`. Its
    title is `<tag> - <what the release brings>`, read from the
    subject of the commit `release <version>: ...` in the log, or
    what --title gives. Its text is `RELEASE-NOTES.md` at the root of
    the repository: the section of that version and every section
    above the last release before it, a release being a version with
    such a commit, headings kept, lines joined. With -F the text of
    that file opens the release, above the sections: the summary
    written for people, what the release brings and what a user has
    to do, which the notes below do not say in sentences. With
    --announce GitHub opens a discussion in the category
    Announcements, linked to the release. The tag is git's: it stands on the origin already, set
    by the save of the release (forge-save --tag), and the script
    refuses where it does not. The one exception is a release made up
    late: --target names the commit, and GitHub makes the tag there.
    The release is marked the latest only where no later version has a
    release commit. It prints the address of the release and of the
    announcement. --dry-run prints what would be made and the text,
    and makes nothing.

    It edits nothing, closes nothing, deletes nothing and merges
    nothing: a reading, one comment and one release are all it can do.

    It refuses, exit 1 with the reason and nothing written or posted:
    a project that does not exist; an origin that is not on GitHub; a
    number that is no issue, discussion or pull request there;
    whatever kept gh from answering, in gh's own
    words; a file of -o that exists or whose directory does not; a
    file of -F that does not exist, is not UTF-8 or is empty; for a
    release, a tag that is not `v<version>`, a tag that has a release
    already, a tag the origin does not have without --target and one
    it has with it, an origin that could not be asked, a --target
    that is no commit, a version without a section in the release
    notes, and a version without a release commit where no --title is
    given.

WHAT IT NEEDS
    Python 3.8 or newer; git on PATH; gh on PATH and logged in.
    `forge_repos.py` and `forge_tools.py` beside it.

EXAMPLES
    python scripts/forge-github.py read 19
    python scripts/forge-github.py read 19 -o projects/forge/sources/github-issues/discussion-19-overview.md
    python scripts/forge-github.py read 4 --project <slug>
    python scripts/forge-github.py read 25                         # a pull request: the item, then its head fetched
    python scripts/forge-github.py reply 19 -F tmp/reply-19.md --dry-run
    python scripts/forge-github.py reply 19 -F tmp/reply-19.md
    python scripts/forge-github.py release v7.34 -F tmp/release-summary.md --announce --dry-run
    python scripts/forge-github.py release v7.34 -F tmp/release-summary.md --announce
    python scripts/forge-github.py release v7.26 --target 0b830da   # a release made up late
"""

import datetime
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import forge_repos as fr  # noqa: E402
import forge_tools as ft  # noqa: E402

# One request per kind: the item under the alias `item`, so that a
# number the kind does not have is told from every other failure by
# the path of GitHub's error.
QUERIES = (
    ("discussion", """
query($owner: String!, $name: String!, $number: Int!, $after: String) {
  viewer { login }
  repository(owner: $owner, name: $name) {
    item: discussion(number: $number) {
      id number title url body createdAt closed stateReason
      author { login }
      category { name }
      comments(first: 100, after: $after) {
        pageInfo { hasNextPage endCursor }
        nodes { body createdAt author { login }
          replies(first: 100) { totalCount nodes { body createdAt author { login } } } }
      }
    }
  }
}
"""),
    ("issue", """
query($owner: String!, $name: String!, $number: Int!, $after: String) {
  viewer { login }
  repository(owner: $owner, name: $name) {
    item: issue(number: $number) {
      id number title url body createdAt closed stateReason
      author { login }
      comments(first: 100, after: $after) {
        pageInfo { hasNextPage endCursor }
        nodes { body createdAt author { login } }
      }
    }
  }
}
"""),
    ("pull request", """
query($owner: String!, $name: String!, $number: Int!, $after: String) {
  viewer { login }
  repository(owner: $owner, name: $name) {
    item: pullRequest(number: $number) {
      id number title url body createdAt closed merged isDraft
      author { login }
      baseRefName headRefName headRefOid
      headRepositoryOwner { login }
      mergeable mergeStateStatus additions deletions changedFiles
      checks: commits(last: 1) { nodes { commit { statusCheckRollup { state } } } }
      commits(first: 100) { totalCount nodes { commit { oid messageHeadline committedDate } } }
      files(first: 100) { totalCount nodes { path additions deletions changeType } }
      reviews(first: 100) { totalCount nodes { body state createdAt author { login }
        comments(first: 100) { totalCount nodes { body path line createdAt author { login } } } } }
      comments(first: 100, after: $after) {
        pageInfo { hasNextPage endCursor }
        nodes { body createdAt author { login } }
      }
    }
  }
}
"""),
)

# The one write: a comment, with the way to its address in the answer.
# A pull request takes a comment the way an issue does.
_COMMENT = ("""
mutation($id: ID!, $body: String!) {
  addComment(input: {subjectId: $id, body: $body}) { commentEdge { node { url } } }
}
""", ("addComment", "commentEdge", "node", "url"))
MUTATIONS = {
    "discussion": ("""
mutation($id: ID!, $body: String!) {
  addDiscussionComment(input: {discussionId: $id, body: $body}) { comment { url } }
}
""", ("addDiscussionComment", "comment", "url")),
    "issue": _COMMENT,
    "pull request": _COMMENT,
}


class Refusal(Exception):
    pass


def page(query, owner, name, number, after, cwd):
    """One request for the item: (item, the login gh carries). The item
    is None where the repository has nothing of that kind under the
    number; whatever else kept gh from answering is a refusal, in its
    own words."""
    variables = {"owner": owner, "name": name, "number": number}
    if after:
        variables["after"] = after
    answer, said = fr.gh_graphql(query, variables, cwd)
    answer = answer if isinstance(answer, dict) else {}
    errors = answer.get("errors") or []
    data = answer.get("data") or {}
    repo = data.get("repository")
    if not said and not errors and isinstance(repo, dict) and "item" in repo:
        return repo["item"], (data.get("viewer") or {}).get("login") or "?"
    if errors and all(e.get("type") == "NOT_FOUND" and e.get("path") == ["repository", "item"]
                      for e in errors):
        return None, None
    raise Refusal(said or (errors[0].get("message") if errors else None)
                  or "gh answered with something that is not the repository")


def find(owner, name, number, cwd):
    """What carries the number: (kind, item, query, login), the item
    with the first page of its comments. A number is one thing in a
    repository; a discussion is asked for first, then an issue, then
    a pull request."""
    if number < 1:
        raise Refusal(f"#{number} is no number of an issue, a discussion or a pull request")
    for kind, query in QUERIES:
        item, login = page(query, owner, name, number, None, cwd)
        if item is not None:
            return kind, item, query, login
    raise Refusal(f"#{number} is no issue, discussion or pull request of {owner}/{name}")


def whole(item, query, owner, name, cwd):
    """The item with every comment, read page by page, as a plain list
    under `comments`. Refuses where a comment carries more replies
    than came with it: the output would be cut."""
    number = item["number"]
    comments = item["comments"]
    nodes = list(comments["nodes"])
    while comments["pageInfo"]["hasNextPage"]:
        more, _ = page(query, owner, name, number, comments["pageInfo"]["endCursor"], cwd)
        if more is None:
            raise Refusal(f"#{number} was gone before its comments were read")
        comments = more["comments"]
        nodes += comments["nodes"]
    for c in nodes:
        replies = c.get("replies") or {}
        got = len(replies.get("nodes") or [])
        if replies.get("totalCount", got) > got:
            raise Refusal(f"a comment of #{number} carries {replies['totalCount']} replies and one"
                          f" request returned {got}: nothing is written, the text would be cut")
    reviews = item.get("reviews")
    if reviews is not None:
        got = reviews.get("nodes") or []
        if reviews.get("totalCount", len(got)) > len(got):
            raise Refusal(f"#{number} carries {reviews['totalCount']} reviews and one request"
                          f" returned {len(got)}: nothing is written, the text would be cut")
        for r in got:
            said = r.get("comments") or {}
            had = len(said.get("nodes") or [])
            if said.get("totalCount", had) > had:
                raise Refusal(f"a review of #{number} carries {said['totalCount']} comments and one"
                              f" request returned {had}: nothing is written, the text would be cut")
        item["reviews"] = got
    item["comments"] = nodes
    return item


def login_of(node):
    """The author's login; `ghost` where the account is gone, as GitHub
    shows it."""
    return ((node or {}).get("author") or {}).get("login") or "ghost"


def text_of(body):
    """A text as its author wrote it, the line breaks brought to one
    form and the empty lines around it dropped."""
    return (body or "").replace("\r\n", "\n").replace("\r", "\n").strip("\n")


def stamp(iso):
    """`2026-11-19T18:58:07Z` as `2026-11-19 18:58 UTC`."""
    return f"{iso[:10]} {iso[11:16]} UTC"


def render(kind, item, today):
    """The item as a file of the bundle `sources/github-issues/`; the
    shape is this function's, read from the files the bundle holds."""
    comments = item["comments"]
    replies = sum(len((c.get("replies") or {}).get("nodes") or []) for c in comments)
    state = "open"
    if item.get("closed"):
        reason = (item.get("stateReason") or "").replace("_", " ").lower()
        state = f"closed as {reason}" if reason and reason != "reopened" else "closed"
    count = f"{len(comments)} comment" + ("" if len(comments) == 1 else "s")
    if replies:
        count += f" and {replies} " + ("reply" if replies == 1 else "replies")
    head = [f"# GitHub {kind} #{item['number']}: {item['title']}", "",
            f"Source: {item['url']}  ",
            f"Author: {login_of(item)}  ",
            f"Opened: {item['createdAt'][:10]}  "]
    if kind == "discussion" and item.get("category"):
        head.append(f"Category: {item['category']['name']}  ")
    reviews = item.get("reviews") or []
    if kind == "pull request":
        if item.get("merged"):
            state = "merged"
        elif state == "open" and item.get("isDraft"):
            state = "open as a draft"
        count += f" and {len(reviews)} review" + ("" if len(reviews) == 1 else "s")
        head += changes(item)
    head.append(f"State at download: {state}, {count}, downloaded {today}")
    parts = ["\n".join(head), text_of(item.get("body"))]
    if kind == "pull request":
        parts += listed(item)
    said = [(c["createdAt"], comment_parts(c)) for c in comments]
    said += [(r["createdAt"], review_parts(r)) for r in reviews]
    for _, lines in sorted(said, key=lambda pair: pair[0]):   # stable: a tie keeps the comment first
        parts += ["---"] + lines
    return "\n\n".join(p for p in parts if p) + "\n"


def comment_parts(c):
    parts = [f"## Comment by {login_of(c)}, {stamp(c['createdAt'])}", text_of(c.get("body"))]
    for r in (c.get("replies") or {}).get("nodes") or []:
        parts += [f"### Reply by {login_of(r)}, {stamp(r['createdAt'])}", text_of(r.get("body"))]
    return parts


def review_parts(r):
    """A review of a pull request: its state, what it says, and what
    it says at a line of the change."""
    state = (r.get("state") or "commented").replace("_", " ").lower()
    parts = [f"## Review by {login_of(r)}, {stamp(r['createdAt'])}: {state}", text_of(r.get("body"))]
    for c in (r.get("comments") or {}).get("nodes") or []:
        where = c.get("path") or "?"
        if c.get("line"):
            where += f":{c['line']}"
        parts += [f"### On {where} by {login_of(c)}, {stamp(c['createdAt'])}", text_of(c.get("body"))]
    return parts


def plural(n, word):
    return f"{n} {word}" + ("" if n == 1 else "s")


def changes(item):
    """The lines of a pull request's header that say what it changes
    and what GitHub says of merging it."""
    owner = (item.get("headRepositoryOwner") or {}).get("login") or "ghost"
    commits = (item.get("commits") or {}).get("totalCount", 0)
    can = {"MERGEABLE": "can be merged", "CONFLICTING": "in conflict with the base"}.get(
        item.get("mergeable"), "whether it can be merged not computed")
    how = (item.get("mergeStateStatus") or "").replace("_", " ").lower()
    last = ((item.get("checks") or {}).get("nodes") or [{}])[-1]
    rollup = ((last.get("commit") or {}).get("statusCheckRollup") or {}).get("state")
    checks = f"checks {rollup.lower()}" if rollup else "no checks"
    return [f"Branch: {owner}:{item.get('headRefName')} into {item.get('baseRefName')}  ",
            f"Head: {item.get('headRefOid')}  ",
            f"Changes: {plural(commits, 'commit')}, {plural(item.get('changedFiles', 0), 'file')},"
            f" +{item.get('additions', 0)} -{item.get('deletions', 0)}  ",
            f"On GitHub: {can}" + (f" ({how})" if how and how != "unknown" else "") + f", {checks}  "]


def listed(item):
    """The commits and the files of a pull request as two lists, with
    a line for what one request did not return."""
    parts = []
    commits = item.get("commits") or {}
    nodes = [n.get("commit") or {} for n in commits.get("nodes") or []]
    lines = [f"- {(c.get('oid') or '')[:7]} {(c.get('committedDate') or '')[:10]} {c.get('messageHeadline') or ''}"
             for c in nodes]
    rest = commits.get("totalCount", len(nodes)) - len(nodes)
    if rest > 0:
        lines.append(f"- and {rest} more, not listed: git has them")
    if lines:
        parts += ["## Commits", "\n".join(lines)]
    files = item.get("files") or {}
    nodes = files.get("nodes") or []
    lines = [f"- {f.get('path')} ({(f.get('changeType') or 'changed').lower()},"
             f" +{f.get('additions', 0)} -{f.get('deletions', 0)})" for f in nodes]
    rest = files.get("totalCount", len(nodes)) - len(nodes)
    if rest > 0:
        lines.append(f"- and {rest} more, not listed: git has them")
    if lines:
        parts += ["## Files", "\n".join(lines)]
    return parts


def first_line(text):
    return next((l.strip() for l in (text or "").splitlines() if l.strip()), "git gave no reason")


def head_fetched(number, base, root):
    """The head of a pull request brought here, as lines to print: the
    fetch into `refs/pull/<number>/head`, the counts against the base
    as it stands here, a merge tried in memory, and the commands that
    read the change. No branch is made and nothing is checked out."""
    ref = f"refs/pull/{number}/head"
    short = f"pull/{number}/head"
    r = fr.git(["fetch", "--quiet", "--no-tags", "origin", f"+{ref}:{ref}"], root)
    if r.returncode != 0:
        return [f"The head was not fetched: {first_line(r.stdout)}"]
    lines = [f"Fetched: {ref} at {fr.git_out(['rev-parse', '--short', ref], root)}, no branch made"]
    onto = next(((full, name) for full, name in ((f"refs/heads/{base}", base),
                                                 (f"refs/remotes/origin/{base}", f"origin/{base}"))
                 if fr.git_out(["rev-parse", "--verify", "--quiet", full], root)), None)
    if onto is None:
        return lines + [f"No {base} here to set it against"]
    full, name = onto
    own = fr.git_out(["rev-list", "--count", f"{full}..{ref}"], root) or "?"
    lacks = fr.git_out(["rev-list", "--count", f"{ref}..{full}"], root) or "?"
    m = fr.git(["merge-tree", "--write-tree", "--name-only", "--no-messages", full, ref], root)
    if m.returncode == 0:
        merge = "a merge would be clean"
    elif m.returncode == 1:
        files = [l.strip() for l in (m.stdout or "").splitlines()[1:] if l.strip()]
        merge = f"a merge would conflict in {plural(len(files), 'file')}: " + ", ".join(files)
    else:
        merge = f"a merge was not tried: {first_line(m.stdout)}"
    at = fr.git_out(["rev-parse", "--short", full], root)
    lines.append(f"Against {name} at {at}: {own} of its own commits, {lacks} of {name} it lacks; {merge}")
    lines.append(f"Read it with git: git log {name}..{short}, git diff {name}...{short}")
    return lines


_ADDRESS = re.compile(r"github\.com/([\w.-]+)/([\w.-]+)/(?:pull|issues)/(\d+)")
_SHORT = re.compile(r"(?<![\w/.-])([\w.-]+)/([\w.-]+)#(\d+)\b")


def cloned_here(owner, name):
    """The word that names the clone of a repository of GitHub in this
    forge: '' for the engine, a slug for a project, None where none
    has that origin."""
    places = [("", fr.ENGINE_ROOT)]
    projects = fr.ENGINE_ROOT / "projects"
    if projects.is_dir():
        places += [(p.name, p) for p in sorted(projects.iterdir()) if p.is_dir() and fr.own_repo(p)]
    for slug, path in places:
        o, n, _ = fr.github_origin(path)
        if o and (o.lower(), n.lower()) == (owner.lower(), name.lower()):
            return slug
    return None


def named(item, owner, name):
    """What the text of a pull request names in another repository, as
    lines: each with the command that reads it, where it is cloned
    here."""
    seen, lines = [], []
    body = item.get("body") or ""
    for m in list(_ADDRESS.finditer(body)) + list(_SHORT.finditer(body)):
        o, n, number = m.group(1), m.group(2), m.group(3)
        if (o.lower(), n.lower()) == (owner.lower(), name.lower()) or (o.lower(), n.lower(), number) in seen:
            continue
        seen.append((o.lower(), n.lower(), number))
        slug = cloned_here(o, n)
        if slug is None:
            lines.append(f"Names {o}/{n}#{number}: not cloned here")
        else:
            lines.append(f"Names {o}/{n}#{number}: python scripts/forge-github.py read {number}"
                         + (f" --project {slug}" if slug else ""))
    return lines


def read(args, owner, name, root):
    out = args.output
    if out is not None:
        if out.exists():
            raise Refusal(f"{out} exists: nothing is overwritten")
        if not out.parent.is_dir():
            raise Refusal(f"no directory {out.parent}")
    kind, item, query, _ = find(owner, name, args.number, root)
    text = render(kind, whole(item, query, owner, name, root), datetime.date.today().isoformat())
    beside = ""
    if kind == "pull request":
        beside = "\n\n" + "\n".join(head_fetched(item["number"], item.get("baseRefName") or "main", root)
                                    + named(item, owner, name))
    if out is None:
        return text.rstrip("\n") + beside
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        f.write(text)
    count = len(item["comments"])
    return (f"written to {out}: {kind} #{item['number']} of {owner}/{name}, "
            f"{count} comment" + ("" if count == 1 else "s")) + beside


_FENCE = re.compile(r"^\s{0,3}(```|~~~)")
_ITEM = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+\S")
# A line that stands alone and is never joined to its neighbours: a
# heading, a table row, a line of HTML, a rule or the underline of a
# heading, the definition of a link.
_ALONE = re.compile(r"^\s{0,3}(?:#{1,6}(?:\s|$)|\||<|(?:[-*_=]\s*){3,}$|\[[^\]]+\]:\s)")
_DEEP = re.compile(r"^(?: {4}|\t)")


def joined(text):
    """The text with the lines of every paragraph, list item and
    quoted paragraph joined into one, for GitHub keeps every line
    break of what is posted. What is left as it stands is said in the
    header; the one place the rule of not wrapping lives."""
    out = []                # the lines that are finished
    cur = None              # the line being built, None between blocks
    quoted = False          # the line being built is a quoted paragraph
    fence = None            # the mark of the fenced block we are in
    code = False            # we are in an indented block of code
    listed = False          # a list stands above: an indented paragraph continues it

    def close():
        nonlocal cur, quoted
        if cur is not None:
            out.append(cur)
        cur, quoted = None, False

    for line in text.split("\n"):
        mark = _FENCE.match(line)
        if fence:
            out.append(line)
            if mark and mark.group(1) == fence:
                fence = None
            continue
        if mark:
            close()
            fence = mark.group(1)
            out.append(line)
            continue
        if not line.strip():
            close()
            out.append("")
            code = False
            continue
        if code:
            out.append(line)
            continue
        if cur is None and _DEEP.match(line) and not listed and not _ITEM.match(line):
            code = True
            out.append(line)
            continue
        if _ALONE.match(line):
            close()
            out.append(line)
            listed = False
            continue
        if _ITEM.match(line):
            close()
            cur, listed = line, True
            continue
        hard = cur is not None and (cur.endswith("  ") or cur.endswith("\\"))
        if line.lstrip().startswith(">"):
            inner = line.lstrip()[1:].strip()
            if (cur is None or not quoted or hard or not inner
                    or _ITEM.match(inner) or _ALONE.match(inner) or _FENCE.match(inner)):
                close()
                cur, quoted = line, True
            else:
                cur = cur.rstrip() + " " + inner
            continue
        if cur is None or hard:
            close()
            cur = line
            if not line[:1].isspace():
                listed = False
        else:
            cur = cur.rstrip() + " " + line.strip()
    close()
    return "\n".join(out)


def posted_text(path):
    """The text of the file -F names as it goes out: read as UTF-8,
    the line breaks brought to one form, the lines joined; a refusal
    where there is no such file, it is not UTF-8 or it is empty."""
    if not path.is_file():
        raise Refusal(f"no file {path}")
    try:
        body = path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        raise Refusal(f"{path} is not UTF-8")
    body = joined(body.replace("\r\n", "\n").replace("\r", "\n").strip())
    if not body:
        raise Refusal(f"{path} is empty: nothing to post")
    return body


def reply(args, owner, name, root):
    body = posted_text(args.file)
    kind, item, _, login = find(owner, name, args.number, root)
    where = f"{kind} #{item['number']} of {owner}/{name}, \"{item['title']}\", as {login}"
    if args.dry_run:
        return f"would post to {where}:\n\n{body}"
    query, keys = MUTATIONS[kind]
    answer, said = fr.gh_graphql(query, {"id": item["id"], "body": body}, root)
    answer = answer if isinstance(answer, dict) else {}
    errors = answer.get("errors") or []
    node = answer.get("data")
    for key in keys:
        node = node.get(key) if isinstance(node, dict) else None
    if not node:
        # no address of a comment came back: said as not posted, in gh's words
        raise Refusal("the reply was not posted: "
                      + (said or (errors[0].get("message") if errors else None)
                         or "gh answered with no address of a comment"))
    return f"posted to {where}:\n{node}"


# The category of a repository's discussions a release is announced in.
ANNOUNCEMENTS = "Announcements"
NOTES = "RELEASE-NOTES.md"
_TAG = re.compile(r"^v(\d+(?:\.\d+)*)$")
_SECTION = re.compile(r"^## (\d+(?:\.\d+)*)(?:\s|$)")
_RELEASED = re.compile(r"^release (\d+(?:\.\d+)*):\s*(.*)$")


def number(version):
    """`7.33` as (7, 33), so that versions sort as numbers."""
    return tuple(int(part) for part in version.split("."))


def released(root):
    """The releases the log of the repository holds, as {number: what
    the release brings}: every commit whose subject is `release
    <version>: ...` (the save skill gives a release that subject)."""
    found = {}
    for subject in fr.git_out(["log", "--format=%s", "--grep=^release [0-9]"], root).splitlines():
        m = _RELEASED.match(subject)
        if m:
            found.setdefault(number(m.group(1)), m.group(2).strip())
    return found


def tag_on_origin(tag, root):
    """Whether the origin has the tag; a refusal where it could not be
    asked, so that an origin out of reach is never read as no tag."""
    r = fr.git(["ls-remote", "--tags", "origin", f"refs/tags/{tag}"], root)
    if r.returncode != 0:
        lines = [l.strip() for l in (r.stdout or "").splitlines() if l.strip()]
        raise Refusal("the origin could not be asked for its tags: "
                      + (lines[0] if lines else "git failed"))
    return bool((r.stdout or "").strip())


def commit_of(ref, root):
    """The commit a word names, whole, or a refusal."""
    sha = fr.git_out(["rev-parse", "--verify", "--quiet", f"{ref}^{{commit}}"], root)
    if not sha:
        raise Refusal(f"{ref} is no commit of this repository")
    return sha


def notes_of(version, before, root):
    """The text of the release: the sections of the release notes
    above `before`, the last release before this one, down from the
    section of `version`, as they stand in the file, newest first."""
    path = root / NOTES
    if not path.is_file():
        raise Refusal(f"no {NOTES} in {root}")
    sections, cur = [], None
    for line in path.read_text(encoding="utf-8-sig").replace("\r\n", "\n").split("\n"):
        if line.startswith("## "):
            m = _SECTION.match(line)
            cur = [number(m.group(1)), [line]] if m else None
            if cur:
                sections.append(cur)
        elif cur:
            cur[1].append(line)
    top = number(version)
    if not any(n == top for n, _ in sections):
        raise Refusal(f"{NOTES} has no section {version}")
    taken = [lines for n, lines in sections if n <= top and (before is None or n > before)]
    return "\n\n".join("\n".join(lines).strip("\n") for lines in taken)


def release(args, owner, name, root):
    tag = args.tag
    m = _TAG.match(tag)
    if not m:
        raise Refusal(f"{tag} is no tag of a release: a release hangs on v<version>, as v7.34")
    version = m.group(1)
    top = number(version)
    summary = posted_text(args.file) if args.file else None
    log = released(root)
    title = args.title or (f"{tag} - {log[top]}" if log.get(top) else None)
    if not title:
        raise Refusal(f"the log has no commit `release {version}: ...` to take the title from:"
                      " give --title")
    earlier = [n for n in log if n < top]
    body = joined(notes_of(version, max(earlier) if earlier else None, root))
    if summary:
        body = summary + "\n\n" + body
    latest = not any(n > top for n in log)
    target = commit_of(args.target, root) if args.target else None
    there = tag_on_origin(tag, root)
    if there and target:
        raise Refusal(f"the origin has the tag {tag} already: --target is for a tag it does not have")
    if not there and not target:
        raise Refusal(f"the origin has no tag {tag}: the save of the release sets it"
                      " (forge-save --tag); for a release made up late name --target <commit>")
    text, said = fr.gh_rest(f"repos/{owner}/{name}/releases/tags/{tag}", root)
    if text is not None:
        try:
            url = json.loads(text).get("html_url")
        except (ValueError, AttributeError):
            url = None
        raise Refusal(f"{tag} has a release already" + (f": {url}" if url else ""))
    if "404" not in (said or ""):
        raise Refusal(said or "gh answered nothing on the release of the tag")
    what = f"{tag} of {owner}/{name}, \"{title}\""
    if args.announce:
        what += f", announced in {ANNOUNCEMENTS}"
    if target:
        what += f", the tag made at {target[:7]}"
    if not latest:
        what += ", not the latest"
    if args.dry_run:
        return f"would release {what}:\n\n{body}"
    payload = {"tag_name": tag, "name": title, "body": body,
               "make_latest": "true" if latest else "false"}
    if target:
        payload["target_commitish"] = target
    if args.announce:
        payload["discussion_category_name"] = ANNOUNCEMENTS
    answer, said = fr.gh_rest_send(f"repos/{owner}/{name}/releases", payload, root)
    answer = answer if isinstance(answer, dict) else {}
    url = answer.get("html_url")
    if said or not url:
        raise Refusal("the release was not made: "
                      + (said or answer.get("message") or "gh answered with no address of a release"))
    lines = [f"released {what}:", url]
    if args.announce:
        lines.append(answer.get("discussion_url") or "no address of an announcement came back")
    return "\n".join(lines)


def main(argv=None):
    ft.utf8_console()
    p = ft.parser(__doc__, prog="forge-github.py")
    sub = p.add_subparsers(dest="what", required=True)
    r = sub.add_parser("read", help="print one issue, discussion or pull request with its comments")
    r.add_argument("number", type=int)
    r.add_argument("-o", "--output", type=Path, help="write to this new file instead of printing")
    w = sub.add_parser("reply", help="post the text of a file as one comment")
    w.add_argument("number", type=int)
    w.add_argument("-F", "--file", type=Path, required=True, help="the file whose text is posted")
    w.add_argument("--dry-run", action="store_true",
                   help="print where the text would go and the text, post nothing")
    g = sub.add_parser("release", help="make the GitHub release of a tag from the release notes")
    g.add_argument("tag", help="the tag of the release, v<version>")
    g.add_argument("--announce", action="store_true",
                   help=f"open a discussion in {ANNOUNCEMENTS}, linked to the release")
    g.add_argument("-F", "--file", type=Path,
                   help="the file whose text opens the release, above the release notes")
    g.add_argument("--title", help="the title, instead of the one read from the release commit")
    g.add_argument("--target", help="for a release made up late: the commit GitHub makes the tag at")
    g.add_argument("--dry-run", action="store_true",
                   help="print what would be made and the text, make nothing")
    for s in (r, w, g):
        s.add_argument("--project",
                       help="the project whose repository is meant, a slug or a path (default: the engine)")
    args = p.parse_args(argv)
    try:
        root = fr.project_path(args.project) if args.project else fr.ENGINE_ROOT
        if not root.is_dir():
            raise Refusal(f"no project {fr.project_label(args.project)}")
        owner, name, origin = fr.github_origin(root)
        if not owner:
            raise Refusal(f"the origin of {root} is not on GitHub ({origin or 'no origin'})")
        said = {"read": read, "reply": reply, "release": release}[args.what](args, owner, name, root)
    except Refusal as e:
        print(f"forge-github: {e}")
        return 1
    print(said)
    return 0


if __name__ == "__main__":
    sys.exit(main())
