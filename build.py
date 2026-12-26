#!/usr/bin/env python3
"""Static site builder.  Usage:  python build.py
Reads content/articles/*.md and content/projects.json
Writes index.html and articles/<slug>.html."""
import json, re, html, datetime, pathlib
import markdown

# ── CONFIG ─────────────────────────────────────
NAME = "Mohamed Sobhi"
ROLE = "Remote Sensing Engineer"
ORG = "Digital Smart Tree"
LOCATION = "Cairo, Egypt"
TAGLINE = "Articles and tutorials on remote sensing, geospatial data and machine learning."
BIO = ("Hi, I'm Mohamed Sobhi, a Geospatial Data Engineer with a strong interest in Remote Sensing, GIS, Artificial Intelligence, and Computer Vision. I'm passionate about developing intelligent solutions using Machine Learning and Deep Learning, turning complex data into meaningful insights and real-world applications. Beyond geospatial technologies, I'm also interested in software engineering, system design, and building scalable solutions that connect AI with practical problems.")
SIDEBAR_TAGLINE = "Remote Sensing | GIS & Geospatial Data Engineering | GeoAI | Computer Vision | Machine Learning | Backend Development"
DEFAULT_CATEGORY = "Articles"
SITE_URL = ""   # e.g. "https://yourname.github.io" – enables sitemap.xml and canonical links
MEDIUM = "https://medium.com/@mo.sob7y111"
GITHUB = "https://github.com/Mohamed7u3"
LINKEDIN = "https://linkedin.com/in/mohamed-sobhi-gis-developer"
EMAIL = "mo.sob7y111@gmail.com"
PHONE, PHONE_TEL = "+20 114 728 4401", "+201147284401"
MEETING_URL = "https://calendar.app.google/qkPS5xgH4KabdmG89"   # paste your Calendly / Google Calendar booking link; if empty the button opens an email
# ───────────────────────────────────────────────

ROOT = pathlib.Path(__file__).parent
e = html.escape
CALLOUT = re.compile(r"<blockquote>\s*<p>\[!(\w+)\][ \t]*\n?(.*?)</blockquote>", re.S)

def flat(tokens):
    out = []
    for t in tokens:
        out += flat(t["children"]) if t["level"] < 2 else [t]
    return out

def toc_html(tokens):
    if not tokens: return ""
    def rec(ts): return "<ul>" + "".join(f'<li><a href="#{t["id"]}">{e(t["name"])}</a>{rec(t["children"]) if t["children"] else ""}</li>' for t in ts) + "</ul>"
    return f'<aside class="toc" aria-label="On this page"><p class="toc-h">On this page</p>{rec(tokens)}</aside>'

def load_articles():
    out = []
    for f in sorted((ROOT/"content/articles").glob("*.md")):
        if f.name.startswith("_"): continue
        raw = f.read_text(encoding="utf-8-sig")
        m = re.match(r"---\s*\n(.*?)\n---\s*\n(.*)", raw, re.S)
        meta, body = {}, (m.group(2) if m else raw)
        if m:
            for line in m.group(1).splitlines():
                if ":" in line:
                    k, v = line.split(":", 1); meta[k.strip().lower()] = v.strip().strip("\"'")
        if meta.get("draft", "").lower() == "true": continue
        body = re.sub(r"\A\s*#\s+[^\n]*\n", "", body)          # drop a leading "# Title" (the page already has one)
        md = markdown.Markdown(extensions=["fenced_code", "tables", "toc", "sane_lists", "attr_list"],
                               extension_configs={"toc": {"toc_depth": "2-3"}})
        content = CALLOUT.sub(lambda c: f'<div class="callout {c.group(1).lower()}"><p class="callout-title">{c.group(1).title()}</p><p>{c.group(2)}</div>', md.convert(body))
        words = len(re.findall(r"\w+", body))
        out.append(dict(
            slug=f.stem, title=meta.get("title", f.stem), date=meta.get("date", "1970-01-01"),
            summary=meta.get("summary", ""), image=meta.get("image", ""), link=meta.get("link", ""),
            category=meta.get("category", DEFAULT_CATEGORY),
            tags=[t.strip(" \"'") for t in meta.get("tags", "").strip("[]").split(",") if t.strip()],
            read=f"{max(1, round(words/200))} min read", html=content, toc=toc_html(flat(md.toc_tokens))))
    return sorted(out, key=lambda a: a["date"], reverse=True)

