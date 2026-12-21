"""Lays the parts out as the website: ordinary files (pages, pictures, fonts, one stylesheet, one script).
Every path is relative, so the same files work in a sub-folder and at the root of a domain.
"""
import re, base64, hashlib, pathlib, shutil
from common import e
from settings import DOMAIN

HERE = pathlib.Path(__file__).parent; OUT = None
NAVP = {"work": "work/", "chatur": "chatur/", "journey": "journey/", "seats": "the-case/", "record": "record/", "stories": "story/", "paintings": "paintings/", "ideas": "ideas/", "credentials": "credentials/"}
HOME_OF = dict(NAVP, **{"method": "work/", "p-education": "work/", "p-work": "work/", "p-ai": "work/", "p-health": "work/", "demo": "chatur/", "chart": "record/", "gal": "paintings/"})
ALL = ["hero", "strip", "mq", "state", "work", "chatur", "journey", "case", "method", "record", "stories", "paintings", "ideas", "creds"]
PAGES = [  # folder, title, description for search and sharing, the parts on the page, the menu item it belongs to
    ("", "Samina Bano | Public policy entrepreneur", "Samina Bano is a public policy entrepreneur and the founder and CEO of RightWalk Foundation. She helps governments keep their promises to the poor.", ALL, None),
    ("work", "Policy work | Samina Bano", "On paper, on the ground: school seats, apprenticeships and public services through AI, and how I work with government.", ["work", "method"], "work"),
    ("chatur", "Chatur | Samina Bano", "Chatur is an AI agent on WhatsApp that does the steps of a government service with the citizen, not only answers the questions.", ["chatur"], "chatur"),
    ("journey", "Journey | Samina Bano", "From a village where girls were not sent to school to public policy in five states.", ["state", "journey"], "journey"),
    ("the-case", "Thirteen seats | Samina Bano", "Lucknow, 2015. Thirteen children, one school, and an order of the Supreme Court of India.", ["case"], "seats"),
    ("record", "On the record | Samina Bano", "What the count says and what others have said: the figures, their sources, the yearly chart and the public record.", ["record"], "record"),
    ("story", "My story | Samina Bano", "Ten moments, in my own words.", ["stories"], "stories"),
    ("paintings", "Painter. Aunt. Driver. | Samina Bano", "Three parts of who I am that no formal page mentions, and a gallery of my paintings.", ["paintings"], "paintings"),
    ("ideas", "Ideas, writing and talks | Samina Bano", "What I write and speak about: the last step of public policy, AI and poverty, and working with government.", ["ideas"], "ideas"),
    ("credentials", "Credentials | Samina Bano", "From engineering to public policy: fellowships, awards, committees and mentoring.", ["creds"], "credentials"),
]
HEADSCRIPT = '<script>document.documentElement.className+=" js";addEventListener("error",function(){var r=document.documentElement;r.className=r.className.replace(" js","")})</script>'
seen = {}


def pictures(t, root):
    def put(m):
        raw = base64.b64decode(m.group(1)); h = hashlib.sha1(raw).hexdigest()[:12]
        if h not in seen: (OUT / f"assets/img/{h}.jpg").write_bytes(raw); seen[h] = len(raw)
        return f"{root}assets/img/{h}.jpg"
    t = re.sub(r"data:image/jpeg;base64,([A-Za-z0-9+/=]+)", put, t)
    t = re.sub(r"<img (?![^>]*\bloading=)", '<img loading="lazy" decoding="async" ', t)
    lazy = '<img loading="lazy" decoding="async" '; i = t.find('class="fr on"')   # the first picture on the first screen is wanted at once
    if i >= 0: j = t.find(lazy, i); t = t[:j] + '<img fetchpriority="high" decoding="async" ' + t[j + len(lazy):]
    return t


def menu_links(t, root, cur):
    for k, path in NAVP.items():
        t = t.replace(f'href="#{k}" data-k="{k}"', f'href="{root}{path}" data-k="{k}"' + (' class="on" aria-current="page"' if k == cur else ""))
    return t.replace('class="wm" href="#top"', f'class="wm" href="{root or "./"}"') if root else t


def anchors(t, root, ids):
    def fix(m):
        x = m.group(1)
        if x in ids or x in ("connect", "main", "top") or x not in HOME_OF: return m.group(0)
        return f'href="{root}{HOME_OF[x]}' + ("" if x in NAVP else "#" + x) + '"'
    return re.sub(r'href="#([A-Za-z0-9_-]+)"', fix, t)


