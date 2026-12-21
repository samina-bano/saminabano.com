"""Reads what is kept in the editor (Sanity): the lists that grow, the stories, the figures and the yearly chart.
Turns it into what the pages need, and mends or leaves out an entry that cannot be shown rather than stopping the whole site.
"""
import hashlib, json, re, time, urllib.error, urllib.parse, urllib.request
from settings import SANITY_API, SANITY_DATASET, SANITY_PROJECT

CDN = f"https://cdn.sanity.io/images/{SANITY_PROJECT}/{SANITY_DATASET}/"
ORDER = "|order(coalesce(position,99999) asc,_createdAt asc)"
IMAGE = '"image":image{alt,crop,hotspot,"url":asset->url,"size":asset->metadata.dimensions{width,height}}'
QUERY = "{" + ",".join([
    f'"firstScreen":*[_type=="firstScreenCredential"]{ORDER}{{name,line}}',
    f'"figures":*[_type=="recordFigure"]{ORDER}{{label,number,unit,sourceLabel,sourceUrl}}',
    '"chart":*[_type=="chartYear"]|order(name asc){name,uttarPradesh,gujarat,status}',
    '"chartWords":*[_type=="chartHeading"]|order(_updatedAt desc)[0]{title,note}',
    f'"press":*[_type=="pressMention"]{ORDER}{{name,year,url}}',
    f'"stories":*[_type=="storyMoment"]{ORDER}{{key,title,kicker,summary,quote,body,caption,focus,linkLabel,linkUrl,{IMAGE}}}',
    f'"paintings":*[_type=="painting"]{ORDER}{{title,medium,{IMAGE}}}',
    f'"library":*[_type=="libraryItem"]{ORDER}{{title,kind,format,source,url}}',
    f'"featuredTalk":*[_type=="featuredTalk"]{ORDER}[0]{{title,summary,programme,linkLabel,url}}',
    f'"awards":*[_type=="award"]{ORDER}{{title,awardedBy,year,url}}',
    f'"memberships":*[_type=="membership"]{ORDER}{{title,detail,role}}',
]) + "}"
KINDS = ("writing", "research", "talks", "interviews", "podcasts")
WORDS = "Zero One Two Three Four Five Six Seven Eight Nine Ten Eleven Twelve Thirteen Fourteen Fifteen Sixteen Seventeen Eighteen Nineteen Twenty".split()
LONG_DASH = re.compile("[\u2012\u2013\u2014\u2015]")
PLACE = r"(left|center|right|top|bottom|\d{1,3}(\.\d+)?%)"


def get(url, tries=4):
    """Reads an address, and tries again a few times if the network stumbles."""
    last = None
    for n in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "saminabano.com site builder"}), timeout=60) as r: return r.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError) as err:
            last = err
            if isinstance(err, urllib.error.HTTPError) and err.code in (400, 401, 403, 404): break
            time.sleep(3 * (n + 1))
    raise SystemExit(f"Could not read {url.split('?')[0]} ({last}).")


def fetch():
    """Everything the site takes from the editor, as published there. Drafts are not included."""
    address = f"https://{SANITY_PROJECT}.api.sanity.io/{SANITY_API}/data/query/{SANITY_DATASET}?" + urllib.parse.urlencode({"query": QUERY, "perspective": "published"})
    answer = json.loads(get(address))
    if not isinstance(answer.get("result"), dict): raise SystemExit("The editor gave no content.")
    return answer["result"]


