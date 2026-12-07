#!/usr/bin/env python3
"""Build the study-guide website from the repo into _site/.

    python3 .github/site/build.py [output folder, default _site]

Pages:
  index.html                  home: stats and recently updated guides
  courses.html                course filter and cards
  about.html                  how the guides are sourced
                              by department, recently updated guides
  courses/<C>/index.html      one per course: the lecture list with a one-line preview each
  courses/<C>/.../*.html      one per study guide, rendered as Obsidian shows it
                              (callouts and collapsible answers, KaTeX math, Mermaid),
                              with a contents sidebar, previous/next and last-updated date
  contribute.html             the course-inbox instructions

Needs Python 3 (standard library) and pandoc. Search is added afterwards by Pagefind
(`npx pagefind --site _site`), which the GitHub Action runs. Links to files that are not
in the repo (slides, quizzes, readings) become plain text; slide citations become tags.
"""
import collections, hashlib, html, json, os, re, shutil, subprocess, sys
from urllib.parse import urlencode
from urllib.parse import quote, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_site"))
SITE = "Triton Course Vault"
SCHOOL = "UC San Diego"  # default; a hub page may set its own with `school:` in frontmatter
REPO = "https://github.com/covingtown/triton-course-vault"
URL = "https://covingtown.github.io/triton-course-vault/"
BLURB = "Lecture-by-lecture study guides for UC San Diego courses."  # home and course pages name the subjects
SUBJECT = {"COGS": "cognitive science", "CSE": "computer science", "MATH": "math"}
DEPTS = [("COGS", "Cognitive Science"), ("CSE", "Computer Science and Engineering"), ("MATH", "Mathematics")]
CONTRIB = "course-inbox/README.md"


# ------------------------------------------------------------------ files and paths
def listed_files():
    try:
        out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
        return [f for f in out.decode().split("\0") if f]
    except (OSError, subprocess.CalledProcessError):
        return [os.path.relpath(os.path.join(dp, f), ROOT).replace(os.sep, "/")
                for top in ("courses", "course-inbox") for dp, _, fs in os.walk(os.path.join(ROOT, top))
                for f in fs] + ["README.md"]


def is_hub(f):
    p = f.split("/")
    return len(p) == 3 and p[0] == "courses" and p[2] == p[1] + ".md"


def is_guide(f):
    p = f.split("/")
    # courses/<C>/Lectures/<Lecture NN>/<guide>.md only; deeper copies are stray duplicates.
    return (len(p) == 5 and p[0] == "courses" and p[2] == "Lectures"
            and "Study Guide" in p[-1] and f.endswith(".md"))


def out_path(rel):
    if rel == "README.md":
        return "index.html"
    if rel == CONTRIB:
        return "contribute.html"
    if is_hub(rel):
        return os.path.dirname(rel) + "/index.html"
    return rel[:-3] + ".html"


def rel_url(frm, to):
    return quote(os.path.relpath(to, os.path.dirname(frm) or "."))


def last_updated(files):
    """Time of the last commit that touched each file (Pacific time, YYYY-MM-DDTHH:MM:SS, so
    same-day updates sort by time; the first 10 characters are the date)."""
    try:
        out = subprocess.run(["git", "-c", "core.quotepath=off", "log", "--date=format-local:%Y-%m-%dT%H:%M:%S",
                              "--format=%x00%cd", "--name-only"],
                             cwd=ROOT, env={**os.environ, "TZ": "America/Los_Angeles"}, capture_output=True, check=True).stdout.decode()
    except (OSError, subprocess.CalledProcessError):
        return {}
    seen, date = {}, None
    for line in out.split("\n"):
        if line.startswith("\0"):
            date = line[1:].strip()
        elif line.strip() and line.strip() not in seen:
            seen[line.strip()] = date
    return {f: seen.get(f) for f in files}


def natural(s):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", s)]


