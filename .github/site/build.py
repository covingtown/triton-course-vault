#!/usr/bin/env python3
"""Build the study-guide website from the repo into _site/.

    python3 .github/site/build.py [output folder, default _site]

Pages:
  index.html                  home: README intro, search, course cards by department
  courses/<C>/index.html      one per course: quarter, exams, the lecture list
  courses/<C>/.../*.html      one per study guide, rendered as Obsidian shows it
                              (callouts and collapsible answers, KaTeX math, Mermaid),
                              with a contents sidebar, previous/next and last-updated date
  contribute.html             the course-inbox instructions

Needs Python 3 (standard library) and pandoc. Search is added afterwards by Pagefind
(`npx pagefind --site _site`), which the GitHub Action runs. Links to files that are not
in the repo (slides, quizzes, readings) become plain text; slide citations become tags.
"""
import collections, html, os, re, shutil, subprocess, sys
from urllib.parse import quote, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_site"))
SITE = "Triton Course Vault"
REPO = "https://github.com/covingtown/triton-course-vault"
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
    """Date of the last commit that touched each file (YYYY-MM-DD)."""
    try:
        out = subprocess.run(["git", "-c", "core.quotepath=off", "log", "--format=%x00%cs", "--name-only"],
                             cwd=ROOT, capture_output=True, check=True).stdout.decode()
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


def prepare(rel, text, pages):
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
        kind = "cite" if t.lower().endswith(".pdf") else "missing"
        return f'<span class="{kind}" title="{html.escape(os.path.basename(t), quote=True)}">{html.escape(disp)}</span>'

    def md(m):
        disp, url = m.group(1), m.group(2)
        if re.match(r"[a-z][a-z0-9+.-]*:", url, re.I):
            return m.group(0)
        hit = target(unquote(url))
        if hit:
            return f"[{disp}]({rel_url(me, out_path(hit))})"
        return f'<span class="missing" title="Not in this repository">{disp}</span>'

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
                         "dept": next((n for p, n in DEPTS if code.startswith(p + " ")), "Other")}
    return courses, texts


# ------------------------------------------------------------------ page shell
HEAD = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<script>(function(){{var t=localStorage.getItem("tcv-theme");if(t)document.documentElement.dataset.theme=t;}})();</script>
<link rel="stylesheet" href="{root}style.css">
{extra_head}
</head>
<body class="{kind}">
<header class="top">
  <a class="brand" href="{root}index.html">{site}</a>
  <nav>
    <a href="{root}index.html#courses">Courses</a>
    <a href="{root}index.html#search">Search</a>
    <a href="{root}contribute.html">Contribute</a>
    <button id="theme" type="button" aria-label="Switch light or dark theme" title="Switch light or dark theme">◐</button>
  </nav>
</header>
{crumbs}
{content}
<footer>
  <a href="{repo}">Source on GitHub</a> · Rebuilt on every push{updated}