def fmt(d):
    try: return datetime.date.fromisoformat(d).strftime("%d %b %Y")
    except ValueError: return d

def href(a, root): return a["link"] or f'{root}articles/{a["slug"]}.html'

def sidebar(arts, root, cur):
    def page(path, label):
        c = ' class="cur" aria-current="page"' if cur == path else ""
        return f'<li><a href="{root}{path}"{c}>{label}</a></li>'
    groups = {}
    for a in arts: groups.setdefault(a["category"], []).append(a)
    tree = ""
    for cat, items in groups.items():
        lis = "".join(
            f'<li class="nav-art" data-s="{e((a["title"]+" "+a["summary"]+" "+" ".join(a["tags"])+" "+cat).lower())}">'
            f'<a href="{href(a, root)}"{" target=_blank rel=noopener" if a["link"] else ""}{" class=cur aria-current=page" if cur == "articles/"+a["slug"]+".html" else ""}>{e(a["title"])}</a></li>'
            for a in items)
        tree += f'<details{" open" if any(cur == "articles/"+a["slug"]+".html" for a in items) else ""}><summary>{e(cat)}</summary><ul>{lis}</ul></details>'
    if not tree: tree = '<p class="side-empty">Articles coming soon.</p>'
    return f'''<aside class="side" id="side">
<div class="profile"><a href="{root}index.html"><img src="{root}images/photo-square.jpg" alt="Portrait of {NAME}" width="220" height="220"></a><a class="site" href="{root}index.html">{NAME}</a><p>{e(SIDEBAR_TAGLINE)}</p></div>
<button id="theme" class="sw" type="button" role="switch" aria-label="Dark mode"><span class="ico">☾</span><span class="knob"></span></button>
<input id="q" type="search" placeholder="Search articles" aria-label="Search articles" autocomplete="off">
<nav aria-label="Site"><ul class="pages">{page("index.html","Home")}{page("gallery.html","Gallery")}</ul>
<p class="grp">Articles</p>{tree}</nav></aside>'''

def layout(title, desc, content, arts, root="", path="", og="website", toc=""):
    canon = f'<link rel="canonical" href="{SITE_URL}/{path}">' if SITE_URL else ""
    meet = MEETING_URL or f"mailto:{EMAIL}?subject=Meeting%20request"
    mx = ' target="_blank" rel="noopener"' if meet.startswith("http") else ""
    hl = ('<script src="https://cdnjs.cloudflare.com/ajax/libs/highlight.js/11.9.0/highlight.min.js" defer></script>' if og == "article" else "")
    return f"""<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:type" content="{og}">
{canon}
<script>try{{var t=localStorage.getItem('theme')||'dark';document.documentElement.dataset.theme=t}}catch(e){{}}</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}css/style.css">
</head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="mbar"><button id="menu" type="button" aria-controls="side" aria-expanded="false">☰ Menu</button><span>{NAME}</span></div>
<div class="layout">{sidebar(arts, root, path)}
<div class="main" id="main"><div class="doc-grid"><div class="doc">{content}
<footer class="foot">© {datetime.date.today().year} {NAME} · {LOCATION}</footer></div>{toc}</div></div></div>
<a class="meet" href="{meet}"{mx}>Schedule a meeting</a>
{hl}<script src="{root}js/script.js" defer></script></body></html>"""

def item(a, root=""):
    thumb = f'<img class="thumb" src="{root}{e(a["image"])}" alt="">' if a["image"] else ""
    ext = ' target="_blank" rel="noopener"' if a["link"] else ""
    meta = " · ".join([fmt(a["date"]), a["category"]] + a["tags"])
    return (f'<article class="item">{thumb}<div><h3><a href="{href(a, root)}"{ext}>{e(a["title"])}</a></h3>'
            f'<p class="meta">{e(meta)}</p><p>{e(a["summary"])}</p></div></article>')

def project(p):
    links = " ".join(f'<a href="{e(l["url"])}" target="_blank" rel="noopener">{e(l["label"])}</a>' for l in p["links"])
    return (f'<article class="item"><div><h3>{e(p["title"])}</h3><p class="meta">{e(p["tag"])} · {e(p["date"])}</p>'
            f'<p>{e(p["desc"])}</p><p class="meta">{e(", ".join(p["stack"]))}</p>{f"<p>{links}</p>" if links else ""}</div></article>')