# ------------------------------------------------------------------ Markdown -> HTML
WIKI = re.compile(r"(!?)\[\[([^\]|#\\]+)(#[^\]|\\]*)?(?:\\?\|([^\]]*))?\]\]")
MDLINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+?)(#[^)\s]*)?\)")


SOURCES = os.path.join(HERE, "sources.json")


def source_index(pages):
    """File names (not files) of each guide's slides, notes and readings, so a plain-text
    citation like "Krogh 2008" can say which work it means. The PDFs aren't in the repo:
    a local build lists them from the vault and saves the list to sources.json, which is
    committed; the GitHub build reads that file."""
    found = {}
    for g in pages:
        if not is_guide(g):
            continue
        lec, course = os.path.dirname(g), "/".join(g.split("/")[:2])
        names = []
        for d in (lec, course + "/Readings"):
            full = os.path.join(ROOT, d)
            if os.path.isdir(full):
                names += sorted(os.path.splitext(f)[0] for f in os.listdir(full) if f.lower().endswith(".pdf"))
        if names:
            found[g] = names
    if found:
        old = open(SOURCES, encoding="utf-8").read() if os.path.exists(SOURCES) else ""
        new = json.dumps(found, indent=1, ensure_ascii=False, sort_keys=True) + "\n"
        if new != old:
            open(SOURCES, "w", encoding="utf-8").write(new)
        return found
    return json.load(open(SOURCES, encoding="utf-8")) if os.path.exists(SOURCES) else {}


def find_source(x, names):
    """The file a citation piece names: "Notes p. 3", "Krogh 2008", "SfN Ch. 2, p. 5"."""
    if not names:
        return None
    if re.match(r"Slides?\b", x):
        decks = [n for n in names if "Slides" in n]
        return decks[0] if len(decks) == 1 else None
    if x.startswith("Notes"):
        notes = [n for n in names if re.search(r"\bNotes\b", n)]
        part = re.search(r"\[(\d+)([A-Z])\]", x)  # "[1B]": the notes of lecture 01B
        if part:
            notes = [n for n in notes if re.search(rf"\b0*{part.group(1)}{part.group(2)} Notes\b", n)]
        elif len(notes) > 1:
            notes = [n for n in notes if not re.search(r"\d[A-Z] Notes\b", n)]
        return notes[0] if len(notes) == 1 else None
    year = re.search(r"\b(19|20)\d\d\b", x)
    word = re.match(r"([A-Za-z][\w&.' -]*?)(?=\s+(?:et al|\(|\d|Ch\b|Chapter\b|pp?\.)|,|$)", x)
    if not word:
        return None
    key = word.group(1).strip().lower()
    hits = []
    for n in names:
        author = n.split("(")[0].strip()
        initials = "".join(w[0] for w in author.split() if w[0].isalpha()).lower()
        if (author.lower().startswith(key) or initials == key) and (not year or year.group(0) in n):
            hits.append(n)
    return hits[0] if len(hits) == 1 or (hits and year) else None


def prepare(rel, text, pages, sources=None):
    """Obsidian Markdown -> pandoc Markdown: drop frontmatter and %% comments, resolve
    links. Links to published pages point at their .html; other links become text."""
    me, here = out_path(rel), os.path.dirname(rel)
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"[ \t]*%%.*?%%", "", text, flags=re.S)

    def target(t):
        p = os.path.normpath(os.path.join(here, t)).replace(os.sep, "/")
        for c in (p, p + ".md", p.rstrip("/") + "/README.md"):
            if c in pages:
                return c
        hits = [q for q in pages if q.endswith("/" + t) or q.endswith("/" + t + ".md")]
        return hits[0] if len(hits) == 1 else None

    def wiki(m):
        t, disp = m.group(2).strip(), m.group(4)
        disp = disp if disp else os.path.splitext(os.path.basename(t))[0]
        hit = target(t)
        if hit:
            return f"[{disp}]({rel_url(me, out_path(hit))})"
        if t.lower().endswith(".pdf"):
            stem = os.path.splitext(os.path.basename(t))[0]
            sm = re.fullmatch(r"(?:L\d+\s+)?S(\d+)", disp.strip())
            tip = (f"Slide {sm.group(1)} of {stem}" if sm else f"{disp} in {stem}") + ". Not included here: use your own course copy."
            return f'<span class="cite" tabindex="0" data-tip="{html.escape(tip, quote=True)}">{html.escape(disp)}</span>'
        return f'<span class="missing">{html.escape(disp)}</span>'

    def md(m):
        disp, url = m.group(1), m.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:", url, re.I):
            return m.group(0)
        hit = target(unquote(url))
        if hit:
            return f"[{disp}]({rel_url(me, out_path(hit))})"
        return f'<span class="missing" title="Not in this repository">{disp}</span>'

    # Older guides cite slides in plain text, often in code spans: `(Slides 16–20)`.
    # Show those as tags too (outside fenced code, where diagrams live).
    # A citation can name several sources, "(Slides 44–52; Krogh 2008)" or "(Slide 3, Notes p. 2)":
    # each gets its own tag, and only slide tags say "slide deck".
    names = (sources or {}).get(rel, [])
    def old_cite(m):
        pieces = [x.strip() for x in re.split(r";|,(?=\s*(?!(?:Part|Lecture)\b|pp?\.)[A-Za-z])", m.group(1)) if x.strip()]
        tags = []
        for x in pieces:
            src = find_source(x, names)
            slide = re.match(r"Slides?\b", x)
            if src and slide:
                tip = f"{x} of {src}."
            elif slide:
                tip = f"{x} of this lecture's slide deck."
            elif src and re.search(r"\b(?:pp?\.|Ch\.?|Chapter)\s", x):
                tip = f"{x} in {src}."
            elif src:
                tip = f"{src}." + ("" if "Slides" in src else " Assigned for this lecture.")
            else:
                tip = f"{x}: from this lecture's assigned reading or notes."
            tip += " Not included here: use your own course copy."
            tags.append(f'<span class="cite" tabindex="0" data-tip="{html.escape(tip, quote=True)}">{html.escape(x)}</span>')
        return " ".join(tags)
    parts = re.split(r"(^```.*?^```[ \t]*$|\$\$.*?\$\$|\$[^$\n]+\$)", text, flags=re.S | re.M)
    text = "".join(pt if pt.startswith(("```", "$")) else
                   re.sub(r"`?\(((?:Slides?)\s+\d[^()`\n]{0,60})\)`?", old_cite, pt) for pt in parts)
    return MDLINK.sub(md, WIKI.sub(wiki, text))


def render(md_text):
    r = subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_dollars+task_lists+pipe_tables+raw_html"
         "-implicit_figures-blank_before_blockquote",
         "-t", "html5", "--katex", "--wrap=none", "--lua-filter", os.path.join(HERE, "callouts.lua")],
        input=md_text.encode(), capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode())
    return r.stdout.decode()


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def esc(s):
    return html.escape(s or "")


# ------------------------------------------------------------------ course data
def frontmatter(text, key):
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not m:
        return ""
    k = re.search(rf"^{key}:\s*\"?(.*?)\"?\s*$", m.group(1), re.M)
    return k.group(1).strip() if k else ""


def table_rows(text, after=None):
    """Rows of the first pipe table (after a heading, if given) as dicts keyed by header."""
    if after:
        i = text.find(after)
        if i < 0:
            return []
        text = text[i:]
    lines = text.split("\n")
    start = next((i for i, l in enumerate(lines) if l.startswith("|") and i + 1 < len(lines)
                  and re.match(r"^\|\s*:?-", lines[i + 1])), None)
    if start is None:
        return []
    split = lambda l: [c.strip() for c in re.split(r"(?<!\\)\|", l.strip().strip("|"))]
    head = split(lines[start])
    rows = []
    for l in lines[start + 2:]:
        if not l.startswith("|"):
            break
        rows.append(dict(zip(head, split(l))))
    return rows


