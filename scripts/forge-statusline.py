#!/usr/bin/env python3
"""
forge-statusline.py - print the forge's status line for Claude Code,
or switch it on or off in a user's own settings (POS.2090).

SYNOPSIS
    python scripts/forge-statusline.py            # the status line itself: Claude Code's JSON on stdin
    python scripts/forge-statusline.py --on [--replace] [--settings <file>]
    python scripts/forge-statusline.py --off [--settings <file>]

WHAT IT DOES
    Writes: its cache files in the system temp directory; with --on or
    --off the status line in the user's settings file.

    Claude Code runs it at every refresh with the session's JSON on
    stdin and shows what it prints, two lines:
      1. where the session is: the project last named in /forge or
         /thread and the session's name; the thread taken up with
         /thread <ID> while it is open, else the count of the project's
         open threads with the high and the blocking among them; the
         model and its effort, the context, the prompt cache and the
         rate limits.
      2. what is unsaved: the engine with its last tag and the commits
         since, the forge's own project where it is cloned, and the
         other projects that have changes, commits not pushed or
         commits not pulled.

    The project and the thread are read from the commands the
    principal typed, as the session's transcript (`transcript_path`)
    holds them; that shape is Claude Code's own and not documented, so
    a change of it leaves the project out, never the line. Reads only:
    no network, no write but its cache files in the system temp
    directory; git and the threads are read at most once in
    CACHE_SECONDS, the transcript only where it grew.

    An optional piece, offered by /setup and never in the shared
    settings: switched on and off in the user's own settings, the
    engine's .claude/settings.local.json unless --settings names
    another file.
    A status line of his own is never replaced without --replace, and
    --off removes the forge's only. Run without arguments, it is the
    status line itself.

WHAT IT NEEDS
    Python 3.8 or newer; git on PATH. `forge_docs.py`, `forge_repos.py`
    and `forge_tools.py` beside it.

EXAMPLES
    python scripts/forge-statusline.py --on              # switch it on
    python scripts/forge-statusline.py --on --replace    # over a status line of his own, said back
    python scripts/forge-statusline.py --off             # switch it off
"""
import json
import locale
import re
import sys
import tempfile
import time
from pathlib import Path

from forge_docs import first_sentence, thread_files
from forge_repos import ENGINE_ROOT, git_out, own_repo
from forge_tools import parser

CACHE_SECONDS = 15
TAIL_BYTES = 256 * 1024
PROJECTS = ENGINE_ROOT / "projects"
CMD_RX = re.compile(r"<command-name>/(forge|thread)</command-name>.{0,300}?<command-args>([^<]*)</command-args>")
SLUG_RX = re.compile(r"^[a-z0-9][\w-]*$")
THREAD_RX = re.compile(r"^THR\.\d{4,5}$")

R, DIM, B = "\033[0m", "\033[2m", "\033[1m"
GRN, YEL, RED, CYA, MAG = "\033[32m", "\033[33m", "\033[31m", "\033[36m", "\033[35m"
SEP = f" {DIM}│{R} "


def col(pct, warn, bad):
    return RED if pct >= bad else YEL if pct >= warn else GRN


def tok(n):
    if n is None:
        return "?"
    return f"{n / 1e6:.2f}M" if n >= 1e6 else f"{n / 1e3:.0f}k" if n >= 1e3 else str(n)


def left(epoch):
    d = int(epoch - time.time())
    if d <= 0:
        return "0m"
    return f"{d // 3600}h{d % 3600 // 60:02d}m" if d >= 3600 else f"{d // 60}m"


def short(text, n):
    return text if len(text) <= n else text[:n - 1].rstrip() + "…"


def temp(name):
    safe = re.sub(r"[^\w-]", "", name)   # outside the f-string: Python before 3.12 refuses a backslash inside its braces
    return Path(tempfile.gettempdir()) / f"forge-statusline-{safe}.json"


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def store(path, data):
    try:
        path.write_text(json.dumps(data), encoding="utf-8")
    except Exception:
        pass


def cached(name, make):
    """What `make` returns, kept in a temp file for CACHE_SECONDS."""
    f = temp(name)
    try:
        if time.time() - f.stat().st_mtime < CACHE_SECONDS:
            v = load(f)
            if v is not None:
                return v
    except OSError:
        pass
    v = make()
    store(f, v)
    return v


# --- where the session is

def focus(text, slug, thread, projects):
    """(slug, thread) after the /forge and /thread commands typed in
    `text`, in their order: a word naming a directory of `projects` is
    the project, and a new project lets the thread go; /thread with a
    thread ID takes that thread up, /thread without one lets it go."""
    for m in CMD_RX.finditer(text):
        words = m.group(2).split()
        named = next((w for w in words if SLUG_RX.match(w) and (projects / w).is_dir()), None)
        if named and named != slug:
            slug, thread = named, None
        if m.group(1) == "thread":
            thread = next((w for w in words if THREAD_RX.match(w)), None)
    return slug, thread