def build():
    arts = load_articles()
    projs = json.loads((ROOT/"content/projects.json").read_text(encoding="utf-8-sig"))
    (ROOT/"articles").mkdir(exist_ok=True)
    for f in (ROOT/"articles").glob("*.html"): f.unlink()
    (ROOT/"projects.html").unlink(missing_ok=True)
    (ROOT/"about.html").unlink(missing_ok=True)
    L = lambda t, d, c, *a, **k: layout(t, d, c, arts, *a, **k)
    local = [a for a in arts if not a["link"]]

    for i, a in enumerate(local):
        newer = local[i-1] if i > 0 else None
        older = local[i+1] if i+1 < len(local) else None
        pn = ('<nav class="pn" aria-label="More articles">' + (f'<a href="{older["slug"]}.html">← {e(older["title"])}</a>' if older else "<span></span>")
              + (f'<a href="{newer["slug"]}.html">{e(newer["title"])} →</a>' if newer else "") + "</nav>")
        content = f'''<p class="crumb"><a href="../index.html">Home</a> / {e(a["category"])}</p><h1>{e(a["title"])}</h1>
<p class="meta">{e(" · ".join([fmt(a["date"]), a["read"]] + a["tags"]))}</p>
<div class="prose">{a["html"]}</div>
<div class="byline"><img src="../images/photo-square.jpg" alt="" width="44" height="44"><p><strong>{NAME}</strong><br>{ROLE}, {ORG}</p></div>{pn}'''
        (ROOT/f"articles/{a['slug']}.html").write_text(
            L(f'{a["title"]} - {NAME}', a["summary"] or a["title"], content, "../", f'articles/{a["slug"]}.html', "article", a["toc"]), encoding="utf8")

    def ext(a): return ' target="_blank" rel="noopener"' if a["link"] else ""
    recent = ('<ol class="recent">' + "".join(f'<li><a href="{href(a, "")}"{ext(a)}>{e(a["title"])}</a> <span class="meta">{fmt(a["date"])} · {e(a["category"])}</span></li>' for a in arts[:6]) + '</ol><p class="muted">More articles are coming…</p>') if arts else \
        f'<p>New articles are coming soon. In the meantime, you can read my earlier writing on <a href="{MEDIUM}" target="_blank" rel="noopener">Medium</a>.</p>'
    def pli(q):
        lk = " ".join(f'<a href="{e(l["url"])}" target="_blank" rel="noopener">{e(l["label"])}</a>' for l in q["links"])
        return f'<li><strong>{e(q["title"])}</strong><br>{e(q["desc"])}<br><span class="meta">{e(q["tag"])} · {e(q["date"])} · {e(", ".join(q["stack"]))}</span>{"<br>" + lk if lk else ""}</li>'
    contact = (f'<ul class="plain"><li>Email: <a href="mailto:{EMAIL}">{EMAIL}</a></li><li>Phone: <a href="tel:{PHONE_TEL}">{PHONE}</a></li>'
               f'<li><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a> · <a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a> · <a href="{MEDIUM}" target="_blank" rel="noopener">Medium</a></li></ul>')
    home = (f'<h1>Home</h1><h2 id="about">About me</h2><p>{e(BIO)}</p><h2 id="recent">Recent Articles</h2>{recent}'
            f'<h2 id="projects">Projects</h2><ul class="projlist">{"".join(pli(q) for q in projs)}</ul><h2 id="contact">Contact</h2>{contact}')
    toc = toc_html([{"id": i, "name": n, "level": 2, "children": []} for i, n in [("about", "About me"), ("recent", "Recent Articles"), ("projects", "Projects"), ("contact", "Contact")]])
    (ROOT/"index.html").write_text(L(f"{NAME} - {ROLE}", TAGLINE, home, "", "index.html", toc=toc), encoding="utf8")

    if SITE_URL:
        urls = [""] + [f"articles/{a['slug']}.html" for a in local]
        (ROOT/"sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
            + "".join(f"<url><loc>{SITE_URL}/{u}</loc></url>" for u in urls) + "</urlset>", encoding="utf8")
    print(f"Built {len(arts)} article(s).")

if __name__ == "__main__":
    build()