def course_data(files):
    texts = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in files}
    courses = {}
    for hub in sorted(f for f in files if is_hub(f)):
        code = hub.split("/")[1]
        t = texts[hub]
        h1 = re.search(r"^# (.+)$", t, re.M)
        h1 = h1.group(1).strip() if h1 else code
        parts = re.split(r"\s+(?:—|–|-)\s+|:\s+", h1, maxsplit=1)
        # Date and topic per guide, from the hub's lecture table where it has them.
        info = {}
        for row in table_rows(t, "## Lectures") or table_rows(t, "## Lecture Matrix"):
            for cell in row.values():
                for m in MDLINK.finditer(cell):
                    g = os.path.normpath(os.path.join(os.path.dirname(hub), unquote(m.group(2)))).replace(os.sep, "/")
                    if is_guide(g):
                        info[g] = {"date": row.get("Date", ""), "topic": row.get("Topic", "")}
        exams = [{k: v for k, v in r.items() if k in ("Exam", "Date", "Lectures")}
                 for r in table_rows(t, "## Exams")]
        guides = []
        for g in sorted((f for f in files if is_guide(f) and f.split("/")[1] == code), key=natural):
            name = os.path.splitext(os.path.basename(g))[0]
            label = re.sub(r"\s*Study Guide\s*", " ", name[len(code):]).strip()
            gh1 = re.search(r"^# (.+)$", texts[g], re.M)
            gh1 = gh1.group(1).strip() if gh1 else ""
            title = re.sub(r"^.*?Lecture\s*[\w.-]+(?:\s*\(?Part \d+\)?)?\s*[:—–-]\s*", "", gh1) if "Lecture" in gh1 else gh1
            title = re.sub(r"[*_`]", "", title).strip() or info.get(g, {}).get("topic", "")
            guides.append({"rel": g, "label": label, "title": title, "h1": gh1 or name,
                           "date": info.get(g, {}).get("date", "")})
        courses[code] = {"code": code, "hub": hub, "title": parts[1] if len(parts) > 1 else "",
                         "quarter": frontmatter(t, "quarter"), "exams": exams, "guides": guides,
                         "dept": next((n for p, n in DEPTS if code.startswith(p + " ")), "Other"),
                         "school": frontmatter(t, "school") or SCHOOL}
    return courses, texts


# ------------------------------------------------------------------ page shell
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{root}logo.svg" type="image/svg+xml">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{site}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{base}og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script>(function(){{var d=document.documentElement,l=localStorage,t=l.getItem("tcv-theme"),z=l.getItem("tcv-size");if(t)d.dataset.theme=t;if(z)d.style.setProperty("--text-scale",z);if(l.getItem("tcv-serif")==="1")d.classList.add("serif");var s=l.getItem("tcv-scheme");if(s)d.dataset.scheme=s;}})();</script>
<link rel="stylesheet" href="{root}style.css?v={ver}">
{extra_head}
</head>
<body class="{kind}">
<header class="top">
  <div class="top-left">
    <a class="brand" href="{root}index.html" aria-label="{site}">{logo}<span>{site}</span></a>
    <a class="toplink" href="{root}courses.html">Courses</a>
  </div>
  <div class="top-right">
    <button id="theme" type="button" aria-label="Switch light or dark theme" title="Switch light or dark theme">◐</button>
    <form class="top-search" action="{root}search.html" role="search"><input name="q" type="search" placeholder="Search guides" aria-label="Search every study guide"></form>
    <details class="menu">
      <summary aria-label="Menu" title="Menu"><span aria-hidden="true">☰</span></summary>
      <nav aria-label="Menu">
        <a href="{root}about.html">About</a>
        <a href="{root}settings.html">Settings</a>
        <a href="{root}contribute.html">Contribute</a>
        <button type="button" id="print">Print</button>
        <a href="{report}">Report a problem</a>
      </nav>
    </details>
  </div>
</header>
{crumbs}
{content}
<footer>
  <a href="{repo}">Source on GitHub</a> · Rebuilt on every push{updated}