def session_focus(d):
    """(slug, thread) of this session, its transcript read from where
    the last refresh stopped; the first read takes its tail only."""
    tp, sid = d.get("transcript_path"), d.get("session_id")
    if not tp or not sid:
        return None, None
    try:
        size = Path(tp).stat().st_size
    except OSError:
        return None, None
    cf = temp(sid)
    c = load(cf) or {}
    if c.get("offset", 0) > size:   # another transcript under the same id
        c = {}
    slug, thread = c.get("slug"), c.get("thread")
    start = c["offset"] if "offset" in c else max(0, size - TAIL_BYTES)
    if size > start:
        try:
            with open(tp, "rb") as f:
                f.seek(start)
                chunk = f.read(size - start)
        except OSError:
            return slug, thread
        end = chunk.rfind(b"\n") + 1
        slug, thread = focus(chunk[:end].decode("utf-8", "replace"), slug, thread, PROJECTS)
        store(cf, {"offset": start + end, "slug": slug, "thread": thread})
    return slug, thread


def threads(project):
    """The open threads of a project: their count, the high and the
    blocking among them, and the first sentence of each."""
    ts = [t for t in thread_files(project) if t["status"] == "open"]
    return {"open": len(ts), "high": sum(t["priority"] == "high" for t in ts),
            "blocking": sum(bool(t["blocks"]) for t in ts),
            "titles": {t["id"]: first_sentence(t["text"]) for t in ts}}


def line_session(d):
    slug, thread = session_focus(d)
    name = d.get("session_name")
    seg = [f"{MAG}{B}⚒ {slug or 'FORGE'}{R}" + (f" {B}· {name}{R}" if name else "")]
    if slug:
        t = cached(f"threads-{slug}", lambda: threads(PROJECTS / slug))
        if thread and thread in t["titles"]:
            seg.append(f"{CYA}{B}{thread}{R} {short(t['titles'][thread], 40)}")
        else:
            seg.append(f"threads {B}{t['open']}{R}" + (f" {RED}{t['high']} high{R}" if t["high"] else "")
                       + (f" {YEL}{t['blocking']} blocking{R}" if t["blocking"] else ""))
    m = d.get("model") or {}
    mods = [x for x in [(d.get("effort") or {}).get("level"),
                        "fast" if d.get("fast_mode") else None,
                        "think" if (d.get("thinking") or {}).get("enabled") else None] if x]
    seg.append(f"{B}{m.get('display_name') or m.get('id') or '?'}{R}" + (f" {DIM}{' '.join(mods)}{R}" if mods else ""))
    cw = d.get("context_window") or {}
    pct = cw.get("used_percentage")
    if pct is not None:
        n = int(round(pct / 10))
        c = col(pct, 50, 80)
        seg.append(f"ctx {c}{'▓' * n}{DIM}{'░' * (10 - n)}{R} {c}{pct:.0f}%{R}")
    pc = d.get("prompt_cache") or {}
    if pc.get("hit_ratio") is not None:
        hr = pc["hit_ratio"] * 100
        warm = (f"{GRN}warm {left(pc['expires_at'])}{R}" if pc.get("warm") and pc.get("expires_at")
                else f"{RED}cold{R}" + (f" {DIM}+{tok(pc.get('recache_tokens_if_cold'))}{R}" if pc.get("recache_tokens_if_cold") else ""))
        miss = f" {YEL}{pc['misses']} miss{R}" if pc.get("misses") else ""
        seg.append(f"cache {col(100 - hr, 20, 50)}{hr:.0f}%{R} {warm}{miss}")
    rl = d.get("rate_limits") or {}
    parts = []
    for key, label in (("five_hour", "5h"), ("seven_day", "7d")):
        x = rl.get(key) or {}
        if x.get("used_percentage") is not None:
            p = x["used_percentage"]
            parts.append(f"{label} {col(p, 60, 85)}{p:.0f}%{R}")
    if parts:
        seg.append(" ".join(parts))
    return SEP.join(seg)


# --- what is unsaved

def repo(path):
    """Branch, changed files, ahead and behind of a repository of its
    own; None for anything else."""
    if not path.is_dir() or not own_repo(path):
        return None
    d = {"branch": "?", "dirty": 0, "ahead": 0, "behind": 0, "upstream": False}
    for line in git_out(["status", "--porcelain=v2", "--branch"], path).splitlines():
        if line.startswith("# branch.head "):
            d["branch"] = line.split(" ", 2)[2]
        elif line.startswith("# branch.ab "):
            m = re.search(r"\+(\d+) -(\d+)", line)
            if m:
                d["ahead"], d["behind"], d["upstream"] = int(m.group(1)), int(m.group(2)), True
        elif line and not line.startswith("#"):
            d["dirty"] += 1
    return d


