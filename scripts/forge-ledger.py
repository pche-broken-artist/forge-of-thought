"""
forge-ledger.py - make the ledger of a project at read time from its
documents (SOL.0680 of the forge solution design; POS.1600 to
POS.1640): the tables of templates/ledger.md, the Waiting rule, the
reports of what the merged files cannot say, the archive for what has
no record of the new shape.

SYNOPSIS
    python scripts/forge-ledger.py <slug | path> [--out PATH]

WHAT IT DOES
    Reads twelve kinds of document and builds `ledger.md` in the shape
    of templates/ledger.md, the template's own comments kept:
    the project file (the header; a project of the shape before the
    migration, templates/project.md, gives its hand-kept ledger's
    header instead), the
    artefacts' headers (Briefs, Documents), the histories (the date of
    a document, the mining of a brief, the state of a work product,
    the `closed` record of a finding or a challenge), the decisions
    (the Verdict lines), the index of the sources (Sources), the
    research notes by their own front-matter, a bundle by its head
    `00-plan.md` (Research), the
    reviews and the challenges (Findings, Challenges), the provenance
    of the renders and of the documentation index (Renders), the
    published companions (Published, the state current or stale
    against the render's generated date), the work specifications
    (Work), the threads (Waiting) and `ledger.archive.md`, read for
    every item without a record of the new shape, a newer record
    overriding it; a project not yet migrated is read whole from its
    hand-kept ledger as the archive. Dependencies are the citations of
    another project's documents, `projects/<slug>/`, a library's or
    any other's (POS.1020), in the chain, the indexes, the recipes,
    the work and the research.

    Waiting on principal and the Reports section follow the rule and
    the list of templates/ledger.md, where each is defined; a closed
    thread's later commit is found through forge_repos. An
    unparsable file is a line `unparsed: <file>:<line>` in the
    header, never a crash; the exit code is 0 (POS.1600).

    Writes `ledger.md` only on a project of the current shape whose
    ledger is out of git's index; on a project of the shape before
    the migration, under git or not, `ledger.md` is the hand-kept
    ledger and is never written, and where the ledger is tracked the
    same: the script prints to stdout or to --out PATH, the dry run
    of a real project going to tmp/. The slug `forge` is the engine's
    own project.

WHAT IT NEEDS
    Python 3.8 or newer; git on PATH. forge_docs.py, forge_repos.py
    and forge_tools.py beside it; templates/ledger.md.

EXAMPLES
    python scripts/forge-ledger.py fixture                     # the fixture's ledger, written
    python scripts/forge-ledger.py flow-ba --out tmp/flow-ba-ledger.md   # a dry run
    python scripts/forge-ledger.py forge                       # the engine's own project
    python scripts/forge-ledger.py /tmp/fixture-copy --out /tmp/ledger.md   # a project by its path
"""

import argparse
import datetime
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import docs_map as dm  # noqa: E402
import forge_docs as fd  # noqa: E402
import forge_repos as fr  # noqa: E402
import forge_tools as ft  # noqa: E402

TEMPLATE = fr.ENGINE_ROOT / "templates" / "ledger.md"
TODAY = datetime.date.today().isoformat()
LIBRARY_DROPS = ("Briefs", "Documents", "Published", "Work", "Challenges")
FND_CHECK_RE = re.compile(r"^### (FND\.\d{4,5}) — (\w+) [—-] (.*)$")
FND_CRIT_RE = re.compile(r"^### (FND\.\d{4,5}) \[(\w+)\](?: \[([^\]]+)\])? [—-] (.*)$")
CHL_RE = re.compile(r"^### (CHL\.\d{4,5}) — (.*)$")
VERDICT_RE = re.compile(r"\*\*Verdict:\*\*\s*([A-Z]{2,3}\.\d{4,5})\s+(rejected|parked(?: until .*?)?|obsolete)\s*$")
DEF_RE = re.compile(r"^- \*\*([A-Z]{2,3}\.\d{4,5})[\s*]")


