#!/usr/bin/env python3
"""
forge-cite.py - check that every web address a research note cites
opens, before the note is filed, or measure how far the notes of two
engines in a research bundle are independent. The one mitigation of
fabricated citations with a measured effect is to resolve the URL
(research of 2026-10-24, keeping the quality and currency of web
sources, F5); this script does that for the forge, so that nobody
checks fourteen links by hand.

SYNOPSIS
    python scripts/forge-cite.py <note.md | bundle-dir> [--timeout 20]
        [--out <report.md>]
    python scripts/forge-cite.py --independence <bundle-dir>

WHAT IT DOES
    Writes: nothing; with --out the report, to that file.

    1. Reads the note, or every *.md of a bundle directory, and collects
       every http(s) URL with the entry it stands in: the list item
       with its wrapped lines and the items nested under it, and for a
       URL in a nested item (`- URL:` under a numbered source) the
       item it is nested in, where the source's title stands.
    2. Opens each URL once (GET, a browser-like User-Agent, redirects
       followed, the time limit per URL) and classifies it:
         ok            2xx
         dead          404, 410: the page is gone or never existed
         unverifiable  401, 403, 429, a timeout or a network error: the
                       page refused or did not answer; not wrong, said so
         mismatch      an arXiv abstract page whose title shares too few
                       words with the note's entry: the ID points to
                       another paper, the mark of a fabricated citation
    3. Prints one line per URL and a count, and writes the same as a
       Markdown report to --out when given (the run folder under tmp/
       is the place). Exit 0 when nothing is dead or mismatched, 1
       otherwise; 2 on a usage error.

INDEPENDENCE (--independence <bundle-dir>)
    For every card of a research bundle that has a note from more than
    one engine, prints the URLs the notes share and the sentences they
    have in common, as counts, and a verdict: a second engine's note
    that shares most of its sources or a third of its sentences with
    the first engine's was written from it, not from the web (the run
    of 2026-10-24: four of six notes of one engine rewritten from the
    other's). The sentences counted are the longer ones (over sixty
    characters), so the card's own text quoted by both counts little.
    No network is touched.

WHAT IT DOES NOT DO
    It does not judge content, does not open paywalls, and does not
    check a quote against its page (the brief's later step). A 403 is
    the normal answer of a site that blocks bots and is never counted
    as a failure. Nothing is written into the note: the note is the
    agent's record; what the check finds goes into the synthesis
    (.claude/skills/research/SKILL.md, step 6).

WHAT IT NEEDS
    Python 3.8 or newer; the network, but for --independence, which
    touches none. `forge_tools.py` beside it.

EXAMPLES
    python scripts/forge-cite.py tmp/research/2026-10-24-trial/source-quality/antigravity.md
    python scripts/forge-cite.py projects/forge/research/2026-10-24-topic/ --out tmp/research/2026-10-24-topic/cite-report.md
"""

import html
import re
import socket
import sys
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from forge_tools import parser, say, utf8_console  # noqa: E402

URL = re.compile(r"https?://[^\s<>\[\]\"'`]+")
TRAIL = ".,;:!?]}'\""
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36 forge-cite")
STOP = {"the", "and", "for", "with", "from", "that", "this", "into", "over", "than",
        "when", "what", "how", "are", "its", "via", "not", "all", "our", "your", "their"}


ITEM = re.compile(r"^\s*(\d+\.|[-*])\s")


def indent(line):
    return len(line) - len(line.lstrip())


def stops(line):
    """A blank line or a heading ends an entry."""
    return not line.strip() or line.startswith("#")


def urls_of(text):
    """[(url, entry)] in order of appearance, each URL once; the entry is
    the list item the URL stands in, joined over its wrapped lines and
    with the items nested under it (a source's title, author and date
    are on the lines above its URL). Where the URL stands in a nested
    item, a source written as a numbered item with `- URL:` beneath it,
    the entry is the item it is nested in, so that the title is in it.
    Outside a list the entry is the line or the paragraph alone."""
    seen, out = set(), []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        for m in URL.finditer(line):
            u = m.group(0).rstrip(TRAIL)
            while u.endswith(")") and u.count(")") > u.count("("):
                u = u[:-1].rstrip(TRAIL)
            if u in seen:
                continue
            seen.add(u)
            start = i
            while start > 0 and not ITEM.match(lines[start]) and not stops(lines[start]):
                start -= 1
            # a nested item climbs to the item it stands under, as far up
            # as the list goes; an indented list with no item above stays
            while ITEM.match(lines[start]) and indent(lines[start]) > 0:
                up = start - 1
                while up >= 0 and not stops(lines[up]) and not (
                        ITEM.match(lines[up]) and indent(lines[up]) < indent(lines[start])):
                    up -= 1
                if up < 0 or stops(lines[up]):
                    break
                start = up
            level = indent(lines[start]) if ITEM.match(lines[start]) else None
            end = i
            while end + 1 < len(lines) and not stops(lines[end + 1]):
                if ITEM.match(lines[end + 1]) and (level is None or indent(lines[end + 1]) <= level):
                    break
                end += 1
            out.append((u, " ".join(l.strip() for l in lines[start:end + 1])))
    return out