def git_state():
    g = {"engine": repo(ENGINE_ROOT), "forge": repo(PROJECTS / "forge"), "others": []}
    tag = git_out(["describe", "--tags", "--abbrev=0"], ENGINE_ROOT)
    if tag:
        n = git_out(["rev-list", "--count", f"{tag}..HEAD"], ENGINE_ROOT)
        g["tag"], g["since"] = tag, int(n) if n.isdigit() else 0
    if PROJECTS.is_dir():
        for p in sorted(PROJECTS.iterdir()):
            if p.is_dir() and p.name != "forge":
                r = repo(p)
                if r and (r["dirty"] or r["ahead"] or r["behind"]):
                    g["others"].append([p.name, r["dirty"], r["ahead"], r["behind"]])
    return g


def repo_seg(name, r, extra=""):
    br = r["branch"] if r["branch"] == "main" else f"{YEL}{r['branch']}{R}"
    st = f"{GRN}✓{R}" if not r["dirty"] else f"{YEL}●{r['dirty']}{R}"
    ab = (f" {CYA}↑{r['ahead']}{R}" if r["ahead"] else "") + (f" {RED}↓{r['behind']}{R}" if r["behind"] else "")
    if not r["upstream"]:
        ab += f" {DIM}no upstream{R}"
    return f"{B}{name}{R} {br} {st}{ab}{extra}"


def line_git():
    g = cached("git", git_state)
    seg = []
    if g.get("engine"):
        rel = f" {DIM}{g['tag']}{R}" + (f"{YEL}+{g['since']}{R}" if g.get("since") else "") if g.get("tag") else ""
        seg.append(repo_seg("engine", g["engine"], rel))
    if g.get("forge"):
        seg.append(repo_seg("forge", g["forge"]))
    if g["others"]:
        seg.append(f"{DIM}projects{R} " + " ".join(
            n + (f"{YEL}●{dn}{R}" if dn else "") + (f"{CYA}↑{a}{R}" if a else "") + (f"{RED}↓{b}{R}" if b else "")
            for n, dn, a, b in g["others"]))
    else:
        seg.append(f"{DIM}projects{R} {GRN}✓{R}")
    return SEP.join(seg)


def read_input():
    """The session's JSON from stdin, UTF-8 and else the system's
    encoding; {} when there is none."""
    try:
        raw = sys.stdin.buffer.read()
        try:
            return json.loads(raw.decode("utf-8"))
        except UnicodeDecodeError:
            return json.loads(raw.decode(locale.getpreferredencoding(False), "replace"))
    except Exception:
        return {}


# --- switching it on and off

SETTINGS = ENGINE_ROOT / ".claude" / "settings.local.json"
OURS = "forge-statusline.py"


def switch(on, settings, replace=False):
    """Switch the forge's status line on or off in a user's own
    settings; a status line of his own is replaced only with
    `replace`, and said back (POS.2090). (exit code, what to say)."""
    try:
        data = json.loads(settings.read_text(encoding="utf-8")) if settings.exists() else {}
    except (OSError, ValueError) as e:
        return 1, f"{settings} cannot be read as JSON ({e}); left as it is."
    if not isinstance(data, dict):
        return 1, f"{settings} is not a JSON object; left as it is."
    current = data.get("statusLine")
    ours = isinstance(current, dict) and OURS in str(current.get("command", ""))
    theirs = current.get("command", current) if isinstance(current, dict) else current
    if current and not ours and not (on and replace):
        hint = " Run with --on --replace to put the forge's in its place." if on else ""
        return 1, f"A status line of your own stands in {settings}, left as it is: {theirs}.{hint}"
    if on and ours:
        return 0, "The forge's status line is already on."
    if not on and not current:
        return 0, "No status line is on."
    if on:
        script = Path(__file__).resolve().as_posix()
        data["statusLine"] = {"type": "command", "command": f'python "{script}"', "refreshInterval": 30}
    else:
        del data["statusLine"]
    settings.parent.mkdir(parents=True, exist_ok=True)
    settings.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    said = f" It replaced: {theirs}" if current and not ours else ""
    return 0, f"The forge's status line is {'on' if on else 'off'} in {settings}; it shows at the next refresh.{said}"


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    if len(sys.argv) > 1:
        ap = parser(__doc__)
        g = ap.add_mutually_exclusive_group(required=True)
        g.add_argument("--on", action="store_true", help="switch it on")
        g.add_argument("--off", action="store_true", help="switch it off")
        ap.add_argument("--replace", action="store_true", help="with --on: over a status line of your own")
        ap.add_argument("--settings", type=Path, default=SETTINGS, help="the settings file (default: the engine's .claude/settings.local.json)")
        a = ap.parse_args()
        if a.replace and not a.on:
            ap.error("--replace goes with --on")
        code, text = switch(a.on, a.settings, a.replace)
        print(text)
        sys.exit(code)
    d = read_input()
    for line in (line_session, line_git):
        try:
            print(line(d) if line is line_session else line())
        except Exception as e:   # a status line never goes blank on an error of its own
            print(f"forge status line: {line.__name__} failed: {type(e).__name__}: {e}")


if __name__ == "__main__":
    main()