class Project:
    def __init__(self, slug):
        """`slug`: the project's slug, or the path of its directory
        (forge_repos.project_path); `self.slug` is then its name."""
        self.proj = fr.project_path(slug)
        if not self.proj.is_dir():
            fr.fail(f"Project '{slug}' not found ({self.proj} does not exist).")
        # the repository the project's git is read from: its own
        # (POS.1980); asked once;
        # under_git False: no git is run (POS.0550)
        self.under_git = fr.own_repo(self.proj) or fr.inside_engine(self.proj)
        self.repo = fr.ENGINE_ROOT if fr.inside_engine(self.proj) else self.proj
        self.reports = []
        info = fr.project_file(self.proj)  # the one reader of the project file (SOL.0670)
        self.slug = info["project"]
        self.old_shape = info["shape"] != "current"
        self.kind, self.language = info["kind"], info["language"]
        archive = self.proj / "ledger.md" if self.old_shape else self.proj / "ledger.archive.md"
        self.archive = fd.tables(fd.read(archive)) if archive.exists() else {}
        afront, _ = fd.split_front(fd.read(archive)) if archive.exists() else (None, "")
        self.archive_date = fd.front_value(afront, "updated") or "0000-00-00"
        self.histories = {p: fd.records(p) for p in sorted(self.proj.rglob("*.history.md"))}

    def rel(self, path):
        return Path(path).resolve().relative_to(self.proj.resolve()).as_posix() \
            if str(Path(path).resolve()).startswith(str(self.proj.resolve())) else Path(path).name

    def archive_rows(self, section, key):
        return {r.get(key, ""): r for r in self.archive.get(section, [])}

    # -- records across the project
    def closed_records(self):
        """{ID: (date, doc stem, version, reason)} of the newest `closed` record per ID."""
        out = {}
        for p, recs in self.histories.items():
            for r in recs:
                if r["kind"] != "closed":
                    continue
                for id_ in fd.subject_ids(r["subject"]):
                    if not fd.ID_RE.fullmatch(id_):
                        continue
                    if id_ not in out or out[id_][0] <= r["date"]:
                        stem = p.name.replace(".history.md", "")
                        out[id_] = (r["date"], stem, r["version"], r["reason"])
        return out

    def verdicts(self):
        """{ID: (date, DEC, verdict)} from the Verdict lines of decisions.md."""
        out, dec, date, pending = {}, None, None, []
        p = self.proj / "decisions.md"
        if not p.exists():
            return out
        for line in fd.read(p).split("\n"):
            m = re.match(r"^## (DEC\.\d{4,5})", line)
            if m:
                for id_, v in pending:
                    out[id_] = (date or "", dec, v)
                dec, date, pending = m.group(1), None, []
                continue
            m = VERDICT_RE.search(line)
            if m and dec:
                pending.append((m.group(1), m.group(2)))
            m = re.match(r"^- \*\*Date:\*\*\s*(\d{4}-\d{2}-\d{2})", line)
            if m:
                date = m.group(1)
        for id_, v in pending:
            out[id_] = (date or "", dec, v)
        return out

    def version_of(self, path):
        front, _ = fd.front_of(path)
        return fd.front_value(front, "version"), fd.front_value(front, "status"), front

    def newest_record(self, path):
        recs = self.histories.get(path.with_name(path.name.replace(".md", ".history.md")), [])
        return recs[-1] if recs else None


# ------------------------------------------------------------- tables

def briefs(p):
    rows, arch = [], p.archive_rows("Briefs", "File")
    mined = {}
    for r in p.histories.get(p.proj / "10-intent.history.md", []):
        if r["reason"].startswith("mined:"):
            for s in fd.subject_ids(r["subject"]):
                mined[s] = r
    for f in sorted(p.proj.glob("00-brief*.md"), key=lambda q: (q.name != "00-brief.md", q.name)):
        if ".history." in f.name:
            continue
        version, status, _ = p.version_of(f)
        a = arch.get(f.name, {})
        if f.name in mined:
            m = re.match(r"mined:\s*(\w+),?\s*(.*)$", mined[f.name]["reason"])
            state, note = (m.group(1), m.group(2)) if m else ("pending", mined[f.name]["reason"])
        else:
            state, note = a.get("Mined", "pending"), a.get("Note", "—")
        rows.append([f.name, version or a.get("Version", "—"), status or a.get("Status", "—"), state, note or "—"])
    return rows


