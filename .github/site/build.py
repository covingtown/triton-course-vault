#!/usr/bin/env python3
"""Build the study-guide website from the repo into _site/.

Renders README.md, every course hub page and every lecture study guide to HTML the
way Obsidian shows them: callouts (collapsible quiz answers included), math (KaTeX),
Mermaid diagrams and checklists. Needs Python 3 (standard library) and pandoc.

    python3 .github/site/build.py [output folder, default _site]

Links to files that aren't in the repo (slides, quizzes, readings) become plain text,
and slide citations such as S14 become small tags.
"""
import html, os, re, shutil, subprocess, sys
from urllib.parse import quote, unquote

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_site"))
SITE_TITLE = "Triton Course Vault"


def repo_files():
    """Markdown files the site publishes: README, course hub pages, study guides."""
    try:
        listed = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True,
                                check=True).stdout.decode().split("\0")
    except (OSError, subprocess.CalledProcessError):
        listed = [os.path.relpath(os.path.join(dp, f), ROOT)
                  for dp, _, fs in os.walk(os.path.join(ROOT, "courses")) for f in fs]
        listed.append("README.md")
    pages = []
    for f in listed:
        parts = f.split("/")
        if f == "README.md":
            pages.append(f)
        elif len(parts) == 3 and parts[0] == "courses" and parts[2] == parts[1] + ".md":
            pages.append(f)
        elif parts[0] == "courses" and "Lectures" in parts and "Study Guide" in parts[-1] and f.endswith(".md"):
            pages.append(f)
    return sorted(set(p for p in pages if os.path.isfile(os.path.join(ROOT, p))))


def out_path(rel):
    return "index.html" if rel == "README.md" else (
        rel[:-len(f"{os.path.basename(os.path.dirname(rel))}.md")] + "index.html"
        if rel.count("/") == 2 else rel[:-3] + ".html")


def rel_url(frm, to):
    """URL from page `frm` to page `to` (both output paths), spaces encoded."""
    return quote(os.path.relpath(to, os.path.dirname(frm) or "."))


WIKI = re.compile(r"(!?)\[\[([^\]|#\\]+)(#[^\]|\\]*)?(?:\\?\|([^\]]*))?\]\]")
MDLINK = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)\s]+?)(#[^)\s]*)?\)")


def prepare(rel, text, pages):
    """Obsidian Markdown -> pandoc Markdown: drop %% comments and frontmatter, resolve
    links. Links to published pages point at their .html; other links become text."""
    me = out_path(rel)
    here = os.path.dirname(rel)
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)
    text = re.sub(r"[ \t]*%%.*?%%", "", text, flags=re.S)

    def target(t):
        p = os.path.normpath(os.path.join(here, t))
        for c in (p, p + ".md"):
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

    text = WIKI.sub(wiki, text)
    return MDLINK.sub(md, text)


def render(md_text):
    r = subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_dollars+task_lists+pipe_tables+raw_html-implicit_figures-blank_before_blockquote",
         "-t", "html5", "--katex", "--wrap=none",
         "--lua-filter", os.path.join(HERE, "callouts.lua")],
        input=md_text.encode(), capture_output=True)
    if r.returncode:
        raise RuntimeError(r.stderr.decode())
    return r.stdout.decode()


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="{root}style.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
const dark = matchMedia("(prefers-color-scheme: dark)").matches;
mermaid.initialize({{ startOnLoad: true, theme: dark ? "dark" : "default" }});
</script>
<script>
addEventListener("DOMContentLoaded", () => {{
  for (const el of document.querySelectorAll(".math")) {{
    const display = el.classList.contains("display");
    try {{ katex.render(el.textContent, el, {{ displayMode: display, throwOnError: false }}); }} catch (e) {{}}
  }}
}});
</script>
</head>
<body>
<nav class="crumbs">{crumbs}</nav>
<main>
{body}
</main>
<footer>Built from the repository on every push.</footer>
</body>
</html>
"""


def crumbs(rel, titles):
    me = out_path(rel)
    root = rel_url(me, "index.html")
    if rel == "README.md":
        return f'<span>{SITE_TITLE}</span>'
    parts = [f'<a href="{root}">{SITE_TITLE}</a>']
    course = rel.split("/")[1]
    hub = f"courses/{course}/{course}.md"
    if rel != hub and hub in titles:
        parts.append(f'<a href="{rel_url(me, out_path(hub))}">{html.escape(course)}</a>')
    parts.append(f"<span>{html.escape(titles.get(rel, ''))}</span>")
    return " / ".join(parts)


def main():
    pages = repo_files()
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copy(os.path.join(HERE, "style.css"), os.path.join(OUT, "style.css"))
    texts = {p: open(os.path.join(ROOT, p), encoding="utf-8").read() for p in pages}
    titles = {}
    for p, t in texts.items():
        m = re.search(r"^# (.+)$", t, re.M)
        titles[p] = re.sub(r"[*_`]", "", m.group(1)).strip() if m else os.path.splitext(os.path.basename(p))[0]
    for p in pages:
        dest = os.path.join(OUT, out_path(p))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        root = quote(os.path.relpath(OUT, os.path.dirname(dest))) + "/" if os.path.dirname(dest) != OUT else ""
        body = render(prepare(p, texts[p], pages))
        open(dest, "w", encoding="utf-8").write(PAGE.format(
            title=html.escape(titles[p]), root=root, crumbs=crumbs(p, titles), body=body))
    print(f"{len(pages)} pages -> {os.path.relpath(OUT, ROOT)}/")


if __name__ == "__main__":
    main()
