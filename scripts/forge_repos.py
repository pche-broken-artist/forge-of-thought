"""
forge_repos.py - what the forge-* git scripts share: the engine root,
the git check, the list of repositories to visit, running git, the
state of a repository against its origin (`remote_state`: up to date,
behind, ahead, diverged, no upstream, unreachable, no origin;
POS.1490), what waits on GitHub
outside git (`github_waiting`: the open pull requests, the open
issues and the unanswered discussions through gh, or the one line
saying why it could not read; POS.1970), how what GitHub ran on a
commit ended (`github_ci`: passing, failing with what failed,
running, or none; POS.2070), the address of a repository on GitHub
read from its origin (`github_origin`) and the three requests to
GitHub through gh (`gh_graphql`, `gh_rest`, `gh_rest_send`), what
GitHub says of the account gh is logged in to, of its right to write
to a repository and of the repositories it reaches (`github_account`,
`github_permission`, `github_repositories`), the
files of the
global git configuration as git reads them (`global_config_files`),
the registration of the merge driver ours on the machine
(`registration_state`; SOL.0740) and coloured output. Not a command.

The engine root is the parent of the directory this file lies in
(`scripts/`). A project is `projects/<slug>`, or the directory a path
names (`project_path`: a bare word is a slug, anything with a
separator or absolute is a path, as the forge's tests pass their
copy of the fixture in a temporary directory); its name is the
`project` field of its project file (`project_file`). It is a
repository of its own when git names its directory as the top of a repository
(`own_repo`), never by a `.git` looked for; a directory the engine's
own repository tracks is the engine's (`inside_engine`); anything
else is a project outside git, on which the forge runs no git
(POS.0550). The forge's own project,
`projects/forge`, is a repository of its own beside the engine
(POS.1980); in the commands of git the word `forge` names the whole,
the engine and that project where it is cloned (`forge_repos`). The
scripts carry no URL and no identity.
"""

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

ENGINE_ROOT = Path(__file__).resolve().parent.parent

_COLOURS = {"red": "31", "green": "32", "yellow": "33", "cyan": "36", "grey": "90"}


def say(text, colour=None):
    if colour and sys.stdout.isatty() and os.environ.get("NO_COLOR") is None:
        print(f"\033[{_COLOURS[colour]}m{text}\033[0m")
    else:
        print(text)


def fail(text):
    say(f"ERROR: {text}", "red")
    sys.exit(1)


def need_git():
    if shutil.which("git") is None:
        fail("git is not installed.")


def need_engine_repo():
    if not own_repo(ENGINE_ROOT):
        fail("The engine is not the top of a git repository (clone it, do not copy it).")


def git(args, cwd, check=False, capture=True):
    """Run git with `args` in `cwd`. Returns CompletedProcess; output is
    captured as text unless capture=False (then it streams to the
    terminal)."""
    r = subprocess.run(["git", *args], cwd=str(cwd), text=True, encoding="utf-8",
                       errors="replace",
                       stdout=subprocess.PIPE if capture else None,
                       stderr=subprocess.STDOUT if capture else None)
    if check and r.returncode != 0:
        fail(f"git {' '.join(args)} failed in {cwd}:\n{(r.stdout or '').strip()}")
    return r


def own_repo(path):
    """True when `path` is itself the top of a git repository: git's
    `rev-parse --show-toplevel` run inside it names `path`, resolved
    paths compared, a worktree and a linked directory alike. A
    directory inside another repository, the engine's included, or
    under no git at all is not a repository of its own, and the forge
    runs no git on it (POS.0550, SOL.0510)."""
    top = git_out(["rev-parse", "--show-toplevel"], path)
    return bool(top) and Path(top).resolve() == Path(path).resolve()


def inside_engine(path):
    """True when `path` is a directory the engine's own repository
    tracks rather than a repository of its own: git's top above it is
    the engine root, `path` is not the root itself, and the engine's
    index holds files of it. A directory merely lying under the engine
    (a project outside git, ignored by the engine) is not inside it.
    The forge's own project before its cut (POS.1980); nothing after
    it."""
    path = Path(path).resolve()
    root = ENGINE_ROOT.resolve()
    if path == root:
        return False
    top = git_out(["rev-parse", "--show-toplevel"], path)
    if not top or Path(top).resolve() != root:
        return False
    rel = path.relative_to(root).as_posix()
    return bool(git_out(["ls-files", "--", rel], root))