def documents(p):
    rows, arch = [], p.archive_rows("Documents", "File")
    for f in sorted(p.proj.glob("[0-9][0-9]-*.md")):
        if f.name.startswith("00-brief") or ".history." in f.name or ".threads." in f.name:
            continue
        version, status, front = p.version_of(f)
        # the date of the newest content record: a state record (a mining, a
        # work state, a closing) carries the version without raising it (POS.1630)
        recs = [r for r in p.histories.get(f.with_name(f.name.replace(".md", ".history.md")), [])
                if r["kind"] != "closed" and not re.match(r"^(mined|state):", r["reason"])]
        date = recs[-1]["date"] if recs else (fd.front_value(front, "date") or arch.get(f.name, {}).get("Date", "—"))
        rows.append([f.name, version or "—", status or "—", date])
    return rows


def root_renders(p):
    """The renders a recipe sends outside renders/ by its `output:`
    (templates/recipe.md): a path relative to the project root, a
    leading slash the engine root, the form the forge's own project
    uses for the README, the release notes and CONTRIBUTING (POS.1980).
    Pairs (file, label), the engine's labelled `(engine root)`."""
    out = []
    for rf in sorted(p.proj.glob("recipes/*.md")):
        if rf.name.endswith(".history.md"):
            continue
        front, _ = fd.front_of(rf)
        target = fd.front_value(front, "output") if front is not None else None
        if not target or target.startswith("renders/"):
            continue
        if target.startswith("/"):
            f, label = fr.ENGINE_ROOT / target.lstrip("/"), f"{target.lstrip('/')} (engine root)"
        else:
            f, label = p.proj / target, target
        if f.exists() and f.suffix == ".md":
            out.append((f, label))
    return out


def renders(p):
    rows, candidates = [], []
    candidates += root_renders(p)
    candidates += [(f, "renders/" + f.name) for f in sorted(p.proj.glob("renders/*.md"))]
    for f, label in candidates:
        front, _ = fd.front_of(f)
        if front is None or fd.front_value(front, "render") is None:
            continue
        recipe = fd.front_value(front, "recipe") or "—"
        audience = "—"
        m = re.match(r"(recipes/\S+\.md)", recipe)
        if m and (p.proj / m.group(1)).exists():
            rf, _ = fd.front_of(p.proj / m.group(1))
            audience = fd.front_value(rf, "audience") or "—"
        plain = [q.name for q in f.parent.glob(f.stem + ".*") if q.suffix in (".pptx", ".docx", ".mp4")]
        if plain:
            label += " (with " + ", ".join("renders/" + q for q in plain) + ", plain)"
        rows.append([label, audience, recipe, ", ".join(fd.front_list(front, "inputs")) or "—",
                     fd.front_value(front, "generated") or "—"])
    # the documentation index lies at the root of the map's target
    # (docs_map.target_root): the engine for the forge's own project
    map_file = p.proj / "docs-map.md"
    idx = None
    if map_file.exists():
        mfront, _ = fd.front_of(map_file)
        idx = dm.target_root(map_file, {"target": fd.front_value(mfront, "target") or ""}) / "docs" / "README.md"
    if idx is not None and idx.exists():
        front, _ = fd.front_of(idx)
        if front is not None and fd.front_value(front, "made") == "derived":
            rows.append(["docs/README.md (the documentation index, kind page)", "the three readers of the documentation",
                         "none: derived by scripts/docs-index.py (SOL.0460)",
                         ", ".join(fd.front_list(front, "inputs")) + f", 10-intent.md v{fd.front_value(front, 'version')}",
                         fd.front_value(front, "generated") or "—"])
    return rows


def published(p):
    rows = []
    for c in sorted(p.proj.glob("published/*.md")):
        front, _ = fd.front_of(c)
        file = fd.front_value(front, "file") or c.stem
        render_prov = fd.front_value(front, "render") or "—"
        m = re.search(r"generated (\d{4}-\d{2}-\d{2})", render_prov)
        state = "stale"
        rf = p.proj / "renders" / (c.stem + ".md")
        if m and rf.exists():
            rfront, _ = fd.front_of(rf)
            state = "current" if fd.front_value(rfront, "generated") == m.group(1) else "stale"
        rows.append([f"published/{file}", fd.front_value(front, "recipe") or "—", render_prov,
                     fd.front_value(front, "model") or "—", fd.front_value(front, "published") or "—", state])
    seen = {r[0] for r in rows}
    for a in p.archive.get("Published", []):  # a published file without a companion yet
        if a.get("File") and a["File"] not in seen:
            rows.append([a["File"], a.get("Recipe", "—"), a.get("From render", "—"), a.get("Model", "—"),
                         a.get("Published", "—"), a.get("State", "stale")])
    return rows