</footer>
<script src="{root}site.js?v={ver}"></script>
</body>
</html>
"""

# The header logo is inline so it takes the color scheme's accent (logo.svg stays the favicon).
LOGO = ('<svg class="logo" viewBox="0 0 64 64" width="26" height="26" aria-hidden="true">'
        '<rect class="logo-tile" width="64" height="64" rx="14"/>'
        '<path d="M12 19c7-2.6 13.5-2 20 2v27c-6.5-4-13-4.6-20-2z" fill="#fff"/>'
        '<path class="logo-page" d="M52 19c-7-2.6-13.5-2-20 2v27c6.5-4 13-4.6 20-2z"/>'
        '<path class="logo-ink" d="M17 26c4-1 7.5-.6 11 1M17 32c4-1 7.5-.6 11 1M17 38c4-1 7.5-.6 11 1" stroke-width="2" '
        'stroke-linecap="round" fill="none" opacity=".55"/>'
        '<path class="logo-ink" d="M36 27l3 3 6-7" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none"/></svg>')

KATEX_HEAD = """<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>"""

MATH_HEAD = KATEX_HEAD + """
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
if (document.querySelector("pre.mermaid")) {
  const t = document.documentElement.dataset.theme;
  const dark = t ? t === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  mermaid.initialize({ startOnLoad: false, theme: dark ? "dark" : "default" });
  mermaid.run();
}
</script>"""


def asset_version():
    """Short hash of the stylesheet and script. Their URLs carry it, so a browser (or the
    offline cache) fetches the new copy as soon as either changes."""
    h = hashlib.sha1()
    for f in ("style.css", "site.js", "graph.js"):
        h.update(open(os.path.join(HERE, f), "rb").read())
    return h.hexdigest()[:10]


def crumbs_html(dest, items, cls="crumbs"):
    """Breadcrumb trail. items: (label, target page or None for the current page)."""
    parts = []
    for label, target in items:
        parts.append(f'<a href="{rel_url(dest, target)}">{esc(label)}</a>' if target
                     else f'<a href="{quote(os.path.basename(dest))}" aria-current="page">{esc(label)}</a>')
    sep = '<span class="sep" aria-hidden="true">›</span>'
    return f'<nav class="{cls}" aria-label="Breadcrumb">{sep.join(parts)}</nav>'


def page(dest, title, content, kind, crumbs="", extra_head="", updated="", desc=BLURB):
    root = rel_url(dest, "index.html")[: -len("index.html")]
    path = os.path.join(OUT, dest)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    nav = crumbs_html(dest, crumbs) if crumbs else ""
    upd = f" · Guide last updated {updated}" if updated else ""
    open(path, "w", encoding="utf-8").write(HEAD.format(
        title=html.escape(title), desc=html.escape(desc, quote=True), base=URL,
        url=URL + quote(dest[: -len("index.html")] if dest.endswith("index.html") else dest), root=root, extra_head=extra_head, kind=kind, site=SITE,
        crumbs=nav, content=content, report=report_href(dest, title), repo=REPO, logo=LOGO, updated=upd, ver=asset_version()))


# ------------------------------------------------------------------ pages
def graph_data(courses, texts, pages):
    """The home page's background graph: schools, their departments, courses and study guides,
    each linked to the one above it, plus an edge for every link from one guide to another."""
    nodes, edges, index, above = [], [], {}, {}

    def parent(key, label, kind, up=None):
        if key not in above:
            above[key] = len(nodes)
            nodes.append({"label": label, "url": "courses.html", "kind": kind})
            if up is not None:
                edges.append([up, above[key]])
        return above[key]

    for c in sorted(courses.values(), key=lambda c: natural(c["code"])):
        school = parent(c["school"], c["school"], 0)
        dept = parent((c["school"], c["dept"]), c["dept"], 1, school)
        hub = len(nodes)
        nodes.append({"label": f'{c["code"]}: {c["title"]}', "url": quote(out_path(c["hub"])), "kind": 2})
        edges.append([dept, hub])
        for g in c["guides"]:
            index[g["rel"]] = len(nodes)
            edges.append([hub, len(nodes)])
            nodes.append({"label": f'{c["code"]} {g["label"]}: {g["title"]}', "url": quote(out_path(g["rel"])), "kind": 3,
                          "about": preview_html(g["preview"]) if g.get("preview") else "", "min": g["minutes"]})
    seen = set()
    for rel, i in index.items():
        here = os.path.dirname(rel)
        links = [m.group(2).strip() for m in WIKI.finditer(texts[rel])] + [unquote(m.group(2)) for m in MDLINK.finditer(texts[rel])]
        for t in links:
            p = os.path.normpath(os.path.join(here, t)).replace(os.sep, "/")
            hit = next((q for q in (p, p + ".md") if q in index), None) or next(
                (q for q in index if q.endswith("/" + t) or q.endswith("/" + t + ".md")), None)
            pair = tuple(sorted((i, index[hit]))) if hit else None
            if pair and pair[0] != pair[1] and pair not in seen:
                seen.add(pair)
                edges.append(list(pair))
    return json.dumps({"nodes": nodes, "edges": edges}, ensure_ascii=False, separators=(",", ":"))


def home(courses, texts, pages, dates):
    """Home (stats and recently updated guides) and the Courses page (course filter,
    course cards by department)."""
    guides = [g for c in courses.values() for g in c["guides"]]
    cs = sorted(courses.values(), key=lambda c: natural(c["code"]))
    depts = {c["dept"] for c in cs}
    schools = {c["school"] for c in cs}
    subj = [v for k, v in SUBJECT.items() if any(c["code"].startswith(k + " ") for c in cs)]
    subjects = subj[0] if len(subj) == 1 else ", ".join(subj[:-1]) + " and " + subj[-1] if subj else "many subjects"
    hero = f"""<section class="hero">