</footer>
<script src="{root}site.js"></script>
</body>
</html>
"""

MATH_HEAD = """<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
if (document.querySelector("pre.mermaid")) {
  const t = document.documentElement.dataset.theme;
  const dark = t ? t === "dark" : matchMedia("(prefers-color-scheme: dark)").matches;
  mermaid.initialize({ startOnLoad: false, theme: dark ? "dark" : "default" });
  mermaid.run();
}
</script>"""


def page(dest, title, content, kind, crumbs="", extra_head="", updated=""):
    root = rel_url(dest, "index.html")[: -len("index.html")]
    path = os.path.join(OUT, dest)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    nav = f'<nav class="crumbs">{crumbs}</nav>' if crumbs else ""
    upd = f" · Guide last updated {updated}" if updated else ""
    open(path, "w", encoding="utf-8").write(HEAD.format(
        title=html.escape(title), root=root, extra_head=extra_head, kind=kind, site=SITE,
        crumbs=nav, content=content, repo=REPO, updated=upd))


# ------------------------------------------------------------------ pages
def home(courses, texts, pages):
    readme = texts.get("README.md", f"# {SITE}\n")
    # The README's course table is replaced by search and the course cards.
    readme = re.sub(r"\n## Courses\n.*?(?=\n## |\Z)", "\n\n<!--CARDS-->\n", readme, flags=re.S)
    readme = "\n".join(l for l in readme.split("\n")
                       if "github.io" not in l and not l.startswith("> Generated by"))
    body = render(prepare("README.md", readme, pages))
    cards = ['<section id="search" class="search"><h2>Search the guides</h2><div id="pagefind"></div>'
             '<noscript>Search needs JavaScript.</noscript></section>', '<section id="courses">']
    by_dept = collections.OrderedDict((n, []) for _, n in DEPTS)
    for c in sorted(courses.values(), key=lambda c: natural(c["code"])):
        by_dept.setdefault(c["dept"], []).append(c)
    for dept, cs in by_dept.items():
        if not cs:
            continue
        cards.append(f'<h2>{esc(dept)}</h2><div class="cards">')
        for c in cs:
            n = len(c["guides"])
            cards.append(
                f'<a class="card" href="{rel_url("index.html", out_path(c["hub"]))}">'
                f'<span class="code">{esc(c["code"])}</span>'
                f'<span class="ctitle">{esc(c["title"])}</span>'
                f'<span class="cmeta">{esc(c["quarter"] or "Quarter unknown")} · {n} guide{"s" * (n != 1)}</span></a>')
        cards.append("</div>")
    cards.append("</section>")
    body = body.replace("<!--CARDS-->", "\n".join(cards))
    head = ('<link href="pagefind/pagefind-ui.css" rel="stylesheet">'
            '<script src="pagefind/pagefind-ui.js"></script>')
    page("index.html", SITE, f'<main class="home">{body}</main>', "home", extra_head=head)


def course_page(c):
    dest = out_path(c["hub"])
    n = len(c["guides"])
    meta = " · ".join(x for x in (c["dept"], c["quarter"], f"{n} study guide{'s' * (n != 1)}") if x)
    out = [f'<h1><span class="code">{esc(c["code"])}</span> {esc(c["title"])}</h1>', f'<p class="meta">{esc(meta)}</p>']
    if c["exams"]:
        out.append('<h2>Exams</h2><table><thead><tr><th>Exam</th><th>Date</th><th>Lectures</th></tr></thead><tbody>')
        out += [f'<tr><td>{esc(e.get("Exam"))}</td><td>{esc(e.get("Date"))}</td><td>{esc(e.get("Lectures"))}</td></tr>'
                for e in c["exams"]]
        out.append("</tbody></table>")
    out.append('<h2>Lectures</h2><ol class="lectures">')
    for g in c["guides"]:
        date = f'<span class="date">{esc(g["date"])}</span>' if g["date"] else ""
        out.append(f'<li><a href="{rel_url(dest, out_path(g["rel"]))}"><span class="num">{esc(g["label"])}</span>'
                   f'<span class="ltitle">{esc(g["title"])}</span>{date}</a></li>')
    out.append("</ol>")
    crumbs = f'<a href="{rel_url(dest, "index.html")}">Courses</a> / <span>{esc(c["code"])}</span>'
    page(dest, f'{c["code"]}: {c["title"]}', f'<main class="course">{"".join(out)}</main>', "course", crumbs)


def toc(body):
    heads = re.findall(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>', body, re.S)
    if len(heads) < 3:
        return ""
    items = "".join(f'<li class="l{lvl}"><a href="#{i}">{esc(strip_tags(t))}</a></li>' for lvl, i, t in heads)
    return f'<details class="toc" open><summary>Contents</summary><ol>{items}</ol></details>'


def guide_page(c, i, texts, pages, dates):
    g = c["guides"][i]
    dest = out_path(g["rel"])
    body = render(prepare(g["rel"], texts[g["rel"]], pages))
    nav = []
    if i > 0:
        p = c["guides"][i - 1]
        nav.append(f'<a class="prev" href="{rel_url(dest, out_path(p["rel"]))}"><small>← Previous</small>{esc(p["label"])}: {esc(p["title"])}</a>')
    else:
        nav.append("<span></span>")
    if i + 1 < len(c["guides"]):
        q = c["guides"][i + 1]
        nav.append(f'<a class="next" href="{rel_url(dest, out_path(q["rel"]))}"><small>Next →</small>{esc(q["label"])}: {esc(q["title"])}</a>')
    tools = ('<div class="tools"><button type="button" id="answers" hidden>Show all answers</button>'
             '<button type="button" onclick="print()">Print</button></div>')
    content = (f'<div class="guide-wrap"><aside>{toc(body)}</aside>'
               f'<main class="guide" data-pagefind-body data-pagefind-filter="course:{esc(c["code"])}">'
               f'{tools}{body}<nav class="pager">{"".join(nav)}</nav></main></div>')
    crumbs = (f'<a href="{rel_url(dest, "index.html")}">Courses</a> / '
              f'<a href="{rel_url(dest, out_path(c["hub"]))}">{esc(c["code"])}</a> / <span>{esc(g["label"])}</span>')
    page(dest, strip_tags(g["h1"]), content, "guide", crumbs, MATH_HEAD, dates.get(g["rel"]) or "")


def contribute_page(texts, pages):
    if CONTRIB not in texts:
        return
    body = render(prepare(CONTRIB, texts[CONTRIB], pages))
    page("contribute.html", "Contribute a course", f'<main class="doc">{body}</main>', "doc",
         '<a href="index.html">Courses</a> / <span>Contribute</span>')


def main():
    files = listed_files()
    pages = {f for f in files if f == "README.md" or f == CONTRIB or is_hub(f) or is_guide(f)}
    pages = {f for f in pages if os.path.isfile(os.path.join(ROOT, f))}
    courses, texts = course_data(sorted(pages))
    dates = last_updated(pages)
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in ("style.css", "site.js"):
        shutil.copy(os.path.join(HERE, f), os.path.join(OUT, f))
    home(courses, texts, pages)
    contribute_page(texts, pages)
    count = 2
    for c in courses.values():
        course_page(c)
        count += 1
        for i in range(len(c["guides"])):
            guide_page(c, i, texts, pages, dates)
            count += 1
    print(f"{count} pages -> {os.path.relpath(OUT, ROOT)}/")


if __name__ == "__main__":
    main()