def work(p):
    rows, arch = [], p.archive_rows("Work", "File")
    for s in sorted(p.proj.glob("work/*.spec.md")):
        version, _, front = p.version_of(s)
        file = fd.front_value(front, "file") or ("work/" + s.name.replace(".spec.md", ".md"))
        made, inputs, state = "—", "—", "stale"
        recs = [r for r in p.histories.get(s.with_name(s.name.replace(".spec.md", ".spec.history.md")), [])
                if r["reason"].startswith("state:")]
        if recs:
            m = re.match(r"state:\s*([^;]+?)(?:;\s*made\s+(\S+)\s+from\s+(.*))?$", recs[-1]["reason"])
            if m:
                state, made, inputs = m.group(1).strip(), m.group(2) or recs[-1]["date"], m.group(3) or "—"
        elif file in arch:
            a = arch[file]
            made, inputs, state = a.get("Made", "—"), a.get("Inputs", "—"), a.get("State", "stale")
        rows.append([file, f"work/{s.name} v{version or '—'}", inputs, made, state])
    return rows


def sources(p):
    rows = []
    arch = {r.get("File", "").split()[0] if r.get("File") else "": r for r in p.archive.get("Sources", [])}
    for e in fd.index_entries(p.proj / "sources" / "00-INDEX.md"):
        if e["name"].startswith("projects/lib-"):
            continue  # a pointer to a library's document: a dependency, not a source
        f = e["fields"]
        date, origin, form = "—", "—", f.get("Form", "—")
        if "Date" in f:
            d = f["Date"]
            m = re.match(r"^(.*?),\s*from the (.*)$", d)
            date, origin = (m.group(1), m.group(2)) if m else (d, "—")
        else:
            a = arch.get(e["name"]) or arch.get("sources/" + e["name"]) or {}
            date, origin, form = a.get("Date", "—"), a.get("Date origin", "—"), a.get("Form", form)
        rows.append([e["heading"], date, origin, form])
    return rows


def dependencies(p):
    """Citations of a library's documents in the chain, the indexes,
    the recipes, the work and the research, grouped by the cited
    directory (a bundle, sources/ or research/); the reports, the
    sources and the archive are not read, since they quote."""
    found, arch = {}, {r.get("Path", "").split()[0]: r for r in p.archive.get("Dependencies", []) if r.get("Path")}
    for f in sorted(p.proj.rglob("*.md")):
        top = p.rel(f).split("/")[0]
        if f.name in ("ledger.md", "ledger.archive.md") or top in ("reviews", "challenges", "sources", "published", "renders", "docs"):
            continue
        # not inside a web address or a longer path: nothing but a space, a quote or a bracket before it
        for m in re.finditer(r"(?<![\w/.])projects/([\w-]+)/((?:sources|research)/(?:[\w.-]+/)?)?", fd.read(f)):
            if m.group(1) == p.slug or m.group(1) in ("<slug>", "<other>", "<name>", "lib-<name>"):
                continue  # the project citing itself, or a placeholder of a rule
            path = "projects/" + m.group(1) + "/" + (m.group(2) or "")
            found.setdefault(path, (m.group(1), set()))[1].add(p.rel(f))
    return [[path, lib, ", ".join(sorted(users)), arch.get(path, {}).get("Note", "—")]
            for path, (lib, users) in sorted(found.items())]


def research(p):
    rows = []
    # a note, or a bundle of one research read by its head 00-plan.md
    # (templates/research-plan.md); a bundle without a head is said
    for f in sorted(p.proj.glob("research/*")):
        if f.name == "00-INDEX.md":
            continue
        if f.is_dir():
            head = f / "00-plan.md"
            if not head.is_file():
                rows.append([f.name + "/", "—", "a bundle without 00-plan.md"])
                continue
            name, src = f.name + "/", head
        elif f.suffix == ".md":
            name, src = f.name, f
        else:
            continue
        front, _ = fd.front_of(src)
        rows.append([name, fd.front_value(front, "date") or f.name[:10], fd.front_value(front, "derived_from") or "—"])
    return rows