<h1>{SITE}</h1>
<p class="tagline">Lecture-by-lecture study guides for UC San Diego courses in {subjects}.</p>
<div class="stats"><span><b>{len(schools)}</b> school{"s" * (len(schools) != 1)}</span><span><b>{len(depts)}</b> department{"s" * (len(depts) != 1)}</span><span><b>{len(cs)}</b> courses</span><span><b>{len(guides)}</b> study guides</span></div>
</section>"""
    recent = sorted((g for g in guides if dates.get(g["rel"])), key=lambda g: (dates[g["rel"]], natural(g["rel"])), reverse=True)[:5]
    rec = ""
    if recent:
        items = "".join(
            f'<li><a href="{rel_url("index.html", out_path(g["rel"]))}"><span class="code">{esc(g["course"])}</span> '
            f'{esc(g["label"])}: {esc(g["title"])}</a><span class="date">Updated {esc(dates[g["rel"]][:10])}</span></li>'
            for g in recent)
        rec = f'<section class="recent"><h2>Recently updated</h2><ul>{items}</ul></section>'
    cards = ['<section id="courses"><div class="courses-head"><h1>Courses</h1>'
             '<input id="filter" type="search" placeholder="Filter courses, e.g. 109 or machine learning" '
             'aria-label="Filter courses"></div>']
    by_dept = collections.OrderedDict((n, []) for _, n in DEPTS)
    for c in cs:
        by_dept.setdefault(c["dept"], []).append(c)
    for dept, group in by_dept.items():
        if not group:
            continue
        cards.append(f'<div class="dept"><h3>{esc(dept)}</h3><div class="cards">')
        for c in group:
            n = len(c["guides"])
            cards.append(
                f'<a class="card" href="{rel_url("index.html", out_path(c["hub"]))}" '
                f'data-search="{esc((c["code"] + " " + c["title"] + " " + c["code"].replace(" ", "")).lower())}">'
                f'<span class="code">{esc(c["code"])}</span>'
                f'<span class="ctitle">{esc(c["title"])}</span>'
                f'<span class="cmeta">{n} guide{"s" * (n != 1)}{" · " + esc(c["quarter"]) if c["quarter"] else ""}</span></a>')
        cards.append("</div></div>")
    cards.append('<p id="nomatch" class="missing" hidden>No course matches that filter.</p></section>')
    data = graph_data(courses, texts, pages)
    open(os.path.join(OUT, "graph.json"), "w", encoding="utf-8").write(data)
    graph = (f'<canvas id="graph" data-src="graph.json?v={hashlib.sha1(data.encode()).hexdigest()[:10]}" aria-hidden="true"></canvas>'
             '<div id="graph-tip" hidden></div>'
             '<div id="graph-card" class="graph-card" role="dialog" aria-label="Selected node" hidden>'
             '<button type="button" aria-label="Close">×</button><p></p><div class="about"></div>'
             '<div class="foot"><a href="courses.html">Open</a><span class="time"></span></div></div>'
             '<div id="graph-forces" class="graph-forces" role="group" aria-label="Graph forces" hidden>'
             '<label>Center force<input type="range" name="center" min="0.2" max="3" step="0.05" value="1"></label>'
             '<label>Link force<input type="range" name="link" min="0.2" max="3" step="0.05" value="1"></label>'
             '<label>Repel force<input type="range" name="repel" min="0.2" max="3" step="0.05" value="1"></label>'
             '<label>Link distance<input type="range" name="distance" min="0.2" max="3" step="0.05" value="1"></label>'
             '<button type="button" id="graph-defaults">Reset forces</button></div>'
             '<div class="graph-controls" role="group" aria-label="Graph view">'
             '<button type="button" id="graph-cog" aria-label="Graph forces" title="Graph forces" aria-expanded="false" aria-controls="graph-forces">⚙</button>'
             '<button type="button" id="graph-in" aria-label="Zoom in" title="Zoom in">+</button>'
             '<button type="button" id="graph-out" aria-label="Zoom out" title="Zoom out">−</button>'
             '<button type="button" id="graph-reset" disabled>Reset view</button></div>')
    page("index.html", SITE, f'<main class="home stage">{graph}{hero}{rec}</main>'
         f'<script defer src="graph.js?v={asset_version()}"></script>', "home", extra_head=KATEX_HEAD)
    page("courses.html", "Courses", f'<main class="home">{"".join(cards)}</main>', "home")


def about_page():
    """What the guides are and how they're sourced; linked from the header menu."""
    body = """<h1>About</h1>
<div class="sourcing">
<p><b>How these guides are sourced.</b> Each guide is written from a single lecture's own slides and the readings assigned
to that lecture, and nothing else. Points carry a citation to where they come from: <span class="cite" tabindex="0"
data-tip="Slide 14 of that lecture's slide deck. Not included here: use your own course copy.">S14</span> means slide 14 of that
lecture's deck, and a tag like <span class="cite" tabindex="0" data-tip="Page 87 of the assigned reading. Not included here.">ISLP p. 87</span>
is a page in the assigned reading.</p>
<p>The slides and readings themselves are not distributed here. To check a citation, open the slide or page in your own copy of the course materials.
Each course page shows the quarter its guides were written in; content can change from one quarter to the next.</p>
</div>
"""
    page("about.html", "About", f'<main class="doc">{body}</main>', "doc")


PAGEFIND_HEAD = ('<link href="{root}pagefind/pagefind-ui.css" rel="stylesheet">'
                 '<script src="{root}pagefind/pagefind-ui.js"></script>')


def search_page():
    """Search every guide, with filters for school, department, course and term.
    The header's search box sends its query here (?q=)."""
    body = ('<h1>Search</h1><p class="meta">Every study guide. Narrow results with the filters for school, '
            'department, course and term.</p><div id="pagefind"></div><noscript>Search needs JavaScript.</noscript>')
    page("search.html", "Search", f'<main class="doc search-page">{body}</main>', "doc",
         extra_head=PAGEFIND_HEAD.format(root=""))


def preview(body):
    """First sentence of the guide's opening summary, for the course page."""
    m = (re.search(r'<h2[^>]*>\s*What this lecture is about\s*</h2>\s*<p>(.*?)</p>', body, re.S | re.I)
         or re.search(r'class="callout callout-abstract".*?<div class="callout-content">\s*<p>(.*?)</p>', body, re.S)
         or re.search(r"<p>(.*?)</p>", body, re.S))
    if not m:
        return ""
    t = re.sub(r'<span class="cite"[^>]*>.*?</span>', "", m.group(1), flags=re.S)
    t = re.sub(r'<span class="math[^"]*">(.*?)</span>', lambda m: "\x02" + m.group(1) + "\x03", t, flags=re.S)
    t = re.sub(r"\s*\(\s*\)|`?\((?:Slides?|Slide)[^)]*\)`?", "", strip_tags(t))
    t = re.sub(r"\s+", " ", t).strip()
    first = re.match(r"(.+?[.!?])(\s|$)", t)
    t = first.group(1) if first else t
    t = t if len(t) <= 220 else t[:217].rsplit(" ", 1)[0] + "…"
    return re.sub(r"\x02[^\x03]*(?=…?$)", "", t)  # never end inside a formula


def preview_html(t):
    """A preview as HTML, its formulas wrapped again so KaTeX typesets them."""
    return re.sub("\x02(.*?)\x03", r'<span class="math inline">\1</span>', esc(t))


READINGS = os.path.join(HERE, "readings.json")


def apa_html(ref):
    """An APA reference as HTML: *italics* and links."""
    t = esc(ref)
    t = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", t)
    return re.sub(r"(https?://[^\s<]+[^\s<.,])", r'<a href="\1" rel="noopener">\1</a>', t)


def course_readings(courses, texts, sources):
    """Each course's assigned readings (those with an APA entry in readings.json) and the
    lectures that use them. A file every guide of the course lists sits in the course's
    Readings/ folder, so it counts for the lectures whose guides cite it by name."""
    apa = json.load(open(READINGS, encoding="utf-8")) if os.path.exists(READINGS) else {}
    for c in courses.values():
        lists = [sources.get(g["rel"], []) for g in c["guides"]]
        found = collections.OrderedDict()
        for g, names in zip(c["guides"], lists):
            for n in names:
                if n not in apa:
                    continue
                shared = len(c["guides"]) > 1 and all(n in l for l in lists)
                surname = re.split(r"[\s(]", n)[0]
                if shared and n not in texts[g["rel"]] and not re.search(
                        rf"\b{re.escape(surname)}\b[^\n]{{0,25}}\bpp?\.", texts[g["rel"]]):
                    if n not in found:
                        found[n] = []
                    continue
                found.setdefault(n, [])
                if g["label"] not in found[n]:
                    found[n].append(g["label"])
        order = {g["label"]: i for i, g in enumerate(c["guides"])}
        items = sorted(found.items(), key=lambda kv: min((order[l] for l in kv[1]), default=len(order)))
        c["readings"] = [(apa[n], lecture_list(labels)) for n, labels in items]