def git_out(args, cwd):
    """Stdout of a git command, stripped; empty when it failed. Reads
    only: git takes no optional lock, so that one cancelled midway
    (the status line's) leaves no .git/index.lock behind."""
    r = subprocess.run(["git", *args], cwd=str(cwd), text=True, encoding="utf-8",
                       errors="replace", stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                       env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})
    return r.stdout.strip() if r.returncode == 0 else ""


def in_progress(path):
    """'rebase' or 'merge' when `path` has one standing, else None: a
    conflict forge-save left for the step of a conflict (the cutover
    plan, R6.02), or one the user began by hand. Read from git's own
    marks (rebase-merge, rebase-apply, MERGE_HEAD), nothing of the
    forge's."""
    for mark in ("rebase-merge", "rebase-apply"):
        p = git_out(["rev-parse", "--git-path", mark], path)
        if p and (Path(path) / p).exists():
            return "rebase"
    if git(["rev-parse", "--verify", "--quiet", "MERGE_HEAD"], path).returncode == 0:
        return "merge"
    return None


def conflicted(path):
    """The files in conflict, as git lists them."""
    out = git_out(["diff", "--name-only", "--diff-filter=U"], path)
    return out.splitlines() if out else []


def _first_line(text):
    """The first line of what git said, or that it said nothing."""
    for line in (text or "").splitlines():
        if line.strip():
            return line.strip()
    return "git gave no reason"


def remote_state(path):
    """The branch of `path` against its origin after a fetch: one of
    'up to date', 'behind N', 'ahead N', 'diverged (ahead N, behind M)',
    'no upstream', 'unreachable - <git's reason>', 'no origin'
    (POS.1490). A state is said only of an origin that was reached,
    never computed from what an earlier fetch left on disk: where the
    fetch fails, the origin is asked for the branch, and git's exit 2,
    the origin reached and without such a branch, is 'no upstream';
    anything else is 'unreachable' with the first line of git's error
    (issue 14). The fetch changes nothing in the working tree. Shared
    by forge-status (--remote), forge-pull, forge-migrate and
    forge-save."""
    if not git_out(["remote", "get-url", "origin"], path):
        return "no origin"
    branch = git_out(["rev-parse", "--abbrev-ref", "HEAD"], path)
    if not branch or branch == "HEAD":
        return "no upstream"
    fetched = git(["fetch", "origin", branch], path)
    if fetched.returncode != 0:
        asked = git(["ls-remote", "--exit-code", "origin", f"refs/heads/{branch}"], path)
        if asked.returncode == 2:
            return "no upstream"
        return "unreachable - " + _first_line(fetched.stdout or asked.stdout)
    counts = git_out(["rev-list", "--left-right", "--count", f"HEAD...origin/{branch}"], path)
    if not counts:
        return "no upstream"
    ahead, behind = (int(x) for x in counts.split())
    if ahead and behind:
        return f"diverged (ahead {ahead}, behind {behind})"
    if behind:
        return f"behind {behind}"
    if ahead:
        return f"ahead {ahead}"
    return "up to date"


def fetch_tags(path):
    """Fetch every tag of the origin into `path`: (new tags, git's
    reason or None). git's own following of tags brings a tag only with
    the commits a fetch downloads, so a tag made at the origin on a
    commit the clone already has, a release tagged on GitHub, never
    arrives without it. An existing tag is never moved or deleted: one
    that points elsewhere at the origin is refused by git and its
    reason returned. Used by forge-pull."""
    before = set(git_out(["tag", "-l"], path).split())
    fetched = git(["fetch", "--tags", "origin"], path)
    after = set(git_out(["tag", "-l"], path).split())
    reason = None if fetched.returncode == 0 else _first_line(fetched.stdout)
    return sorted(after - before), reason