def page(P, slug, title, desc, keys, cur):
    root = "../" if slug else ""; url = DOMAIN + (slug + "/" if slug else "")
    body = "".join(P[k] for k in keys)
    if slug == "paintings":   # on its own page the wall shows every painting at once
        body = body.replace(" hidden data-m=", " data-m="); body = re.sub(r'<p style="margin-top:18px"><button class="pill line" type="button" id="galmore">.*?</button></p>', "", body)
    main = body + P["connect"]
    main = anchors(main, root, set(re.findall(r'\bid="([^"]+)"', main)))
    head = ('<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Samina Bano"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">'
            f'<meta property="og:url" content="{url}"><meta property="og:image" content="{DOMAIN}assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            '<meta property="og:image:alt" content="Samina Bano, public policy entrepreneur"><meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#141213">'
            f'<link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{root}assets/apple-touch-icon.png">'
            f'<link rel="preload" href="{root}assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin><link rel="stylesheet" href="{root}assets/site.css">{HEADSCRIPT}</head>')
    t = (head + '<body><a class="skip" href="#main">Skip to content</a>' + menu_links(P["head"], root, cur) + f'<main id="main">{main}</main>' + menu_links(P["menu"], root, cur) + P["enq"]
         + (P["view"] if "paintings" in keys else "") + f'<script src="{root}assets/site.js"></script></body></html>')
    t = pictures(t, root)
    for bad in ("\u2014", "\u2013", "data:image/jpeg"): assert bad not in t, (slug, bad)
    d = OUT / slug; d.mkdir(parents=True, exist_ok=True); (d / "index.html").write_text(t, encoding="utf-8"); return len(t)


def build(P, out, moments="Ten moments"):
    """P: the parts page.build() made. out: the folder to write the website into. moments: the count of stories in words, for the description of that page."""
    global OUT
    OUT = pathlib.Path(out); seen.clear()
    if OUT.exists(): shutil.rmtree(OUT)
    (OUT / "assets/img").mkdir(parents=True); (OUT / "assets/fonts").mkdir()
    shutil.copytree(HERE / "static", OUT, dirs_exist_ok=True)   # the sharing card and the two icons
    faces = []
    for name, f in zip(["inter", "newsreader", "newsreader-italic"], P["faces"]):
        m = re.search(r"url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)", f); (OUT / f"assets/fonts/{name}.woff2").write_bytes(base64.b64decode(m.group(1)))
        faces.append(f.replace(m.group(0), f"url(fonts/{name}.woff2)"))
    (OUT / "assets/site.css").write_text("\n".join(faces) + P["css"], encoding="utf-8"); (OUT / "assets/site.js").write_text(P["js"], encoding="utf-8")
    for slug, title, desc, keys, cur in PAGES: print("  page /" + (slug + "/" if slug else ""), page(P, slug, title, desc.replace("Ten moments", moments), keys, cur) // 1024, "KB")
    # the page GitHub shows for an address that does not exist. It stands alone, because it can be shown at any depth.
    (OUT / "404.html").write_text('<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | Samina Bano</title>'
        '<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#141213;color:#d3cec5;font:17px/1.55 "Helvetica Neue",Arial,sans-serif;text-align:center;padding:24px}'
        'h1{font:400 clamp(40px,8vw,76px)/1 Georgia,serif;color:#fffdf9;margin:0 0 14px}h1 em{color:#d4c5a2}a{display:inline-block;margin-top:22px;padding:13px 24px;border-radius:60px;background:#d4c5a2;color:#1c1814;text-decoration:none;font-size:14px;font-weight:500}</style></head>'
        '<body><main><h1>This page is <em>not here.</em></h1><p>The address may have changed. Everything else is where it was.</p><a id="home" href="/">Go to the first page</a></main>'
        '<script>var p=location.pathname.split("/");if(/github\\.io$/.test(location.hostname)&&p[1])document.getElementById("home").href="/"+p[1]+"/"</script></body></html>', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}sitemap.xml\n")
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                     + "".join(f"  <url><loc>{DOMAIN}{s + '/' if s else ''}</loc></url>\n" for s, *_ in PAGES) + "</urlset>\n")
    (OUT / ".nojekyll").write_text("")
    # GitHub Pages reads the custom domain from this file when a site is published from a branch. Kept in case that is ever needed again.
    (OUT / "CNAME").write_text("saminabano.com")
    print(len(seen), "pictures,", sum(seen.values()) // 1024, "KB")