def _state(id_, closed, verdicts, arch, accepted_word):
    """(state, resolution) of a finding or a challenge."""
    cands = []
    if id_ in closed:
        d, stem, v, reason = closed[id_]
        cands.append((d, accepted_word, reason or f"{stem} {v}"))
    if id_ in verdicts:
        d, dec, v = verdicts[id_]
        cands.append((d, v.split()[0], dec + (" (" + v[len("parked "):] + ")" if v.startswith("parked until") else "")))
    if cands:
        cands.sort()
        return cands[-1][1], cands[-1][2]
    if id_ in arch:
        a = arch[id_]
        state = a.get("State", "open")
        return ("rejected" if state == "overruled" else state), a.get("Resolution", "—")
    return "open", "—"


def findings(p, closed, verdicts):
    items, arch, reopened = {}, p.archive_rows("Findings", "ID"), {}
    for f in sorted(p.proj.glob("reviews/*.md")):
        lines = fd.read(f).split("\n")
        front, _ = fd.split_front("\n".join(lines))
        date = fd.front_value(front, "date") or f.name[:10]
        for n, line in enumerate(lines):
            m = FND_CHECK_RE.match(line)
            item = [m.group(1), m.group(2), "conformance", m.group(3)] if m else None
            if item is None:
                m = FND_CRIT_RE.match(line)
                item = [m.group(1), m.group(2), m.group(3) or "—", m.group(4)] if m else None
            if item is None:
                continue
            id_, sev, cat, head = item
            # the first report that names the finding is its source; a later
            # one that names it as reopened opens it again from that date
            items.setdefault(id_, [sev, cat, f.name, head])
            known = next((k for k in lines[n + 1:n + 8] if k.startswith("- **Known as:**")), "")
            if "reopened" in known:
                reopened[id_] = (date, f.name)
    for id_, a in arch.items():
        if id_ and id_ not in items:
            items[id_] = [a.get("Severity", "—"), a.get("Category", "—"), a.get("Source review", "—"), ""]
    rows = []
    for id_ in sorted(items, key=lambda i: int(i.split(".")[1])):
        sev, cat, src, _ = items[id_]
        state, res = _state(id_, closed, verdicts, arch, "resolved")
        # a reopening counts when its report is younger than the record or
        # the verdict that settled the finding and than the archive, which
        # already reflects every report before the migration
        if id_ in reopened:
            rdate = reopened[id_][0]
            settled = max([closed.get(id_, ("",))[0], verdicts.get(id_, ("",))[0]])
            if rdate > settled and (id_ not in arch or rdate >= p.archive_date):
                state, res = "open", f"reopened by {reopened[id_][1]}"
        rows.append([id_, sev, cat, state, src, res])
    return rows, items


def challenges(p, closed, verdicts):
    items, arch = {}, p.archive_rows("Challenges", "ID")
    for f in sorted(p.proj.glob("challenges/*.md")):
        lines = fd.read(f).split("\n")
        for n, line in enumerate(lines):
            m = CHL_RE.match(line)
            if m:
                sev = ""
                for look in lines[n + 1:n + 6]:
                    s = re.match(r"^- \*\*Severity:\*\*\s*(\w+)", look)
                    if s:
                        sev = s.group(1)
                        break
                items[m.group(1)] = [m.group(2) + (f" ({sev})" if sev else ""), f.name]
    for id_, a in arch.items():
        if id_ and id_ not in items:
            items[id_] = [a.get("Headline", "—"), a.get("Source review", "—")]
    rows = []
    for id_ in sorted(items, key=lambda i: int(i.split(".")[1])):
        head, src = items[id_]
        state, res = _state(id_, closed, verdicts, arch, "accepted")
        rows.append([id_, state, head, src, res])
    return rows, items


PRIORITIES = fd.PRIORITIES


def threads_of(p):
    """(open threads as (id, text), closed thread files, the mark of
    each open thread by its id). The open threads stand in the order
    of templates/ledger.md, Waiting on principal: those something
    waits on first, then by priority, by number within; the mark is
    the priority and what waits, in brackets. The one file of the
    shape before the migration is read as it stands, no mark."""
    if p.old_shape:
        for name in ("threads.md", "10-intent.threads.md"):
            if (p.proj / name).exists():
                blocks, _ = fd.thread_blocks(p.proj / name)
                return [(b["id"], b["text"]) for b in blocks], [], {}
        return [], [], {}
    files = fd.thread_files(p.proj)

    def rank(t):
        # a priority outside the three words is the check's finding; here it is read as medium
        prio = PRIORITIES.index(t["priority"]) if t["priority"] in PRIORITIES else 1
        return (0 if t["blocks"] else 1, prio, int(re.sub(r"\D", "", t["id"]) or 0))

    opened = sorted((t for t in files if t["status"] == "open"), key=rank)
    marks = {t["id"]: "[" + (t["priority"] if t["priority"] in PRIORITIES else PRIORITIES[1])
             + (f"; blocks: {t['blocks']}" if t["blocks"] else "") + "] " for t in opened}
    return [(t["id"], t["text"]) for t in opened], [t for t in files if t["status"] != "open"], marks