GLOSS_CITE = re.compile(r"\s*\((?:[^()]*?\[\[[^\]]+\]\][^()]*?)+\)|\s*\[\[[^\]]+\]\]|[ \t]*%%.*?%%", re.S)


def glossary_entries(text):
    """(term, definition) pairs from a guide, by rule, no model: titled definition callouts,
    untitled ones that open with "**Term**: …" (or a short "Term: …"), and "| Term | Meaning |" tables."""
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    out = []
    for m in re.finditer(r"^> \[!definition\][+-]?[ \t]*(.*)\n((?:>.*\n?)+)", text, re.M):
        title = m.group(1).strip()
        body = re.sub(r"^> ?", "", m.group(2), flags=re.M).strip().split("\n\n")[0].replace("\n", " ")
        if title:
            out.append((title, body))
            continue
        lead = re.match(r"((?:\*\*[^*]+\*\*[^:*]{0,15}){1,3}|[A-Z][^:.()$]{1,50}):\s+(.+)", body)
        if lead and (lead.group(1).startswith("**") or len(lead.group(1).split()) <= 5):
            out.append((lead.group(1), lead.group(2)))
    for m in re.finditer(r"^\|\s*Term\s*\|\s*(?:Meaning|Definition)\s*\|\s*\n\|[-:| ]+\|\s*\n((?:\|.*\n?)+)", text, re.M):
        for row in m.group(1).splitlines():
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", row.strip().strip("|"))]
            if len(cells) >= 2 and cells[0] and cells[1]:
                out.append((cells[0], cells[1]))
    clean = lambda x: re.sub(r"\s+", " ", GLOSS_CITE.sub("", x)).strip()
    res = []
    for t, d in out:
        t = re.sub(r"[*_`]", "", clean(t)).strip(" :")
        d = clean(d)
        d = d[0].upper() + d[1:] if d else d
        if t and d and len(t) <= 80:
            res.append((t, d if d.endswith((".", "?", "!", ")", "$")) else d + "."))
    return res


def course_glossary(c, texts):
    """Alphabetical glossary for a course page, each term linked to the lectures that define it."""
    dest = out_path(c["hub"])
    terms = collections.OrderedDict()
    for g in c["guides"]:
        for t, d in glossary_entries(texts[g["rel"]]):
            e = terms.setdefault(t.lower(), {"term": t, "def": d, "lec": []})
            if g["label"] not in [l for l, _ in e["lec"]]:
                e["lec"].append((g["label"], rel_url(dest, out_path(g["rel"]))))
    if not terms:
        return ""
    md = []
    for e in sorted(terms.values(), key=lambda e: e["term"].lower().lstrip("\"'(")):
        links = ", ".join(f"[{l}]({u.replace(' ', '%20')})" for l, u in e["lec"])
        md.append(f'{e["term"]}\n\n:   {e["def"]} <span class="glec">{links}</span>\n')
    return render("\n".join(md))


def lecture_list(labels):
    """["Lecture 01", "Lecture 02", "Lecture 03", "Lecture 05"] -> ["Lectures 01–03, 05"]."""
    nums = [re.fullmatch(r"Lecture (\d+)", l) for l in labels]
    if not labels or not all(nums):
        return labels
    ns = sorted(int(m.group(1)) for m in nums)
    w = len(nums[0].group(1))
    runs, start = [], ns[0]
    for a, b in zip(ns, ns[1:] + [None]):
        if b != a + 1:
            runs.append(f"{start:0{w}d}" if start == a else f"{start:0{w}d}–{a:0{w}d}")
            start = b
    return [("Lecture " if len(ns) == 1 else "Lectures ") + ", ".join(runs)]


def course_page(c):
    dest = out_path(c["hub"])
    n = len(c["guides"])
    meta = " · ".join(x for x in (c["dept"], f"Guides written {c['quarter']}" if c["quarter"] else "",
                                  f"{n} study guide{'s' * (n != 1)}") if x)
    out = [f'<h1><span class="code">{esc(c["code"])}</span> {esc(c["title"])}</h1>', f'<p class="meta">{esc(meta)}</p>',
           f'<section class="course-search"><div id="pagefind" data-course="{esc(c["code"])}"></div></section>',
           '<h2 id="lectures">Lectures</h2><ol class="lectures">']
    for g in c["guides"]:
        pv = f'<span class="preview">{preview_html(g["preview"])}</span>' if g.get("preview") else ""
        out.append(f'<li><a href="{rel_url(dest, out_path(g["rel"]))}"><span class="num">{esc(g["label"])}</span>'
                   f'<span class="lbody"><span class="ltitle">{esc(g["title"])}</span>{pv}</span>'
                   f'<span class="rt">{g.get("minutes", "")} min</span></a></li>')
    out.append("</ol>")
    out.append('<section class="readings"><h2 id="readings">Assigned readings</h2>')
    if c.get("readings"):
        out.append('<p class="hint">Not included here: use your own course copy.</p><ul>')
        for apa, labels in c["readings"]:
            used = f'<span class="rlec">{esc(", ".join(labels))}</span>' if labels else ""
            out.append(f'<li><p class="apa">{apa_html(apa)}</p>{used}</li>')
        out.append("</ul>")
    else:
        out.append('<p class="hint">No listed readings for this course.</p>')
    out.append("</section>")
    gl = c.get("glossary", "")
    out.append('<section class="glossary"><h2 id="glossary">Glossary</h2>')
    out.append('<p class="hint">Terms defined in this course\'s study guides, with the lectures that define them.</p>'
               + gl if gl else '<p class="hint">No glossary terms found in this course\'s guides yet.</p>')
    out.append("</section>")
    # Left sidebar, like a guide's contents: the page's own headings.
    side = ('<details class="toc" open><summary>Contents</summary><ol>'
            '<li class="l2"><a href="#lectures">Lectures</a></li>'
            '<li class="l2"><a href="#readings">Assigned readings</a></li>'
            '<li class="l2"><a href="#glossary">Glossary</a></li></ol></details>')
    crumbs = crumbs_html(dest, [("Courses", "courses.html"), (c["code"], None)], "crumbs side-crumbs")
    page(dest, f'{c["code"]}: {c["title"]}',
         f'<div class="guide-wrap"><aside><div class="side">{crumbs}{side}</div></aside>'
         f'<main class="course">{"".join(out)}</main></div>', "course", "",
         extra_head=PAGEFIND_HEAD.format(root=rel_url(dest, "index.html")[: -len("index.html")]) + MATH_HEAD,
         desc=f'{n} lecture study guides for {c["code"]} {c["title"]} at UC San Diego.')