def main_state(path):
    """The branch of `path` against the origin's main after a fetch of
    it, for a repository that is on another branch: 'ahead N, behind M',
    the commits the branch has that main lacks and those main has that
    the branch lacks, which is what a merge into main will meet. None
    on main itself, on no branch and without an origin, where there is
    nothing to say; 'could not be read - <git's reason>' where the
    origin's main was not reached, a state being said only of an origin
    just seen, as in remote_state. The fetch changes nothing in the
    working tree. Used by forge-status (--remote)."""
    if not git_out(["remote", "get-url", "origin"], path):
        return None
    branch = git_out(["rev-parse", "--abbrev-ref", "HEAD"], path)
    if not branch or branch in ("HEAD", "main"):
        return None
    fetched = git(["fetch", "origin", "main"], path)
    if fetched.returncode != 0:
        return "could not be read - " + _first_line(fetched.stdout)
    counts = git_out(["rev-list", "--left-right", "--count", "HEAD...origin/main"], path)
    if not counts:
        return None
    ahead, behind = (int(x) for x in counts.split())
    return f"ahead {ahead}, behind {behind}"


_GITHUB_QUERY = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) {
    owner { login }
    pullRequests(states: OPEN, first: 20, orderBy: {field: CREATED_AT, direction: DESC}) {
      totalCount
      nodes { number title createdAt changedFiles author { login }
        commits(last: 1) { nodes { commit { statusCheckRollup { state } } } } }
    }
    issues(states: OPEN, first: 20, orderBy: {field: CREATED_AT, direction: DESC}) {
      totalCount
      nodes { number title createdAt author { login } }
    }
    discussions(first: 50, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes { number title createdAt closed author { login }
        comments(first: 50) { totalCount nodes { author { login }
          replies(first: 50) { totalCount nodes { author { login } } } } } }
    }
  }
}
"""


_GITHUB_ORIGIN = re.compile(r"github\.com[:/]([^/]+)/([^/]+?)(?:\.git)?/?$")


def github_origin(path):
    """The origin of the repository at `path` as (owner, name, origin):
    owner and name are None where the origin is not on GitHub, the
    origin is the address as git gives it, empty where there is none.
    The one place an address of GitHub is read; the scripts carry
    none."""
    origin = git_out(["remote", "get-url", "origin"], path)
    m = _GITHUB_ORIGIN.search(origin)
    return (m.group(1), m.group(2), origin) if m else (None, None, origin)


def gh_graphql(query, variables, cwd):
    """One GraphQL request to GitHub through gh, as (answer, said). The
    request is handed to gh on standard input as JSON, so that every
    variable keeps its type and no text meets the command line.
    `answer` is what gh printed, parsed, or None where it printed
    nothing that parses. `said` is None where gh ended well and
    otherwise why it did not, in its own first line: no gh on PATH, no
    login, no network, or an error of GitHub's, beside which the
    answer may still carry what GitHub returned. Shared by
    `github_waiting` and forge-github."""
    import json
    gh = shutil.which("gh")
    if not gh:
        return None, "gh not on PATH"
    r = subprocess.run([gh, "api", "graphql", "--input", "-"],
                       input=json.dumps({"query": query, "variables": variables}),
                       cwd=str(cwd), text=True, encoding="utf-8", errors="replace",
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        answer = json.loads(r.stdout)
    except ValueError:
        answer = None
    if r.returncode == 0:
        return answer, None
    lines = ((r.stderr or "") + "\n" + (r.stdout or "")).splitlines()
    return answer, next((l.strip() for l in lines if l.strip()), "gh failed")


def gh_rest(path, cwd):
    """One reading of GitHub's REST API through gh, as (text, said):
    what gh printed for the path, as it stands, and None; or None and
    why gh did not end well, in its own first line. For what GraphQL
    does not give, the log of a job. Reads only: no method but GET is
    ever asked for."""
    gh = shutil.which("gh")
    if not gh:
        return None, "gh not on PATH"
    r = subprocess.run([gh, "api", path], cwd=str(cwd), text=True, encoding="utf-8",
                       errors="replace", stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if r.returncode == 0:
        return r.stdout, None
    lines = ((r.stderr or "") + "\n" + (r.stdout or "")).splitlines()
    return None, next((l.strip() for l in lines if l.strip()), "gh failed")


def gh_rest_send(path, payload, cwd):
    """One write to GitHub's REST API through gh, a POST, as (answer,
    said) in the way of `gh_graphql`: the payload is handed to gh on
    standard input as JSON, so that no text meets the command line;
    `answer` is what gh printed, parsed, or None; `said` is None where
    gh ended well and otherwise why it did not, in its own first line.
    For what GraphQL cannot write, a release; used by forge-github
    alone."""
    import json
    gh = shutil.which("gh")
    if not gh:
        return None, "gh not on PATH"
    r = subprocess.run([gh, "api", path, "--method", "POST", "--input", "-"],
                       input=json.dumps(payload),
                       cwd=str(cwd), text=True, encoding="utf-8", errors="replace",
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    try:
        answer = json.loads(r.stdout)
    except ValueError:
        answer = None
    if r.returncode == 0:
        return answer, None
    lines = ((r.stderr or "") + "\n" + (r.stdout or "")).splitlines()
    return answer, next((l.strip() for l in lines if l.strip()), "gh failed")


_ACCOUNT_QUERY = "query { viewer { login name databaseId } }"

_PERMISSION_QUERY = """
query($owner: String!, $name: String!) {
  repository(owner: $owner, name: $name) { viewerPermission }
}"""

_REPOSITORIES_QUERY = """
query {
  viewer {
    repositories(first: 100, orderBy: {field: PUSHED_AT, direction: DESC},
                 affiliations: [OWNER, COLLABORATOR, ORGANIZATION_MEMBER],
                 ownerAffiliations: [OWNER, COLLABORATOR, ORGANIZATION_MEMBER]) {
      totalCount
      nodes { nameWithOwner url pushedAt isPrivate viewerPermission }
    }
  }
}"""

# The permissions of GitHub that let an account push.
WRITING = ("ADMIN", "MAINTAIN", "WRITE")


def github_account(cwd):
    """The account gh is logged in to on github.com, as (account,
    said): `account` holds its `login`, its `name` (empty where the
    account has none) and its `noreply` address,
    `<number>+<login>@users.noreply.github.com`, composed as GitHub
    documents it from the account's number and login; `said` is None,
    or why it could not be read, in gh's own first line - no gh, no
    login, no network - and the account is then None. Reads only."""
    answer, said = gh_graphql(_ACCOUNT_QUERY, {}, cwd)
    if said:
        return None, said
    try:
        viewer = answer["data"]["viewer"]
        login, number = viewer["login"], viewer["databaseId"]
    except (KeyError, TypeError):
        return None, "gh answered with something that is not the account"
    return {"login": login, "name": viewer.get("name") or "",
            "noreply": f"{number}+{login}@users.noreply.github.com"}, None


def github_permission(owner, name, cwd):
    """What the account gh is logged in to may do in the repository
    `owner/name`, as (word, said): GitHub's own word (ADMIN, MAINTAIN,
    WRITE, TRIAGE, READ), empty where it gives none; the words of
    WRITING let it push. `said` as in `github_account`."""
    answer, said = gh_graphql(_PERMISSION_QUERY, {"owner": owner, "name": name}, cwd)
    if said:
        return None, said
    try:
        repo = answer["data"]["repository"]
    except (KeyError, TypeError):
        return None, "gh answered with something that is not the repository"
    if repo is None:
        return None, f"gh sees no repository {owner}/{name}"
    return repo.get("viewerPermission") or "", None


def github_repositories(cwd):
    """The repositories the account gh is logged in to reaches, its
    own, those it collaborates on and those of its organisations, as
    (repositories, total, said): the hundred pushed to last, the most
    recent first, each with `nameWithOwner`, `url`, `pushedAt`,
    `isPrivate` and `viewerPermission`; `total` is GitHub's count of
    them all, so that the caller says how many it does not list.
    `said` as in `github_account`, the list then empty."""
    answer, said = gh_graphql(_REPOSITORIES_QUERY, {}, cwd)
    if said:
        return [], 0, said
    try:
        found = answer["data"]["viewer"]["repositories"]
        return [n for n in found["nodes"] if n], found["totalCount"], None
    except (KeyError, TypeError):
        return [], 0, "gh answered with something that is not the list of repositories"


# How GitHub's state of what it ran on a commit is said (POS.2070).
_CI_WORDS = {"SUCCESS": "passing", "FAILURE": "failing", "ERROR": "failing",
                "PENDING": "running", "EXPECTED": "running"}


def github_waiting(path):
    """What waits on GitHub outside git for the repository at `path`
    (POS.1970): a list of lines, the first the counts, then one line
    per open pull request, per open issue and per unanswered
    discussion - an open discussion opened by someone other than the
    repository's owner that carries no comment or reply by the owner;
    a closed one does not wait. The counts of the pull requests and of
    the issues are GitHub's own; the newest twenty of each are listed
    and a line after them says how many older ones are not. The
    discussions are the fifty last updated, each read to its first
    fifty comments and their first fifty replies, and what lies beyond
    is said, never passed in silence: a last line with the count of
    the discussions not read, and at an unanswered discussion that its
    later comments were not read.
    Read through gh in one GraphQL query. Whatever keeps it from
    reading - no gh on PATH, an origin that is not GitHub, no login,
    no network - gives one line saying so, in gh's own words where it
    has them; the caller goes on (SOL.0910)."""
    if not shutil.which("gh"):
        return ["could not read: gh not on PATH"]
    owner, name, origin = github_origin(path)
    if not owner:
        return [f"could not read: the origin is not on GitHub ({origin or 'no origin'})"]
    answer, said = gh_graphql(_GITHUB_QUERY, {"owner": owner, "name": name}, path)
    if said:
        return [f"could not read: {said}"]
    try:
        repo = answer["data"]["repository"]
    except (KeyError, TypeError):
        return ["could not read: gh answered with something that is not the repository"]
    if repo is None:
        return [f"could not read: gh sees no repository {owner}/{name}"]
    login = (repo.get("owner") or {}).get("login")
    prs = repo["pullRequests"]["nodes"]
    open_prs = repo["pullRequests"]["totalCount"]
    issues = repo["issues"]["nodes"]
    open_issues = repo["issues"]["totalCount"]
    unanswered = []
    for d in repo["discussions"]["nodes"]:
        if d.get("closed") or (d.get("author") or {}).get("login") == login:
            continue
        answered = any((c.get("author") or {}).get("login") == login
                       or any((x.get("author") or {}).get("login") == login
                              for x in c["replies"]["nodes"])
                       for c in d["comments"]["nodes"])
        if not answered:
            unanswered.append(d)
    lines = [f"{open_prs} pull request(s) open, {open_issues} issue(s) open, "
             f"{len(unanswered)} discussion(s) unanswered"]
    for x in prs:
        last = ((x.get("commits") or {}).get("nodes") or [{}])[-1]
        state = ((last.get("commit") or {}).get("statusCheckRollup") or {}).get("state")
        lines.append(f"#{x['number']} pull request \"{x['title']}\" by {(x.get('author') or {}).get('login', '?')}, "
                     f"{x['createdAt'][:10]}, {x['changedFiles']} file(s)"
                     + (f", ci {_CI_WORDS.get(state, state.lower())}" if state else ""))
    if open_prs > len(prs):
        lines.append(f"and {open_prs - len(prs)} older pull request(s), not listed")
    for x in issues:
        lines.append(f"#{x['number']} issue \"{x['title']}\" by {(x.get('author') or {}).get('login', '?')}, "
                     f"{x['createdAt'][:10]}")
    if open_issues > len(issues):
        lines.append(f"and {open_issues - len(issues)} older issue(s), not listed")
    for x in unanswered:
        comments = x["comments"]
        cut = (comments.get("totalCount", 0) > len(comments["nodes"])
               or any(c["replies"].get("totalCount", 0) > len(c["replies"]["nodes"]) for c in comments["nodes"]))
        lines.append(f"#{x['number']} discussion \"{x['title']}\" by {(x.get('author') or {}).get('login', '?')}, "
                     f"{x['createdAt'][:10]}" + (", its later comments not read" if cut else ""))
    read = len(repo["discussions"]["nodes"])
    if repo["discussions"].get("totalCount", read) > read:
        lines.append(f"and {repo['discussions']['totalCount'] - read} discussion(s) updated longer ago, not read")
    return lines


_CI_QUERY = """
query($owner: String!, $name: String!, $oid: GitObjectID!) {
  repository(owner: $owner, name: $name) {
    object(oid: $oid) {
      ... on Commit {
        statusCheckRollup {
          contexts(first: 100) {
            nodes {
              __typename
              ... on CheckRun {
                name status conclusion databaseId
                checkSuite { workflowRun { workflow { name } } }
                steps(first: 100) { nodes { name conclusion } }
                annotations(first: 20) { nodes { annotationLevel message } }
              }
              ... on StatusContext { context state description }
            }
          }
        }
      }
    }
  }
}
"""

# The ends of a job that are a failure; cancelled, skipped and neutral
# are not.
_FAILED = {"FAILURE", "ERROR", "TIMED_OUT", "STARTUP_FAILURE", "ACTION_REQUIRED"}
_LOG_STAMP = re.compile(r"^﻿?\d{4}-\d\d-\d\dT[\d:.]+Z ")


def log_failure(text):
    """The part of a job's log that says what failed: the lines of
    pytest's short summary where the log has one, down to the sum of
    the run; else the lines GitHub marks as errors. The time stamps of
    the log are dropped."""
    lines = [_LOG_STAMP.sub("", l).rstrip() for l in (text or "").splitlines()]
    start = next((i for i, l in enumerate(lines) if "short test summary info" in l), None)
    if start is None:
        return [l[len("##[error]"):].strip() for l in lines if l.startswith("##[error]")]
    said = []
    for l in lines[start + 1:]:
        if l.startswith("##["):
            break
        if l.strip():
            said.append(l)
    return said


def _job(node):
    """One thing GitHub ran on a commit, a job of a workflow or a
    status another service reported, as (name, state, step): the state
    is 'failed', 'running' or 'done', the step the one a failed job
    stopped at where GitHub names it. A job is named with its
    workflow."""
    if node.get("__typename") == "CheckRun":
        workflow = (((node.get("checkSuite") or {}).get("workflowRun") or {}).get("workflow") or {}).get("name")
        name = f"{workflow} / {node.get('name')}" if workflow else str(node.get("name"))
        if node.get("status") != "COMPLETED":
            return name, "running", None
        if node.get("conclusion") not in _FAILED:
            return name, "done", None
        steps = (node.get("steps") or {}).get("nodes") or []
        return name, "failed", next((s.get("name") for s in steps if s.get("conclusion") in _FAILED), None)
    state = node.get("state")
    return (str(node.get("context")),
            "failed" if state in _FAILED else "running" if state in ("PENDING", "EXPECTED") else "done", None)


def _what_failed(node, owner, name, cwd):
    """What a failed job says of its failure, as lines: what GitHub
    noted at the job where that is more than the exit code of a
    command; else the part of the job's log that says it
    (`log_failure`); else the note of the exit code, or a status's own
    description."""
    notes = [a.get("message") or "" for a in ((node.get("annotations") or {}).get("nodes") or [])
             if a.get("annotationLevel") == "FAILURE"]
    telling = [n for n in notes if n.strip() and not n.startswith("Process completed with exit code")]
    if not telling and node.get("databaseId"):
        text, _ = gh_rest(f"repos/{owner}/{name}/actions/jobs/{node['databaseId']}/logs", cwd)
        said = log_failure(text)
        if said:
            return said
    return [l.strip() for n in (telling or notes or [node.get("description") or ""])
            for l in n.splitlines() if l.strip()]


def github_ci(path, sha):
    """How what GitHub ran on the commit `sha` of the repository at
    `path` ended (POS.2070), as (word, lines). The word is 'passing',
    'failing', 'running' (a job has not ended yet), 'none' (GitHub ran
    nothing on the commit, or does not have it) or 'unread'. The first
    line says the word, the commit and the counts; under a failing or
    a running word every failed job follows, with its workflow and the
    step it stopped at, and below it, indented, what says why
    (`_what_failed`). 'none' has no line; 'unread' has the one line
    saying what kept it from reading, as `github_waiting` says it.
    Everything GitHub ran on the commit is read, what it calls the
    checks of the commit: a deployment as much as a test, a status of
    another service as much as a job."""
    if not shutil.which("gh"):
        return "unread", ["could not read: gh not on PATH"]
    owner, name, origin = github_origin(path)
    if not owner:
        return "unread", [f"could not read: the origin is not on GitHub ({origin or 'no origin'})"]
    answer, said = gh_graphql(_CI_QUERY, {"owner": owner, "name": name, "oid": sha}, path)
    if said:
        return "unread", [f"could not read: {said}"]
    try:
        commit = answer["data"]["repository"]["object"]
    except (KeyError, TypeError):
        return "unread", ["could not read: gh answered with something that is not the commit"]
    nodes = ((((commit or {}).get("statusCheckRollup") or {}).get("contexts") or {}).get("nodes")) or []
    if not nodes:
        return "none", []
    jobs = [(node, *_job(node)) for node in nodes]
    failed = [j for j in jobs if j[2] == "failed"]
    running = sum(1 for j in jobs if j[2] == "running")
    at, total = f"at {sha[:7]}", len(jobs)
    if running:
        word = "running"
        lines = [f"running {at}, {total - running} of {total} job(s) ended"
                 + (f", {len(failed)} failed" if failed else "")]
    elif failed:
        word, lines = "failing", [f"failing {at}, {len(failed)} of {total} job(s)"]
    else:
        word, lines = "passing", [f"passing {at}, {total} job(s)"]
    for node, job, _, step in failed:
        lines.append(f"{job}: failed" + (f" at \"{step}\"" if step else ""))
        lines += ["  " + l for l in _what_failed(node, owner, name, path)]
    return word, lines


# The registration /setup makes in the global git configuration, once
# per machine (SOL.0740): the keys with the values they must carry.
# `rerere.enabled` is a convenience and is never reported missing.
REGISTRATION = (
    ("merge.ours.driver", "true"),
    ("rebase.backend", "merge"),
    ("merge.renormalize", "true"),
)


def _unquote(path):
    """A path as git prints it in --show-origin: C-quoted when it holds
    a backslash, a quote or a byte beyond ASCII ("C:\\\\Users\\\\..."),
    plain otherwise."""
    if not (len(path) >= 2 and path[0] == path[-1] == '"'):
        return path
    body, out, i = path[1:-1], bytearray(), 0
    while i < len(body):
        if body[i] == "\\" and i + 1 < len(body):
            if re.match(r"[0-7]{3}", body[i + 1:i + 4]):
                out.append(int(body[i + 1:i + 4], 8))
                i += 4
                continue
            out += {"n": b"\n", "t": b"\t"}.get(body[i + 1], body[i + 1].encode())
            i += 2
            continue
        out += body[i].encode()
        i += 1
    return out.decode("utf-8", "replace")


def global_config_files():
    """The files of the global git configuration as git itself reads
    them, the global file first and then every file it includes; empty
    when there is none yet. The forge never names the file by a path of
    its own: git decides where it lies (HOME, HOMEDRIVE and HOMEPATH,
    GIT_CONFIG_GLOBAL), and it may differ from place to place."""
    listing = git_out(["config", "--global", "--list", "--show-origin"], ENGINE_ROOT)
    files = []
    for line in listing.splitlines():
        m = re.match(r"^file:(.+?)\t", line)
        if m:
            f = _unquote(m.group(1))
            if f not in files:
                files.append(f)
    return files


def registration_state():
    """The registration of the merge driver `ours` and the settings it
    needs in the global git configuration: the keys of REGISTRATION
    that are absent or carry another value. An unregistered clone
    silently falls back to a conflict on the derived files, so
    forge-status reports it (SOL.0740)."""
    return [key for key, value in REGISTRATION
            if git_out(["config", "--global", "--get", key], ENGINE_ROOT) != value]


def project_path(project):
    """The directory of a project: `projects/<slug>` for a bare word,
    the directory itself for a path (one with a separator, or an
    absolute one), taken as given. 'forge' is the forge's own project,
    `projects/forge`, like any other slug; the commands of git read
    the word as the whole through `forge_repos`."""
    if is_path(project):
        # abspath first: on Python 3.8 for Windows, resolve() leaves a
        # relative path of a directory that does not exist relative
        return Path(os.path.abspath(project)).resolve()
    return ENGINE_ROOT / "projects" / project


def is_path(project):
    """Whether `project` names a directory rather than a slug: it is
    absolute or carries a separator (`./x` counts, as written)."""
    return Path(project).is_absolute() or "/" in str(project) or "\\" in str(project)


def project_label(project):
    """How a report or a message names the target: `projects/<slug>`
    for a slug, the path as it was given for a path."""
    return str(project) if is_path(project) else f"projects/{project}"


def project_file(path):
    """The project file of the project at `path` (SOL.0670, POS.1590):
    a dict with project, kind, language, fixture and shape. `shape` is
    'current' when project.md exists, 'before the migration' when
    only a hand-kept ledger.md carries the header (its kind and
    language are read then, one release back tolerated), 'none' when
    the directory has neither. Kind defaults to thought, language to
    en (POS.0960, POS.0060). The one reader of the file."""
    path = Path(path)
    info = {"project": path.name, "kind": "thought", "language": "en", "fixture": False, "shape": "none"}
    src = None
    if (path / "project.md").exists():
        src, info["shape"] = path / "project.md", "current"
    elif (path / "ledger.md").exists():
        src, info["shape"] = path / "ledger.md", "before the migration"
    if src is None:
        return info
    text = src.read_text(encoding="utf-8", errors="replace")
    front = text.split("\n---", 2)[0] if text.startswith("---") else ""
    for key in ("project", "kind", "language", "fixture"):
        m = re.search(r"^" + key + r":\s*([^#\n]*)", front, re.M)
        if m and m.group(1).strip():
            value = m.group(1).strip().strip('"').strip("'")
            info[key] = (value.lower() == "true") if key == "fixture" else value
    return info


def repo_label(path):
    """How the commands of git name a project's repository: its
    directory's name, the forge's own project as `forge (project)` so
    that it is told from `forge (engine)`."""
    path = Path(path)
    return "forge (project)" if path.resolve() == (ENGINE_ROOT / "projects" / "forge").resolve() else path.name


def forge_repos():
    """What the word `forge` names in the commands of git (POS.1980):
    the engine, and the forge's own project beside it where it is
    cloned as a repository of its own, as (name, path) pairs, the
    engine first. Before the cut the project lies inside the engine's
    repository and the engine alone is named."""
    repos = [("forge (engine)", ENGINE_ROOT)]
    proj = ENGINE_ROOT / "projects" / "forge"
    if proj.is_dir() and own_repo(proj):
        repos.append((repo_label(proj), proj))
    return repos


def repos_to_visit(slug, strict_message=None):
    """The repositories a bare or a slug-form command visits, as
    (name, path) pairs, the engine first. `forge`: what `forge_repos`
    names. Another slug or a path: the one project, which must exist
    and be a repository (the message for the second case is
    strict_message, with {slug} inside), named as its project file
    names it. Bare: the engine and every project that is a repository
    of its own, the forge's own project among them; a directory the
    engine tracks is the engine's and passed over in silence, the
    others reported and skipped."""
    if slug == "forge":
        return forge_repos()
    if slug:
        path = project_path(slug)
        if not path.exists():
            fail(f"Project '{slug}' not found ({path} does not exist).")
        if not own_repo(path):
            fail((strict_message or "Project '{slug}' is not a repository.").format(slug=slug))
        return [(project_file(path)["project"], path)]
    repos = [("forge (engine)", ENGINE_ROOT)]
    projects = ENGINE_ROOT / "projects"
    if projects.is_dir():
        for d in sorted(p for p in projects.iterdir() if p.is_dir()):
            if own_repo(d):
                repos.append((repo_label(d), d))
            elif not inside_engine(d):
                say(f"{d.name:<20} not under git - skipped", "grey")
    return repos


def label(name, text):
    return f"{name:<20} {text}"