# A TBC as its document writes it (SOL.0980): the ID, the brackets with
# the owner and, in a layer whose definition names what an open
# question can keep the document from, the mark `blocker: yes | no`,
# then the question. Of the owner two words are read and no other:
# `principal`, the writer's own answer, and `unassigned`, no owner; the
# `yes | no` of an unfilled skeleton is no yes. The wordings the mark
# had before, `blocks estimation: yes` in the brackets of a BRD's item
# and `Blocks realisation: yes` in the text of a solution design's, are
# read as the mark for one release (POS.1600); `forge-migrate --blocker`
# rewrites them.
TBC_ITEM = re.compile(r"^- \*\*(TBC\.\d{4,5})\*\*\s*\(owner:\s*([^;)]*?)\s*(;[^)]*)?\)\s*(.*)$")
TBC_OWN = re.compile(r"^(?:the\s+)?principal$")
TBC_BLOCKER = re.compile(r"\bblocker:\s*yes\b(?!\s*\|)")
TBC_BLOCKS_BEFORE = re.compile(r"\b[Bb]locks\s+(?:estimation|realisation):\s*yes\b(?!\s*\|)")


def open_questions(p):
    """The lines of the TBCs a document is not finished with
    (templates/ledger.md, Waiting on principal): the one with no
    owner, the one that blocks whoever owns it, the principal's own;
    the unowned and the blocking first, each saying which it is. A
    TBC with another owner that blocks nothing has no line."""
    found = []
    for f in sorted(list(p.proj.glob("[0-9][0-9]-*.md")) + list(p.proj.glob("work/*.spec.md"))):
        if ".history." in f.name or ".threads." in f.name:
            continue
        flines = fd.read(f).split("\n")
        for n, line in enumerate(flines):
            if not re.match(r"^- \*\*TBC\.\d{4,5}\*\*", line):
                continue
            item = [line]  # the item whole: its brackets may break over the line
            for cont in flines[n + 1:]:
                if cont.startswith("  ") and cont.strip():
                    item.append(cont.strip())
                else:
                    break
            m = TBC_ITEM.match(" ".join(item))
            if not m:
                continue
            unowned = m.group(2) == "unassigned"
            blocks = TBC_BLOCKER.search(m.group(3) or "") or TBC_BLOCKS_BEFORE.search(m.group(0))
            if not (unowned or blocks or TBC_OWN.match(m.group(2))):
                continue
            why = "; ".join(w for w in ("no owner" if unowned else "", "blocks" if blocks else "") if w)
            found.append((0 if why else 1,
                          f"- {m.group(1)} of {p.rel(f)} — {'[' + why + '] ' if why else ''}{fd.first_sentence(m.group(4))}"))
    return [line for _, line in sorted(found, key=lambda q: q[0])]


def waiting(p, open_threads, fnd_rows, fnd_items, chl_rows, chl_items, marks=None):
    lines, parked = [], []
    for id_, text in open_threads:
        first, last = fd.first_sentence(text), fd.last_dated_paragraph(text)
        line = f"- {id_} — {(marks or {}).get(id_, '')}{first}"
        if last and not last.startswith(first):
            line += f" {last}"
        lines.append(line)
    lines.extend(open_questions(p))
    for id_, sev, cat, state, src, res in fnd_rows:
        head = fnd_items[id_][3] if id_ in fnd_items else ""
        if state == "open" and "critique" in src:
            lines.append(f"- {id_} — {head or 'open finding of a critic'} ({src})")
        elif state == "parked":
            parked.append(f"- {id_} — {head or 'finding'} — {res}")
    for id_, state, head, src, res in chl_rows:
        if state == "open":
            lines.append(f"- {id_} — {head}")
        elif state == "parked":
            parked.append(f"- {id_} — {head} — {res}")
    if parked:
        lines.append("")
        lines.append("### Parked, with their decision")
        lines.extend(parked)
    return lines