def toc(body):
    heads = re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', body, re.S)
    if len(heads) < 3:
        return ""
    items = "".join(f'<li class="l{lvl}"><a href="#{i}">{esc(strip_tags(t))}</a></li>' for lvl, i, t in heads)
    return f'<details class="toc" open><summary>Contents</summary><ol>{items}</ol></details>'


CITE_NOTE = ('<p class="cite-note">Tags like <span class="cite" tabindex="0" data-tip="Slide 14 of this lecture\'s slide deck. '
             'Not included here: use your own course copy.">S14</span> point to slide numbers in this lecture\'s slide deck '
             '(or pages of an assigned reading). Slides and readings are not distributed here; find them in your own course materials. '
             'Hover or tap a tag to see which file it means.</p>')


# Arriving from search (?highlight=term): mark the searched words and scroll to the first one
# (after the section heading the result pointed at, if any), outlining its paragraph.
HIGHLIGHT = """<script type="module">
if (new URLSearchParams(location.search).has("highlight")) {
  const { default: PagefindHighlight } = await import("{root}pagefind/pagefind-highlight.js").catch(() => ({}));
  if (PagefindHighlight) {
    new PagefindHighlight({ highlightParam: "highlight", addStyles: false });
    setTimeout(() => {
      const marks = [...document.querySelectorAll("main.guide mark.pagefind-highlight")]
        .filter((m) => m.offsetParent && !m.closest("[hidden], .math, h1, h2, h3, h4") && m.closest("p, li, td"));
      const head = location.hash && document.getElementById(decodeURIComponent(location.hash.slice(1)));
      const first = marks.find((m) => !head || head.compareDocumentPosition(m) & Node.DOCUMENT_POSITION_FOLLOWING) || marks[0];
      if (!first) return;
      const block = first.closest("p, li, td, .callout") || first;
      first.closest("details")?.setAttribute("open", "");
      block.classList.add("search-hit");
      block.scrollIntoView({ block: "center" });
    }, 400);
  }
}
</script>"""


def guide_page(c, i, texts, pages, dates):
    g = c["guides"][i]
    dest = out_path(g["rel"])
    body = g["body"]
    nav = []
    if i > 0:
        p = c["guides"][i - 1]
        nav.append(f'<a class="prev" href="{rel_url(dest, out_path(p["rel"]))}"><small>← Previous</small>{esc(p["label"])}: {esc(p["title"])}</a>')
    else:
        nav.append("<span></span>")
    if i + 1 < len(c["guides"]):
        q = c["guides"][i + 1]
        nav.append(f'<a class="next" href="{rel_url(dest, out_path(q["rel"]))}"><small>Next →</small>{esc(q["label"])}: {esc(q["title"])}</a>')
    tools = ('<div class="tools">'
             '<button type="button" id="answers" hidden>Show all answers</button>'
             '</div>')
    # The guide's own "# COGS X — Lecture N: Topic" heading is replaced by a designed header:
    # course and lecture as a small line above, the topic as the title, then course name and length.
    body = re.sub(r"<h1[^>]*>.*?</h1>", "", body, count=1, flags=re.S)
    course_url = rel_url(dest, out_path(c["hub"]))
    meta = " · ".join(x for x in (esc(c["title"]), esc(c["school"]), esc(c["quarter"]), f'{g["minutes"]} min read') if x)
    head = (f'<header class="guide-head"><p class="eyebrow" data-pagefind-ignore><a href="{course_url}">{esc(c["code"])}</a>'
            f'<span class="sep" aria-hidden="true">·</span><span>{esc(g["label"])}</span></p>'
            f'<h1>{esc(g["title"] or strip_tags(g["h1"]))}</h1><p class="gmeta" data-pagefind-ignore>{meta}</p></header>')
    crumbs = crumbs_html(dest, [("Courses", "courses.html"), (c["code"], out_path(c["hub"])), (g["label"], None)],
                         "crumbs side-crumbs")
    content = (f'<div class="progress" aria-hidden="true"><div id="bar"></div></div>'
               f'<div class="guide-wrap"><aside><div class="side">{crumbs}{toc(body)}</div></aside>'
               f'<main class="guide" data-pagefind-body>'
               # Search filters and the term shown in results (one hidden span each, so commas in values are safe).
               f'<span data-pagefind-filter="school" hidden>{esc(c["school"])}</span>'
               f'<span data-pagefind-meta="school" hidden>{esc(c["school"])}</span>'
               f'<span data-pagefind-filter="department" hidden>{esc(c["dept"])}</span>'
               f'<span data-pagefind-filter="course" hidden>{esc(c["code"])}</span>'
               + (f'<span data-pagefind-filter="term" hidden>{esc(c["quarter"])}</span>'
                  f'<span data-pagefind-meta="term" hidden>{esc(c["quarter"])}</span>' if c["quarter"] else "") +
               # Search results show this title (course, lecture, topic), not the page's bare topic heading.
               f'<span data-pagefind-meta="title" hidden>{esc(c["code"] + " " + g["label"] + ": " + (g["title"] or strip_tags(g["h1"])))}</span>'
               f'{head}{tools}{CITE_NOTE}{body}<nav class="pager">{"".join(nav)}</nav></main></div>')
    root = rel_url(dest, "index.html")[: -len("index.html")]
    content += HIGHLIGHT.replace("{root}", root)
    page(dest, strip_tags(g["h1"]), content, "guide", "", MATH_HEAD, (dates.get(g["rel"]) or "")[:10],
         desc=re.sub("[\x02\x03]", "", g.get("preview") or "") or BLURB)