def fetch(url, timeout):
    """(status, body_or_None, error)"""
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read(200_000) if "arxiv.org/abs/" in url else None
            return r.status, body, None
    except urllib.error.HTTPError as e:
        return e.code, None, str(e.reason)
    except (urllib.error.URLError, socket.timeout, ValueError, OSError) as e:
        return None, None, str(getattr(e, "reason", e))


def arxiv_title(body):
    t = body.decode("utf-8", "replace")
    m = re.search(r'<meta\s+name="citation_title"\s+content="([^"]*)"', t)
    if not m:
        m = re.search(r"<title>\s*(?:\[[^\]]*\]\s*)?(.*?)\s*</title>", t, re.S)
    return html.unescape(m.group(1)).strip() if m else ""


def words(s):
    return {w for w in re.findall(r"[a-z0-9]{4,}", s.lower()) if w not in STOP}


def classify(url, line, timeout):
    status, body, err = fetch(url, timeout)
    if status is None:
        return "unverifiable", f"no answer: {err}"
    if status in (404, 410):
        return "dead", f"HTTP {status}"
    if status in (401, 403, 429):
        return "unverifiable", f"HTTP {status}"
    if status >= 400:
        return "dead", f"HTTP {status}"
    if body is not None:
        title = arxiv_title(body)
        tw, lw = words(title), words(line)
        if title and tw:
            share = len(tw & lw) / len(tw)
            if share < 0.4:
                return "mismatch", f'arXiv page is "{title[:90]}" ({int(share * 100)}% of its words in the note\'s line)'
            return "ok", f'arXiv title matches ({int(share * 100)}%)'
    return "ok", f"HTTP {status}"


def independence(bundle):
    """Per card with more than one engine's note: shared URLs and
    identical sentences between the notes, printed with a verdict."""
    import difflib

    def body(p):
        t = p.read_text(encoding="utf-8", errors="replace")
        return t.split("---", 2)[2] if t.startswith("---") else t

    def sents(t):
        return {s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", t)) if len(s.strip()) > 60}

    def urls_in(t):
        return {u for u, _ in urls_of(t)}

    cards = {}
    for f in sorted(bundle.glob("card-*.md")):
        card, engine = f.name[:-3].rsplit(".", 1)
        cards.setdefault(card, {})[engine] = body(f)
    rows = 0
    for card, by in sorted(cards.items()):
        engines = sorted(by)
        for i in range(len(engines)):
            for j in range(i + 1, len(engines)):
                a, b = by[engines[i]], by[engines[j]]
                sa, sb, ua, ub = sents(a), sents(b), urls_in(a), urls_in(b)
                ratio = difflib.SequenceMatcher(None, a, b).ratio()
                shared_s, shared_u = len(sa & sb), len(ua & ub)
                dependent = shared_u > min(len(ua), len(ub)) // 2 or shared_s > min(len(sa), len(sb)) // 3
                say(f"{card}: {engines[i]} / {engines[j]}: shared URLs {shared_u}/{min(len(ua), len(ub))}, "
                    f"identical sentences {shared_s}/{min(len(sa), len(sb))}, text ratio {ratio:.2f}  "
                    f"{'dependent' if dependent else 'independent'}", "red" if dependent else "green")
                rows += 1
    if not rows:
        say("no card with notes of two engines", "yellow")


def main():
    utf8_console()
    ap = parser(__doc__)
    ap.add_argument("target", help="a note, or a bundle directory")
    ap.add_argument("--independence", action="store_true", help="measure the independence of the engines' notes in a bundle")
    ap.add_argument("--timeout", type=int, default=20, help="seconds per URL; default 20")
    ap.add_argument("--out", help="write the report as Markdown here")
    a = ap.parse_args()

    t = Path(a.target)
    if a.independence:
        if not t.is_dir():
            say("ERROR: --independence takes a bundle directory.", "red")
            sys.exit(2)
        independence(t)
        sys.exit(0)
    if t.is_dir():
        files = sorted(p for p in t.glob("*.md"))
    elif t.is_file():
        files = [t]
    else:
        say(f"ERROR: {t} not found.", "red")
        sys.exit(2)

    rows, counts = [], {"ok": 0, "dead": 0, "unverifiable": 0, "mismatch": 0}
    for f in files:
        for url, line in urls_of(f.read_text(encoding="utf-8", errors="replace")):
            state, detail = classify(url, line, a.timeout)
            counts[state] += 1
            rows.append((f.name, state, url, detail))
            colour = {"ok": "green", "dead": "red", "mismatch": "red", "unverifiable": "yellow"}[state]
            say(f"{state:12} {url}  ({detail})", colour)

    summary = ", ".join(f"{v} {k}" for k, v in counts.items())
    say(f"\n{len(rows)} URLs: {summary}", "cyan")
    if a.out:
        out = Path(a.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        lines = [f"# Citation check of {t}", "", f"{len(rows)} URLs: {summary}", "",
                 "| File | State | URL | Detail |", "|---|---|---|---|"]
        lines += [f"| {f} | {s} | {u} | {d.replace('|', '/')} |" for f, s, u, d in rows]
        out.write_text("\n".join(lines) + "\n", encoding="utf-8")
        say(f"report written: {out}", "grey")
    sys.exit(1 if counts["dead"] or counts["mismatch"] else 0)


if __name__ == "__main__":
    main()