def reports(p, open_threads, closed_threads):
    out = []
    # an ID defined twice
    seen = {}
    files = [f for f in list(p.proj.glob("[0-9][0-9]-*.md")) + list(p.proj.glob("work/*.spec.md"))
             + list(p.proj.glob("00-brief*.md")) if ".history." not in f.name and ".threads." not in f.name]
    for f in files:
        for line in fd.read(f).split("\n"):
            m = DEF_RE.match(line)
            if m:
                seen.setdefault(m.group(1), []).append(p.rel(f))
    for id_, _ in open_threads:
        seen.setdefault(id_, []).append("threads/")
    for t in closed_threads:
        seen.setdefault(t["id"], []).append("threads/")
    # a finding or a challenge is defined by its heading in a report, unless
    # the heading carries Known as: the same item, named again by a later report
    for f in sorted(p.proj.glob("reviews/*.md")) + sorted(p.proj.glob("challenges/*.md")):
        flines = fd.read(f).split("\n")
        for n, line in enumerate(flines):
            m = FND_CHECK_RE.match(line) or FND_CRIT_RE.match(line) or CHL_RE.match(line)
            if not m:
                continue
            end = next((i for i in range(n + 1, len(flines)) if flines[i].startswith("#")), len(flines))
            if not any(k.startswith("- **Known as:**") for k in flines[n + 1:end]):
                seen.setdefault(m.group(1), []).append(p.rel(f))
    for id_, places in sorted(seen.items()):
        if len(places) > 1:
            out.append(f"- {id_} defined twice: {', '.join(places)}")
    # a closed thread touched later, read from the forge's own repository only
    for t in closed_threads if p.under_git else []:
        rel = Path(t["path"]).resolve().relative_to(p.repo.resolve()).as_posix()
        closing = fr.git_out(["log", "--format=%H", "--diff-filter=AM", "-G", "^status: closed$", "--", rel], p.repo)
        last = fr.git_out(["log", "-1", "--format=%H", "--", rel], p.repo)
        if closing and last and closing.split("\n")[-1] != last:
            out.append(f"- {t['id']} closed and touched by a later commit {last[:7]}: a closed thread is immutable")
    # a THR cited with neither a file nor a closed record
    known = {id_ for id_, _ in open_threads} | {t["id"] for t in closed_threads}
    for recs in p.histories.values():
        for r in recs:
            if r["kind"] == "closed":
                known |= {s for s in fd.subject_ids(r["subject"]) if s.startswith("THR.")}
    for f in p.proj.rglob("*.history.archive.md"):
        known |= set(re.findall(r"THR\.\d{4,5}", fd.read(f)))
    cited = {}
    for f in sorted(p.proj.rglob("*.md")):
        top = p.rel(f).split("/")[0]
        # the chain, the decisions, the work and the indexes cite the project's own threads;
        # a render, a recipe or a page may cite another project's, and is not read
        if ".history." in f.name or f.name in ("ledger.md", "ledger.archive.md") or top in (
                "threads", "sources", "renders", "recipes", "docs", "published", "reviews", "challenges"):
            continue
        for id_ in set(re.findall(r"THR\.\d{4,5}", fd.read(f))):
            cited.setdefault(id_, set()).add(p.rel(f))
    # a thread of another project beside this one (under projects/) may be cited by path or by ID alone
    elsewhere = set()
    for other in p.proj.parent.glob("*/threads/THR.*.md"):
        if other.resolve().parent != (p.proj / "threads").resolve():
            elsewhere.add(other.stem)
    for id_ in sorted(set(cited) - known - elsewhere, key=lambda i: int(i.split(".")[1])):
        out.append(f"- {id_} cited in {', '.join(sorted(cited[id_]))} with neither a thread file nor a closed record")
    return out


# ------------------------------------------------------------ compose