def report_href(dest, title):
    """The header menu's "Report a problem": opens the Report page about the page at dest."""
    if dest == "report.html":
        return "report.html"
    q = urlencode({"page": URL + quote(dest), "title": title})
    return f'{rel_url(dest, "report.html")}?{html.escape(q)}'


def report_page():
    """Report a problem with a page. The form is turned into a pre-filled GitHub issue (template
    .github/ISSUE_TEMPLATE/report.yml); filing it needs a GitHub account."""
    types = ["Something on the page is broken", "Incorrect information", "Missing or unclear information",
             "Malicious or inappropriate content", "Other"]
    opts = "".join(f'<option>{esc(t)}</option>' for t in types)
    body = f"""<h1>Report a problem</h1>
<p class="meta">Reports become issues in this site's GitHub repository, where they're reviewed and fixed.</p>
<form id="report" class="report-form">
<label>Page<input id="r-page" name="page" readonly></label>
<label>What kind of problem?<select id="r-type" name="type" required>{opts}</select></label>
<label>Describe the problem<textarea id="r-desc" name="description" rows="6" required
 placeholder="What's wrong, and where on the page (a section name or slide tag helps)."></textarea></label>
<button type="submit">Continue on GitHub</button>
<p class="hint">GitHub opens with your report filled in; review it and click <b>Create</b>. You need a free GitHub account to file it.</p>
</form>"""
    page("report.html", "Report a problem", f'<main class="doc report-page">{body}</main>', "doc")


def settings_page():
    """Reading settings, saved in this browser only (localStorage). A later home for
    other per-reader settings and saved progress."""
    sizes = [("0.92", "Small"), ("1", "Default"), ("1.08", "Large"), ("1.16", "Larger"), ("1.24", "Largest")]
    size_opts = "".join(f'<label><input type="radio" name="size" value="{v}"> {n}</label>' for v, n in sizes)
    body = f"""<h1>Settings</h1>
<p class="meta">Saved in this browser only. Nothing is sent anywhere, and they apply to every page on this device.</p>
<section class="setting"><h2>Theme</h2><div class="choices">
<label><input type="radio" name="theme" value=""> Match my device</label>
<label><input type="radio" name="theme" value="light"> Light</label>
<label><input type="radio" name="theme" value="dark"> Dark</label></div></section>
<section class="setting"><h2>Colors</h2><p class="hint">Works with light and dark.</p><div class="choices">
<label><input type="radio" name="scheme" value=""> Default</label>
<label><input type="radio" name="scheme" value="ucsd"> UC San Diego</label></div></section>
<section class="setting"><h2>Text size</h2><p class="hint">For study guides.</p><div class="choices">{size_opts}</div></section>
<section class="setting"><h2>Font</h2><p class="hint">For study guides.</p><div class="choices">
<label><input type="radio" name="serif" value="0"> Sans-serif</label>
<label><input type="radio" name="serif" value="1"> Serif</label></div></section>
<section class="setting"><h2>Preview</h2>
<div class="guide sample"><p>Principal component analysis rotates the original axes onto the directions of greatest variance.
The first component captures the most variance, and each later one captures the most of what remains.</p></div></section>
<section class="setting"><h2>Saved data</h2>
<p class="hint">Ticked items in the guides' "Know for the exam" checklists are remembered per guide. <span id="checks-count"></span></p>
<div class="choices"><button type="button" id="clear-checks">Clear saved checklists</button>
<button type="button" id="reset-settings">Reset all settings</button></div></section>"""
    page("settings.html", "Settings", f'<main class="doc settings">{body}</main>', "doc")


def contribute_page(texts, pages):
    if CONTRIB not in texts:
        return
    body = render(prepare(CONTRIB, texts[CONTRIB], pages))
    page("contribute.html", "Contribute a course", f'<main class="doc">{body}</main>', "doc")


def main():
    files = listed_files()
    pages = {f for f in files if f == "README.md" or f == CONTRIB or is_hub(f) or is_guide(f)}
    pages = {f for f in pages if os.path.isfile(os.path.join(ROOT, f))}
    courses, texts = course_data(sorted(pages))
    sources = source_index(pages)
    dates = last_updated(pages)
    for c in courses.values():  # render every guide once; the course page uses its summary and length
        for g in c["guides"]:
            g["course"] = c["code"]
            g["body"] = render(prepare(g["rel"], texts[g["rel"]], pages, sources))
            g["preview"] = preview(g["body"])
            words = len(re.findall(r"\w+", strip_tags(g["body"])))
            g["minutes"] = max(1, round(words / 230))
    course_readings(courses, texts, sources)
    for c in courses.values():
        c["glossary"] = course_glossary(c, texts)
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in ("style.css", "site.js", "graph.js", "sw.js", "logo.svg", "og.png"):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
    home(courses, texts, pages, dates)
    contribute_page(texts, pages)
    settings_page()
    about_page()
    search_page()
    report_page()
    count = 7
    for c in courses.values():
        course_page(c)
        count += 1
        for i in range(len(c["guides"])):
            guide_page(c, i, texts, pages, dates)
            count += 1
    print(f"{count} pages -> {os.path.relpath(OUT, ROOT)}/")


if __name__ == "__main__":
    main()