def stamp(content):
    """A fingerprint of the content. It changes when anything the site shows changes."""
    return hashlib.sha256(json.dumps(content, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def picture(key, width, q):
    """The JPEG of a picture kept in the editor, at this width. Sanity resizes it, and never makes it larger than it is."""
    address, _, rect = key[len("editor:"):].partition("|")
    ask = {"w": width, "q": q, "fm": "jpg", "fit": "max"}
    if rect: ask["rect"] = rect
    raw = get(address + "?" + urllib.parse.urlencode(ask))
    if raw[:2] != b"\xff\xd8": raise SystemExit(f"The editor did not return a picture for {address}.")
    return raw


def adapt(content):
    """Returns (lists, notes): the lists in the shape page.py lays out, and a line for each thing that was mended or left out."""
    notes = []

    def text(v, one_line=True):
        if v is None or isinstance(v, (dict, list)): return ""
        s = str(v).replace("\r\n", "\n").replace("\r", "\n").replace("\t", " ")
        s = "".join(c for c in s if c == "\n" or c >= " ")
        if LONG_DASH.search(s):
            notes.append(f"A long dash was changed to a short one in \u201c{' '.join(s.split())[:60]}\u201d. The site uses no long dashes.")
            s = LONG_DASH.sub("-", s)
        if one_line: s = s.replace("\n", " ")
        return s.strip().replace("12(1)(c)", "{{12(1)(c)}}")

    def web(v):
        v = text(v); return v if re.fullmatch(r"https?://[^\s\"'<>]+", v) else ""

    def rows(name): return [x for x in (content.get(name) or []) if isinstance(x, dict)]

    def left_out(what, why): notes.append(f"{what} was left out: {why}.")

    def image(v):
        if not isinstance(v, dict) or not str(v.get("url") or "").startswith(CDN): return None
        key, pos = "editor:" + v["url"], None
        try:
            w, h = int(v["size"]["width"]), int(v["size"]["height"]); crop = v.get("crop") or {}
            l, t, r, b = (float(crop.get(k) or 0) for k in ("left", "top", "right", "bottom"))
            cut = min(l, t, r, b) >= 0 and l + r < 1 and t + b < 1 and (l or t or r or b)
            if cut: key += f"|{round(l * w)},{round(t * h)},{max(1, round((1 - l - r) * w))},{max(1, round((1 - t - b) * h))}"
            spot = v.get("hotspot") or {}
            if "x" in spot and "y" in spot:   # the point she marked in the editor, as a place within the picture that is shown
                x, y = float(spot["x"]), float(spot["y"])
                if cut: x, y = (x - l) / (1 - l - r), (y - t) / (1 - t - b)
                x, y = round(100 * min(1, max(0, x))), round(100 * min(1, max(0, y)))
                if (x, y) != (50, 50): pos = f"{x}% {y}%"
        except (KeyError, TypeError, ValueError): pass
        return {"key": key, "alt": text(v.get("alt")), "pos": pos}

    strip = [(text(x.get("name")), text(x.get("line"))) for x in rows("firstScreen") if text(x.get("name"))]

    nums = []
    for x in rows("figures"):
        number, label = text(x.get("number")), text(x.get("label"))
        if not number: left_out(f"The figure \u201c{label}\u201d", "it has no number"); continue
        unit = text(x.get("unit")); unit = unit if not unit or unit[0] in "+%" else " " + unit
        sl, su = text(x.get("sourceLabel")), text(x.get("sourceUrl"))
        if su and not (re.fullmatch(r"#[A-Za-z0-9_-]+", su) or web(su)):
            notes.append(f"The source link of the figure \u201c{label}\u201d is not a web address, so the source is shown without a link."); su = ""
        nums.append(("", number, unit, label, (sl, su) if sl else None))

    def whole(v): return max(0, int(round(v))) if isinstance(v, (int, float)) and not isinstance(v, bool) else 0
    trend, provisional = [], set()
    for x in sorted(rows("chart"), key=lambda x: text(x.get("name"))):
        year = text(x.get("name"))
        if not year: continue
        if any(year == y for y, _, _ in trend): left_out(f"A second chart entry for {year}", "there is already one for that year"); continue
        trend.append((year, whole(x.get("uttarPradesh")), whole(x.get("gujarat"))))
        if x.get("status") == "provisional": provisional.add(year)
    counted = [(y, u + g) for y, u, g in trend if u + g]; total = sum(n for _, n in counted)
    words = content.get("chartWords") if isinstance(content.get("chartWords"), dict) else {}
    millions = f"{total / 1e6:.2f}".rstrip("0").rstrip(".")

    press = []
    for x in rows("press"):
        name, address = text(x.get("name")), web(x.get("url"))
        if not name or not address: left_out(f"The press entry \u201c{name}\u201d", "it needs a name and a web address"); continue
        press.append((name, text(x.get("year")), address))

    order, stories = [], {}
    for i, x in enumerate(rows("stories")):
        title, img = text(x.get("title")), image(x.get("image"))
        if not title or not img: left_out(f"The moment \u201c{title}\u201d", "it needs a title and a picture"); continue
        key = re.sub(r"[^a-z0-9]+", "-", text(x.get("key")).lower()).strip("-") or re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-") or f"moment-{i + 1}"
        while key in stories: key += "-2"
        s = {"t": title, "m": text(x.get("kicker")), "d": text(x.get("summary")), "img": img["key"], "alt": img["alt"],
             "p": [" ".join(p.split()) if "\n" in p else p.strip() for p in re.split(r"\n\s*\n", text(x.get("body"), one_line=False)) if p.strip()]}
        if text(x.get("quote")): s["q"] = text(x.get("quote"))
        if text(x.get("caption")): s["cap"] = text(x.get("caption"))
        focus = text(x.get("focus"))
        if img["pos"]: s["pos"] = img["pos"]
        elif re.fullmatch(f"{PLACE} {PLACE}", focus): s["pos"] = focus
        elif focus: notes.append(f"The moment \u201c{title}\u201d: the part of the picture to keep in view should read like 42% 70%. It was ignored, and the picture is centred.")
        if text(x.get("linkLabel")) and web(x.get("linkUrl")): s["link"] = (text(x.get("linkLabel")), web(x.get("linkUrl")))
        elif text(x.get("linkLabel")) or text(x.get("linkUrl")): notes.append(f"The moment \u201c{title}\u201d: the link at the end needs both its words and a web address. It was left off.")
        order.append(key); stories[key] = s

    paint = []
    for x in rows("paintings"):
        title, img = text(x.get("title")), image(x.get("image"))
        if not img: left_out(f"The painting \u201c{title}\u201d", "it has no picture"); continue
        paint.append((img["key"], None, img["alt"] or title or "A painting by Samina Bano") + (("digital",) if x.get("medium") == "digital" else ()))

    library = []
    for x in rows("library"):
        title, address = text(x.get("title")), web(x.get("url"))
        if not title or not address: left_out(f"The library entry \u201c{title}\u201d", "it needs a title and a web address"); continue
        library.append((x.get("kind") if x.get("kind") in KINDS else "other", text(x.get("format")), title, text(x.get("source")), address))

    ft = content.get("featuredTalk") if isinstance(content.get("featuredTalk"), dict) else {}
    talk = {"t": text(ft.get("title")), "p": text(ft.get("summary")), "go": text(ft.get("linkLabel")) or "Watch", "url": web(ft.get("url")), "show": text(ft.get("programme"))}
    awards = [(text(x.get("title")), text(x.get("awardedBy")), text(x.get("year")), web(x.get("url")) or None, None) for x in rows("awards") if text(x.get("title"))]
    notes += [f"The link of \u201c{text(x.get('title'))}\u201d is not a web address, so it is shown without a link." for x in rows("awards") if text(x.get("url")) and not web(x.get("url"))]
    committees = [(text(x.get("title")), text(x.get("detail")), text(x.get("role"))) for x in rows("memberships") if text(x.get("title"))]

    # An empty section is far more likely to be a fault than a wish. The site is left as it is, and the reason is said.
    need = {"the credentials on the first screen": strip, "the figures": nums, "the yearly chart": counted, "the press list": press, "the moments of My story": order,
            "the paintings": paint, "the library in Ideas": library, "the featured talk": talk["t"] and talk["url"], "the fellowships and awards": awards, "the committees and mentoring": committees}
    missing = [k for k, v in need.items() if not v]
    if missing: raise SystemExit("The editor has nothing published for " + ", ".join(missing) + ". The website was left as it was.")

    n = len(order)
    return {"STRIP": strip, "NUMS": nums, "TREND": trend, "PROVISIONAL": provisional, "CHART_TITLE": text(words.get("title")), "CHART_NOTE": text(words.get("note")),
            "CHART_SPAN": f"{counted[0][0]} to {counted[-1][0]}", "CHART_TOTAL": f"about {millions} million" if total >= 1e6 else f"about {round(total, -3):,}",
            "PRESS": press, "ORDER": order, "S": stories, "MOMENTS": f"{WORDS[n] if n < len(WORDS) else n} moment{'' if n == 1 else 's'}",
            "PAINT": paint, "LIB": library, "TALK": talk, "AWARDS": awards, "MEMB": committees}, notes