def compose(p):
    closed, verdicts = p.closed_records(), p.verdicts()
    open_threads, closed_threads, thread_marks = threads_of(p)
    # an old shape without a threads file keeps its threads where threads_of does not read
    threads_unread = p.old_shape and not any((p.proj / n).exists() for n in ("threads.md", "10-intent.threads.md"))
    fnd_rows, fnd_items = findings(p, closed, verdicts)
    chl_rows, chl_items = challenges(p, closed, verdicts)
    data = {
        "Briefs": briefs(p), "Documents": documents(p), "Renders": renders(p), "Published": published(p),
        "Work": work(p), "Sources": sources(p), "Dependencies": dependencies(p), "Research": research(p),
        "Findings": fnd_rows, "Challenges": chl_rows,
    }
    waiting_lines = waiting(p, open_threads, fnd_rows, fnd_items, chl_rows, chl_items, thread_marks)
    report_lines = reports(p, open_threads, closed_threads) + [f"- {r}" for r in p.reports]
    drops = set(LIBRARY_DROPS) if p.kind == "library" else set()
    if p.kind == "library" and not fnd_rows:
        drops.add("Findings")

    template = fd.read(TEMPLATE)
    tfront, tbody = fd.split_front(template)
    front = [f"project: {p.slug}", f"updated: {TODAY}",
             f"kind: {p.kind}             # read from project.md (templates/project.md)",
             f"language: {p.language}         # read from project.md"]
    if p.old_shape:
        front.append("shape: before the migration (templates/project.md) - read from the hand-kept ledger as the archive")
    for path, line, what in fd.problems:
        front.append(f"unparsed: {Path(path).name}:{line} ({what})")
    out = ["---", *front, "---"]
    section = None
    for line in tbody.split("\n"):
        if line.startswith("## "):
            section = line[3:].strip()
            if section in drops:
                continue
            out.append(line)
            continue
        if section in drops:
            continue
        if section is None:
            out.append(line.replace("<Project>", p.slug))
            continue
        if line.startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                out.append(line)
                for row in data.get(section, []):
                    out.append("| " + " | ".join(str(c).replace("|", "/") for c in row) + " |")
            elif cells and cells[0] in ("File", "Render", "Path", "ID"):
                out.append(line)
            continue  # the template's sample rows are dropped
        if section == "Waiting on principal" and line.strip() == "- …":
            if threads_unread:
                out.append("- not known: the shape before the migration with no threads.md, so the threads were not read")
            out.extend(waiting_lines or ([] if threads_unread else ["- nothing: no open thread, no TBC unowned, blocking or the principal's own, no open finding of a critic, no open challenge"]))
            continue
        if section == "Reports":
            if line.strip() == "- …":
                if report_lines:
                    out.extend(report_lines)
                else:
                    # nothing to report: the heading and its comment go too
                    while out and out[-1] != "## Reports":
                        out.pop()
                    out.pop()
                    section = "dropped"
            else:
                out.append(line)
            continue
        out.append(line)
    text = "\n".join(out).rstrip("\n") + "\n"
    return re.sub(r"\n{3,}", "\n\n", text)


def main(argv):
    ft.utf8_console()
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1].strip())
    ap.add_argument("slug", help="the project: its slug, or the path of its directory ('forge' = the engine's own project)")
    ap.add_argument("--out", help="write here instead of the project's ledger.md (the dry run)")
    a = ap.parse_args(argv)
    fr.need_git()
    p = Project(a.slug)
    text = compose(p)
    target = p.proj / "ledger.md"
    rel = target.resolve().relative_to(p.repo.resolve()).as_posix()
    tracked = p.under_git and fr.git(["ls-files", "--error-unmatch", rel], p.repo).returncode == 0
    if a.out:
        Path(a.out).parent.mkdir(parents=True, exist_ok=True)
        Path(a.out).write_text(text, encoding="utf-8")
        kept = " (the hand-kept ledger.md not touched)" if p.old_shape else " (ledger.md is tracked; not touched)" if tracked else ""
        fr.say(f"{a.slug}: ledger written to {a.out}{kept}", "green")
    elif p.old_shape:
        # the shape before the migration: ledger.md is the hand-kept ledger, the
        # archive /migrate freezes (POS.1740); a repository that is not the
        # forge's is asked nothing (POS.0550)
        sys.stdout.write(text)
        fr.say(f"{a.slug}: shape before the migration - ledger.md is the hand-kept ledger, not written; run /migrate", "yellow")
    elif tracked:
        sys.stdout.write(text)
        fr.say(f"{a.slug}: ledger.md is tracked by git - not written; the shape before the migration, run /migrate", "yellow")
    else:
        target.write_text(text, encoding="utf-8")
        fr.say(f"{a.slug}: ledger.md made ({len(text.splitlines())} lines)", "green")
    if fd.problems:
        fr.say(f"{len(fd.problems)} file(s) not parsed, named in the header", "yellow")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
