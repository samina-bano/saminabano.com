"""The pages of saminabano.com: the fixed words from words.py, laid out with the lists, stories, figures and chart kept in the editor."""
import re, types
import words
from common import e, face, uri, pic
from settings import MAIL_ENDPOINT
from style import CSS, JS, MOTION

def ic(d, cls="ic"): return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true"><path d="{d}"/></svg>'
AR, AL, AD, UP = ic("M4 12h16m-6-6 6 6-6 6"), ic("M20 12H4m6-6-6 6 6 6"), ic("M12 4v16m-6-6 6 6 6-6"), ic("M7 17 17 7M9 7h8v8")
MAIL, XI = ic("M3 6h18v12H3zM3 7l9 7 9-7"), ic("M5 5l14 14M19 5 5 19")
def H2(a, b, tag="h2"): return f"<{tag} data-split>{e(a)} <em>{e(b)}</em></{tag}>"
def cu(a):   # a figure that counts up: the words before the number stay still
    m = re.match(r"^(.*?)([\d,]+(?:\.\d+)?)$", a)
    if not m: return e(a)   # a figure with no number at its end is shown as it is
    num = m.group(2)
    return f'{e(m.group(1))}<span data-val="{num.replace(",", "")}" data-dec="{len(num.split(".")[1]) if "." in num else 0}">{num}</span>'
def K(*parts): return '<p class="k">' + "<i>/</i>".join(e(p) for p in parts) + "</p>"
def L(text, url, icon=UP, cls="txl"):
    return f'<a class="{cls}" href="{e(url)}"' + (' target="_blank" rel="noopener"' if url.startswith("http") else "") + f">{e(text)}{icon}</a>"

WHO1 = "An engineer by training, a public policy entrepreneur by choice."
WHO2 = ("I took my MBA at IIM Bangalore and founded RightWalk Foundation, where I am CEO. For over a decade I have worked on one problem: "
        "a law promises something to a poor family, and it does not arrive. I have won school seats for poor children in India\u2019s Supreme Court. "
        "Then I stayed, and built the fix with governments in five states.")
ACU = "https://blog.acumenacademy.org/meet-the-2026-public-voices-fellows-tackling-poverty"
X100 = "https://www.100ximpact.org/portfolio/rightwalk-foundation"
HC = "https://courtkutchehry.com/judgments/city-montessori-school-appellant-hash-state-of-uttar-pradesh-and-others-respondent"
CAREER = ["I studied computer science at the College of Engineering Pune and designed chips at Texas Instruments. After my MBA at IIM Bangalore I joined a leading consulting firm in the US.",
          "In consulting I worked out how a product travels from a factory to a customer. Now I ask how a government decision travels from a file to a family.",
          "I chaired Bharat Abhyudaya Foundation in Lucknow. In 2017 I founded RightWalk Foundation, where I am CEO."]
NAV = [("work", "Work"), ("chatur", "Chatur"), ("journey", "Journey"), ("seats", "The case"), ("record", "Record"), ("stories", "My story"), ("paintings", "Paintings"), ("ideas", "Ideas"), ("credentials", "Credentials")]
EXTRA = "#rpause .pl{display:none}#rpause.off .pl{display:block}#rpause.off .pz{display:none}.nm b small{font:400 14px var(--sans);letter-spacing:0;color:var(--mut);margin-right:9px}" \
        ".film{--g:clamp(12px,1.5vw,24px);--cw:calc((100% - 3*var(--g))/4.25)}.jc{width:var(--cw)}.jc.wide{width:calc(var(--cw)*1.57)}.jc.wide figure{aspect-ratio:6.28/4.7}" \
        "@media (max-width:1180px){.film{--cw:30%}}@media (max-width:780px){.film{--cw:66%}.jc.wide{width:86%}.jc.wide figure{aspect-ratio:4/3}}" \
        ".sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}" \
        ".brow.tot{border-top:1px solid var(--rule);margin-top:8px;padding-top:12px}.brow.tot span{color:var(--mut)}.brow.tot span:first-child{color:var(--hd)}.brow.tot em{font-weight:600}"


def source(s):   # under a figure: where it comes from
    if not s: return '<span class="fine">RightWalk Foundation programme data</span>'
    if not s[1]: return f'<span class="fine">{e(s[0])}</span>'
    return L(s[0], s[1], AD if s[1].startswith("#") else UP)


def build(lists):
    """lists: what editor.adapt() returns. Gives back the parts of the site, which split.py lays out as pages."""
    V = N = types.SimpleNamespace(**{k: v for k, v in vars(words).items() if k.isupper()}, **lists); PAINT = V.PAINT
    faces = [face("Inter", "inter-latin-wght-normal.woff2", "100 900"), face("Newsreader", "newsreader-latin-wght-normal.woff2", "200 800"),
             face("Newsreader", "newsreader-latin-wght-italic.woff2", "200 800", "italic")]
    ep = MAIL_ENDPOINT
    soc = lambda: '<span class="sl">' + "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}</a>' for n, u in V.SOCIAL) + "</span>"
    def sec(cls, id_, inner, spy=True): return f'<section class="sec {cls}" id="{id_}"' + (" data-spy" if spy else "") + f'><div class="wrap">{inner}</div></section>'
    fnav = (f'<div class="fnav"><button class="rb" type="button" data-prev aria-label="Previous">{AL}</button><span class="cnt" aria-live="polite"></span>'
            f'<button class="rb" type="button" data-next aria-label="Next">{AR}</button></div>')

    # ---- first screen: one large picture at a time, the words beside it
    frames = "".join(f'<div class="fr{" on" if i == 0 else ""}" data-cap="{e(c)}"><img src="{uri(k, 1400, 78)}" alt="{e(a)}" style="object-position:{p}"></div>' for i, (k, a, c, p) in enumerate(V.REEL))
    ticks = "".join('<i class="on"></i>' if i == 0 else "<i></i>" for i in range(len(V.REEL)))
    hero = ('<section class="hero" id="top" data-spy><div class="reel" role="group" aria-label="Four photographs">' + frames
            + '<div class="ctl"><button class="rb" id="rpause" type="button">' + ic("M9 6v12M15 6v12", "ic pz") + ic("M8 5l11 7-11 7z", "ic pl") + "</button>"
            f'<div class="cap"><span id="rcap">{e(V.REEL[0][2])}</span><span class="ticks">{ticks}</span></div><span class="cnt" id="rcnt">01 / 04</span>'
            f'<button class="rb" id="rprev" type="button" aria-label="Previous picture">{AL}</button><button class="rb" id="rnext" type="button" aria-label="Next picture">{AR}</button></div></div>'
            f'<div class="wrap"><div class="hero-in"><p class="lead rv">{e(N.LABEL)}</p><h1 data-split style="--d:.15s">I help governments keep their <em>promises</em> to the poor.</h1>'
            f'<p class="who rv" style="--d:.55s"><b>I\u2019m Samina Bano.</b> {e(WHO1)}</p><p class="who rv" style="--d:.65s">{e(WHO2)}</p>'
            f'<div class="acts rv" style="--d:.8s"><a class="pill" href="#connect" data-enq>Connect with Samina{AR}</a><a class="txl" href="#record">See the record{AD}</a><a class="txl" href="#stories">My story{AR}</a>{soc()}</div>'
            "</div></div></section>")
    strip = '<div class="strip"><div class="wrap">' + "".join(f"<div><b>{e(a)}</b><span>{e(b)}</span></div>" for a, b in V.STRIP) + f'<a class="txl" href="#credentials">All credentials{AD}</a></div></div>'

    # ---- two things that move by themselves or with the reader: the press strip and the statement
    grp = '<div class="mq-g"><span class="ld">Covered by, or written for</span>' + "".join(f"<b></b><span>{e(n)}</span>" for n, _, _ in V.PRESS) + "<b></b></div>"
    mq = f'<div class="mq" aria-hidden="true"><div class="mq-t">{grp}{grp}</div></div>'
    ws = V.STATE.split(" "); cut = ws.index("Then")
    state = ('<section class="state" aria-label="What I do when a promise is broken"><div class="wrap"><p class="lit">'
             + " ".join(f'<span class="lw{" g" if i >= cut else ""}">{e(w)}</span>' for i, w in enumerate(ws)) + "</p></div></section>")
    sig = '<div class="sig" aria-hidden="true"><div>' + "<span>Samina <em>Bano</em><i>.</i></span>" * 8 + "</div></div>"

    # ---- policy work: one field at a time
    tabs, pans = [], []
    for i, p in enumerate(N.POLICY):
        k, v = p["k"], V.PIC[p["k"]]
        visual = pic(v["img"], v["alt"], v["cap"], 1100, v["pos"], "ph", v["ar"])
        if k == "ai":
            chat = "".join(f'<p class="{w}">{e(t)}</p>' for w, t in V.CHAT)
            visual += ('<p class="pull">\u201cCan it do it for me?\u201d</p><p class="fine">What students asked of the first version of Chatur. So we built that.</p>'
                       + '<p style="margin-top:14px">' + L("Try a conversation with Chatur", "#chatur", AD) + "</p>")
        srcs = "".join(L(l, u) for l, u in V.SRC[k])
        tabs.append(f'<a class="tab" href="#p-{k}"><b>{e(p["field"])}</b><span>{e(V.SHORT[k])}</span></a>')
        pans.append(f'<div class="pan" id="p-{k}"><div>{visual}</div><div>{K(p["field"])}<h3>{e(p["t"])}</h3>'
                    f'<dl class="rows"><div><dt>On paper</dt><dd><span class="law">{e(p["law"])}</span>{e(p["paper"])}</dd></div><div><dt>On the ground</dt><dd>{e(p["ground"])}</dd></div>'
                    f'<div><dt>What changed</dt><dd>{e(p["changed"])}</dd></div></dl><div class="fig"><b>{e(p["fig"])}</b><span>{e(p["figl"])}</span></div>'
                    f'<dl class="rows"><div><dt>What I still ask</dt><dd class="ask">{e(V.ASK[k])}</dd></div><div><dt>Sources</dt><dd class="srcs">{srcs}</dd></div></dl></div></div>')
    tabs.append(f'<a class="tab" href="#p-health"><b>Next: child health</b><span>{e(V.NEXT["t"])}</span></a>')
    pans.append(f'<div class="pan" id="p-health"><div>{K("Next", "Health")}<h3>{e(V.NEXT["t"])}</h3></div><div class="prose">'
                + "".join(f"<p>{e(x)}</p>" for x in V.NEXT["p"]) + L(V.NEXT["go"], V.NEXT["url"]) + "</div></div>")
    work = sec("paper", "work", f'<div class="hd rv"><div>{K(N.FIELDS)}{H2("On paper.", "On the ground.")}</div><p class="side big">{e(V.BELIEF)}</p></div>'
               f'<nav class="tabs" aria-label="Fields of work">{"".join(tabs)}</nav>{"".join(pans)}'
               f'<p class="fine" style="margin-top:clamp(26px,3vw,44px)">The figures are the work of RightWalk Foundation with governments and communities.</p>')

    # ---- Chatur: its own section, with a conversation to try. The six lines of the earlier illustration are the fallback when scripts are off.
    C = V.CHATUR; still_chat = "".join(f'<p class="{w}">{e(t)}</p>' for w, t in V.CHAT)
    demo = ('<div class="demo" id="demo"><div class="dtop"><span class="dav" aria-hidden="true">C</span><div><b>Chatur</b><small>A personal assistant for government services, on WhatsApp</small></div>'
            '<div class="dlang" role="group" aria-label="Language of the conversation"><button type="button" data-lang="en" aria-pressed="true">English</button>'
            '<button type="button" data-lang="hi" aria-pressed="false" lang="hi">\u0939\u093f\u0928\u094d\u0926\u0940</button></div></div>'
            f'<div class="dchat" id="dchat" aria-live="polite">{still_chat}</div><div class="drep" id="drep"></div>'
            '<p class="fine">An illustration of steps Chatur handles today. Not a real person\u2019s conversation. Nothing is sent.</p></div>')
    chatur = sec("tint", "chatur", '<div class="split" style="align-items:center"><div class="prose">' + K("Chatur", "AI for public services")
                 + '<h2 data-split>\u201cCan it do it <em>for me?\u201d</em></h2>' + f'<p class="lede" style="margin-top:22px">{e(C["d"])}</p>' + "".join(f"<p>{e(x)}</p>" for x in C["p"])
                 + f'<p>{e(N.POLICY[2]["ground"])}</p><div class="srcs">' + L(*C["link"]) + L("About Chatur at RightWalk", "https://rightwalk.org/chaturai/") + "".join(L(l, u) for l, u in V.SRC["ai"][:1])
                 + f"</div></div>{demo}</div>")

    # ---- the journey: eight cards, arrows, or a sideways swipe
    cards = []; J = V.JOURNEY
    for i, j in enumerate(J):
        fig = (f'<figure class="draw" role="img" aria-label="{e(j["alt"])}">{V.VILLAGE}<small>Illustration</small></figure>' if j.get("svg")
               else f'<figure><img src="{uri(j["img"], 900 if j.get("wide") else 600)}" alt="{e(j["alt"])}" style="object-position:{j["pos"]}" loading="lazy"></figure>')
        cards.append(f'<article class="jc rv{" wide" if j.get("wide") else ""}" style="--d:{min(i, 4) * .09:.2f}s">{fig}{K(j["k"])}<h3>{e(j["t"])}</h3><p>{e(j["s"])}</p></article>')
    journey = (f'<section class="sec dark" id="journey" data-spy data-film><div class="wrap"><div class="hd one rv"><div>{K("First glance")}{H2("Where I come from.", "Where I have reached.")}</div>{fnav}</div>'
               f'<div class="film" tabindex="0" aria-label="Eight steps, from a village to today">{"".join(cards)}</div><div class="fprog"><i></i></div></div></section>')

    # ---- the case
    docket = "".join(f"<li><b>{e(a)}</b><span>{e(b)}</span></li>" for a, b in N.STEPS)
    case = sec("paper", "seats", f'<div class="hd rv"><div>{K("Lucknow", "2015")}{H2("Thirteen", "seats.")}</div><p class="side">{e(N.CASE_LEDE)}</p></div><div class="split"><div>'
               + pic("thanks", "Families and small children standing in a row holding hand-written thank-you signs", "Lucknow, 29 September 2015. The families thank the officers and the foundation.", 1000, "50% 60%", "ph", "16/10.4")
               + '<p class="bq">\u201cwe direct the petitioner school to admit these students forthwith.\u201d</p><p class="fine">Supreme Court of India, interim order, 28 September 2015</p></div>'
               + '<div class="prose">' + "".join(f"<p>{e(x)}</p>" for x in N.CASE) + f"<p><strong>{e(N.LAST)}</strong></p>"
               + f'<ol class="dk">{docket}</ol><div class="srcs">' + L("High Court order, 6 August 2015", HC) + L(*V.SRC["education"][0]) + "</div></div></div>")

    # ---- how I work
    moves = "".join(f'<div class="rv" style="--d:{i * .12:.2f}s"><h3>{e(t)}</h3><p>{e(p)}</p></div>' for i, (t, p) in enumerate(N.WORK))
    method = sec("tint", "method", f'<div class="hd rv"><div>{K("How I work")}{H2(N.METHOD_A, N.METHOD_B)}</div></div><div class="split"><div>'
                 + pic("fawcett", V.FAWCETT_ALT, "Parliament Square, London. The banner reads: Courage calls to courage everywhere.", 1000, None, "ph")
                 + f'</div><div><p class="lede">{e(V.ARC)} {e(N.METHOD_P)}</p><div class="moves">{moves}</div></div></div>'
                 + '<div class="why split"><div class="prose"><h3 style="margin-bottom:16px">Why I work with government</h3>' + "".join(f"<p>{e(x)}</p>" for x in V.WHYGOV) + '</div><div class="duo">'
                 + pic("polwork", "Samina Bano speaking with a microphone in front of a banner for a workshop on co-creating a policy framework of collaboration and governance for private schools",
                       "7 and 8 December 2017. A workshop on co-creating a policy framework for private schools, with the Government of Uttar Pradesh and UNICEF.", 900, "50% 30%", "ph")
                 + pic("varanasi", "A hall full of district officials listening; Samina Bano sits at the front desk with a microphone", "A workshop for the Varanasi district administration.", 900, "100% 50%", "ph")
                 + "</div></div>", spy=False)

    # ---- the record
    nums = "".join(f'<div class="nm rv" style="--d:{(i % 3) * .1:.1f}s"><b>{f"<small>{pre}</small>" if pre else ""}{cu(a)}' + (f"<em>{e(b)}</em>" if b else "") + f"</b><p>{e(l)}</p>" + source(s) + "</div>"
                   for i, (pre, a, b, l, s) in enumerate(V.NUMS))
    top_ = max([u + g for _, u, g in V.TREND] + [1])
    rows = []
    for n, (y, u, g) in enumerate(V.TREND):
        if not u + g:
            rows.append(f'<div class="brow"><span>{e(y)}</span><span class="bar"></span><em>Nil</em></div>'); continue
        prov = y in V.PROVISIONAL
        bar = f'<span class="bar" style="--n:{n}"><i style="--w:{round(100 * u / top_, 2)}%"></i>' + (f'<i class="gj" style="--w:{round(100 * g / top_, 2)}%"></i>' if g else "") + "</span>"
        tot = f"about {round(u + g, -2):,}" if prov else f"{u + g:,}"
        rows.append(f'<div class="brow"><span>{e(y)}</span>{bar}<em>{tot}' + (f'<small>Gujarat {"about " if prov else ""}{g:,}</small>' if g else "") + "</em></div>")
    chart = (f'<div class="chart" id="chart"><div><h3>{e(V.CHART_TITLE)}</h3><p style="margin-top:14px">Admissions each year under the clause.</p>'
             '<p class="keys"><span>Uttar Pradesh</span><span class="gj">Gujarat</span></p>'
             f'<p class="fine">2012 to 2022: as The Times of India charted them in June 2022. <a href="{V.IANS}" target="_blank" rel="noopener">The agency report of 16 June 2022</a> carries the same totals. '
             f'{e(V.CHART_NOTE)}</p>'
             '<p class="fine">Parliament\u2019s own count of children studying under the provision: 108 in 2014-15, 3,278 in 2015-16 and 21,598 in 2016-17. Lok Sabha, March 2018.</p></div>'
             f'<div>{"".join(rows)}<div class="brow tot"><span>Total</span><span>{e(V.CHART_SPAN)}</span><em>{e(V.CHART_TOTAL)}</em></div></div></div>')
    srcbox = ('<details class="src"><summary>Where these figures come from</summary><div class="src3">'
              f'<div><h3>Children and apprenticeships</h3><p>The children figure is the sum of the yearly admissions in the chart below, from {e(V.CHART_SPAN)}, in Uttar Pradesh and Gujarat. Gujarat\u2019s figure for 2026 is provisional. The apprenticeship figure is as Acumen Academy published it on 5 November 2026.</p>'
              + L("Acumen Academy, Public Voices Fellows", ACU) + "</div>"
              '<div><h3>Value catalysed</h3><p>The value figure is RightWalk Foundation\u2019s own. Its website carries the running count of public and market funds unlocked, and the method is in its strategy for 2026 to 2030. '
              'The 100x Impact Accelerator at the London School of Economics recorded the return of a hundred to one in 2024. The five states are as RightWalk Foundation\u2019s website gives them.</p><div class="srcs">'
              + L("RightWalk Foundation", "https://rightwalk.org/") + L("100x Impact Accelerator", X100) + "</div></div>"
              '<div><h3>Whose work this is</h3><p>These are outcomes of public programmes. RightWalk Foundation\u2019s teams worked on them with state governments, schools, employers and families. They are not mine alone.</p>'
              + L("RightWalk Foundation", "https://rightwalk.org/about-us/") + "</div></div></details>")
    said = '<div class="said">' + "".join(f'<blockquote class="rv"><p>\u201c{e(r["t"])}\u201d</p><cite>{e(r["src"])}</cite></blockquote>' for r in V.SAID) + "</div>"
    dray = ('<div class="inscr"><figure class="ph"><img src="' + uri("drayL", 760) + '" alt="Samina Bano with Bill Drayton, who has an arm around her shoulder. She holds a copy of the book How to Change the World" loading="lazy"></figure>'
            '<figure class="note"><img src="' + uri("drayR", 700) + '" alt="A handwritten note to Samina Bano, signed Bill Drayton. It says that everyone at Ashoka admires her caring, her values and her impact, and that millions of children have a future because of her" loading="lazy"></figure>'
            f'<div>{K("Written in my copy of How to Change the World")}<p class="bq" style="margin-top:0">\u201cMillions of children, from all backgrounds, have a future because of you.\u201d</p>'
            '<p class="fine">Bill Drayton, founder of Ashoka. His handwritten note is beside this.</p></div></div>')
    press = '<div class="press">' + K("Covered by, or written for") + "".join(f'<a href="{e(u)}" target="_blank" rel="noopener">{e(n)}<small>{e(y)}</small></a>' for n, y, u in V.PRESS) + "</div>"
    record = sec("dark", "record", f'<div class="hd rv"><div>{H2("On the", "record")}</div><p class="side">What the count says. What others have said.</p></div><div class="nums">{nums}</div>'
                 f'<p class="fine" style="margin-top:26px;max-width:60em">These figures are the work of RightWalk Foundation with governments and communities, not mine alone.</p>{srcbox}{chart}{said}{dray}{press}')

    # ---- my story: ten moments, chosen from a row
    thumbs, arts = [], []
    for i, k in enumerate(V.ORDER):
        s = V.S[k]; pos = f' style="object-position:{s["pos"]}"' if s.get("pos") else ""
        thumbs.append(f'<button class="mo" type="button" role="tab" id="mo-{k}" aria-controls="st-{k}" aria-selected="{"true" if i == 0 else "false"}"{"" if i == 0 else " tabindex=-1"}>'
                      f'<img src="{uri(s["img"], 400, 72)}" alt=""{pos} loading="lazy"><small>{e(s["m"])}</small><b>{e(s["t"])}</b></button>')
        body = (f'<p class="q">\u201c{e(s["q"])}\u201d</p>' if s.get("q") else "") + "".join(f"<p>{e(x)}</p>" for x in s["p"]) + (L(*s["link"]) if s.get("link") else "")
        arts.append(f'<article class="st{" on" if i == 0 else ""}" role="tabpanel" id="st-{k}" aria-labelledby="mo-{k}"><div>' + pic(s["img"], s.get("alt", ""), s.get("cap"), 900, s.get("pos"), "ph")
                    + f'</div><div class="prose">{K(s["m"])}<h3>{e(s["t"])}</h3><p class="dek">{e(s["d"])}</p>{body}</div></article>')
    stories = (f'<section class="sec paper" id="stories" data-spy data-film data-select><div class="wrap"><div class="hd one rv"><div>{K("My story")}{H2(V.MOMENTS + ",", "in my own words.")}</div>{fnav}</div>'
               f'<div class="film" role="tablist" aria-label="{e(V.MOMENTS)}">{"".join(thumbs)}</div><div class="fprog"><i></i></div>{"".join(arts)}</div></section>')

    # ---- painter, aunt, driver, and the wall of paintings
    me = [("I paint.", "I found painting only a few years ago. My first canvases were practice, following lessons on YouTube. They came out well, so I kept going. Now I also paint from my imagination. "
           "Most of my work is acrylic on canvas, and two pieces here are digital. At home, my living room wall is a gallery of my own work. Every year end, we send out a calendar of my paintings."),
          ("I am an aunt.", "I have a nephew and a niece, and I love being their aunt. I have helped raise my nephew since he was one. He is a teenager now. I grew up alongside him. "
           "If I am an artist today, it is because of him. My niece shares my birthday."),
          ("I drive.", "I have a disability. I cannot walk fast. I make up for it at the wheel. I am a very good driver. I drive automatics, and these days I am enjoying my hybrid Toyota.")]
    FIRST = 12; keys = [pt[0] for pt in PAINT]
    wall = "".join(f'<button class="pt rv" type="button" style="--d:{(i % 4) * .07:.2f}s"{" hidden" if i >= FIRST else ""} data-m="{"Digital painting" if len(pt) > 3 else "Acrylic on canvas"}" aria-label="Open painting {i + 1} of {len(PAINT)}">'
                   f'<img src="{uri(keys[i], 860, 74)}" alt="{e(pt[2])}" loading="lazy">{"<small>Digital</small>" if len(pt) > 3 else ""}</button>' for i, pt in enumerate(PAINT))
    paintings = sec("dark", "paintings", f'<div class="hd rv"><div>{K("Away from policy")}{H2("Painter. Aunt.", "Driver.")}</div><p class="side">Three parts of who I am that no formal page mentions. I cherish all three.</p></div>'
                    '<div class="moves" style="margin-top:0">' + "".join(f'<div class="rv" style="--d:{i * .12:.2f}s"><h3>{e(t)}</h3><p>{e(x)}</p></div>' for i, (t, x) in enumerate(me)) + "</div>"
                    '<div class="duo" style="margin-top:clamp(34px,4vw,64px)">'
                    + pic("paintings", "Samina Bano sitting on the floor beside six of her framed paintings: a butterfly, red poppies, three landscapes and a figure with a red umbrella in a grey city", "With six of my paintings.", 1100, None, "ph")
                    + pic("living", "A living room with a long sofa and two walls hung with rows of framed paintings", "At home. The living room wall.", 1100, None, "ph") + "</div>"
                    f'<div class="hd one" style="margin:clamp(40px,5vw,84px) 0 22px"><h3>My paintings</h3><span class="cnt">{sum(1 for x in PAINT if len(x) == 3)} on canvas, {sum(1 for x in PAINT if len(x) > 3)} digital</span></div>'
                    f'<div class="gal" id="gal">{wall}</div><p style="margin-top:18px"><button class="pill line" type="button" id="galmore">See all {len(PAINT)} paintings</button></p>')
    view = (f'<dialog id="view" aria-label="Painting"><div class="vw"><button class="x" type="button" id="vx" aria-label="Close">{XI}</button><img id="vimg" alt="" src="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">'
            f'<div class="vctl"><button class="rb" type="button" id="vprev" aria-label="Previous painting">{AL}</button><span class="cnt" id="vcnt" aria-live="polite"></span>'
            '<span class="cnt" id="vmed"></span>'
            f'<button class="rb" type="button" id="vnext" aria-label="Next painting">{AR}</button></div></div></dialog>')

    # ---- ideas, writing and talks
    subs = "".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in N.SUBS)
    chips = "".join(f'<button class="chip" type="button" data-k="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(n)}<sup>{len(V.LIB) if k == "all" else sum(1 for x in V.LIB if x[0] == k)}</sup></button>' for k, n in V.KINDS)
    lib = "".join(f'<a href="{e(u)}" target="_blank" rel="noopener" data-k="{k}"><small>{e(lab)}</small><b>{e(t)}</b><i>\u2197</i><span>{e(o)}</span></a>' for k, lab, t, o, u in V.LIB)
    T = V.TALK
    ideas = sec("tint", "ideas", f'<div class="hd rv"><div>{K("Ideas")}{H2("What I write", "and speak about.")}</div></div><div class="subs">{subs}</div>'
                f'<div class="lib"><div><div class="feat">{K("Watch", *([T["show"]] if T.get("show") else []))}<h3>{e(T["t"])}</h3><p>{e(T["p"])}</p>{L(T["go"], T["url"])}</div>'
                + pic("stage2", "Samina Bano on a dark stage, speaking into a microphone", None, 1000, "50% 18%", "ph", "4/3.4").replace("<figure", '<figure style="margin-top:clamp(12px,1.5vw,24px)"', 1)
                + f'</div><div><div class="chips" role="group" aria-label="Show">{chips}</div><div class="list" id="lib">{lib}</div></div></div>'
                + '<div class="speak">' + pic("panel", "Samina Bano speaking on a panel beside Professor Sir Julian Le Grand, in the centre, and Amod Kumar, under a banner that reads Policy in Action: From Westminster to New Delhi", None, 1100, None, "ph")
                + f'<div>{K("On stage and on panels")}<h3>Policy in Action: From Westminster to New Delhi</h3><p style="margin-top:12px">Constitution Club of India, New Delhi, 9 December 2024.</p>'
                '<p>With Professor Sir Julian Le Grand of the London School of Economics, a former senior policy adviser to Prime Minister Tony Blair, and Amod Kumar, a former IAS officer of the 1995 batch, Uttar Pradesh cadre.</p>'
                f'<p>I speak on the last step of public policy, on AI and poverty, and on working with government.</p><button class="pill" type="button" data-enq="Speaking">Speaking enquiries{AR}</button></div></div>')

    # ---- credentials
    def row(a, b, y, u=None):
        inner = f"<b>{e(a)}</b><time>{e(y)}</time>" + ("<i>\u2197</i>" if u else "") + f"<span>{e(b)}</span>"
        return f'<a href="{e(u)}" target="_blank" rel="noopener">{inner}</a>' if u else f"<div>{inner}</div>"
    creds = sec("paper", "credentials", f'<div class="cols2"><div class="prose">{K("Credentials")}{H2("From engineering", "to public policy")}<div style="height:22px"></div>' + "".join(f"<p>{e(x)}</p>" for x in CAREER)
                + pic("award", "Samina Bano receiving a framed certificate on a lawn", "Distinguished Alumni Award, IIM Bangalore, 12 June 2023.", 1000, "50% 40%", "ph", "16/10").replace("<figure", '<figure style="margin-top:26px"', 1)
                + '</div><div><p class="lh">Fellowships and awards</p><div class="list">' + "".join(row(a, b, y, u) for a, b, y, u, _ in V.AWARDS)
                + '</div><p class="lh">Committees and mentoring</p><div class="list">' + "".join(row(a, b, y) for a, b, y in V.MEMB) + "</div></div></div>")

    # ---- connect
    connect = sec("dark", "connect", f'<div class="split" style="align-items:center"><div class="rv">{K(N.CON_FOR)}<h2 data-split style="font-size:clamp(34px,3.9vw,64px)">If you have a stage, a page, a partnership or a hard question, <em>write to me.</em></h2>'
                  f'<p style="margin-top:26px"><button class="pill" type="button" data-enq="Other">Write to me{MAIL}</button></p></div>'
                  + pic("iimbclose", "Samina Bano in a stone corridor at IIM Bangalore, looking to one side", None, 1000, "42% 12%", "ph", "16/11") + "</div>"
                  '<div class="doors"><article class="rv"><h3>Follow my work</h3><p>Essays, talks and notes from the field. Leave your email and I will write when I publish something new.</p>'
                  '<form class="fol" id="fol" novalidate><label class="sr" for="fe">Email address</label><input id="fe" type="email" name="email" autocomplete="email" inputmode="email" placeholder="Email address" maxlength="254" spellcheck="false" autocapitalize="none">'
                  '<button class="pill line" type="submit">Follow</button></form><p class="fine" id="fs" role="status" hidden></p>' + soc() + "</article>"
                  '<article class="rv" style="--d:.1s"><h3>Explore a collaboration</h3><p>Working on a public policy question? Tell me what you have tried, and what you are still trying to understand.</p>'
                  f'<p><button class="pill line" type="button" data-enq="Partnership">Write to me</button></p>{L("Or message me on LinkedIn", V.LI)}</article>'
                  '<article class="rv" style="--d:.2s"><h3>Speaking enquiries</h3><p>For keynotes, panels and interviews, send the date, the topic and the audience.</p>'
                  f'<p><button class="pill line" type="button" data-enq="Speaking">Write to me</button></p>{L("Or message me on LinkedIn", V.LI)}</article></div>'
                  f'<div class="bio"><div>{K("For editors and hosts")}<h3>Short bio</h3></div><div><p id="biotext">{e(V.BIO)}</p><button class="pill line" type="button" id="copybio">Copy bio</button></div></div>'
                  + sig + f'<div class="foot"><a class="wm" href="#top">Samina <em>Bano</em><i>.</i></a><span>{e(N.CON_SUB)} Messages sent from this page reach me by email.</span><span>\u00a9 2026 Samina Bano.</span></div>', spy=False)

    # ---- the letter form and the small-screen menu
    topics = "".join(f'<label><input type="radio" name="topic" value="{v}"{" checked" if v == "Speaking" else ""}><span>{e(t)}</span></label>' for v, t in
                     [("Speaking", "Speaking"), ("Media", "Media"), ("Partnership", "Partnership or funding"), ("Other", "Something else")])
    enq = (f'<dialog id="enq" aria-labelledby="enq-h"><div class="dlg"><button class="x" type="button" data-close aria-label="Close">{XI}</button>{K("To Samina Bano")}<h2 id="enq-h">Write <em>to me.</em></h2><p id="eh"></p>'
           f'<form id="enqf" novalidate><fieldset class="topics"><legend>What is it about?</legend>{topics}</fieldset>'
           '<div class="f2"><label>Your name<input id="en" name="name" autocomplete="name" maxlength="80"></label>'
           '<label>Your email<input id="ee" name="email" type="email" autocomplete="email" inputmode="email" maxlength="254" spellcheck="false" autocapitalize="none"></label></div>'
           '<label>Organisation <small>optional</small><input id="eo" name="org" autocomplete="organization" maxlength="100"></label>'
           '<label>Your message<textarea id="et" name="message" rows="5" maxlength="3800"></textarea></label>'
           '<div class="trap" aria-hidden="true"><label>Leave empty<input id="ew" name="website" tabindex="-1" autocomplete="off"></label></div>'
           '<p class="err" id="er" role="alert" hidden></p><div class="sendrow"><button class="pill" type="submit" id="es">Send message' + AR + '</button><span class="fine">I will use your email only to reply.</span></div></form>'
           f'<div id="ok" hidden><h3 tabindex="-1" id="okh">Message sent.</h3><p style="margin-top:10px">Thank you for writing to me.</p><p class="fine" id="oks"></p><p><button class="pill" type="button" data-close>Done</button></p></div></div></dialog>')
    navl = "".join(f'<a href="#{k}" data-k="{k}">{e(t)}</a>' for k, t in NAV)
    menu = (f'<dialog id="menu" aria-label="Menu"><div class="dlg"><a class="wm" href="#top">Samina <em>Bano</em><i>.</i></a><button class="x" type="button" data-close aria-label="Close">{XI}</button><nav aria-label="Sections">{navl}</nav>'
            f'<p style="margin-top:26px"><button class="pill" type="button" data-enq>Connect with Samina{AR}</button></p>{soc()}</div></dialog>')
    head = (f'<header class="top"><div class="wrap"><a class="wm" href="#top">Samina <em>Bano</em><i>.</i></a><nav aria-label="Main">{navl}</nav>'
            f'<button class="wr" type="button" data-enq="Other" aria-label="Write to me">{MAIL}<span>Write to me</span></button><a class="pill line" href="#connect">Follow my work</a>'
            '<button class="mb" type="button" aria-label="Menu"><i></i></button></div><span class="prog"></span></header>')
    return dict(hero=hero, strip=strip, mq=mq, state=state, work=work, chatur=chatur, journey=journey, case=case, method=method, record=record, stories=stories,
                paintings=paintings, ideas=ideas, creds=creds, connect=connect, head=head, menu=menu, enq=enq, view=view, faces=faces, css=CSS + EXTRA + MOTION, js=JS.replace("@@EP@@", ep))
