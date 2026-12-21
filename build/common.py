"""Small helpers shared by the page builder."""
import base64, html, pathlib

HERE = pathlib.Path(__file__).parent
SOURCE = None   # set by make.py: a function (key, width, quality) that returns the JPEG of a picture kept in the editor
_cache = {}


def face(family, file, weight, style="normal"):
    data = base64.b64encode((HERE / "fonts" / file).read_bytes()).decode()
    return (f'@font-face{{font-family:"{family}";font-style:{style};font-weight:{weight};font-display:swap;'
            f'src:url(data:font/woff2;base64,{data}) format("woff2")}}')


def uri(key, width=1400, q=82):
    """A picture, ready to be placed in a page. A fixed picture is a file in pictures/, already at its size. A picture from the editor is fetched at that size."""
    k = (key, width, q)
    if k not in _cache:
        raw = SOURCE(key, width, q) if key.startswith("editor:") else (HERE / "pictures" / f"{key}-{width}-{q}.jpg").read_bytes()
        _cache[k] = "data:image/jpeg;base64," + base64.b64encode(raw).decode()
    return _cache[k]


def e(s):
    # escape, and keep "12(1)(c)" safe from any font ligature with a zero-width non-joiner
    return html.escape(str(s), quote=True).replace("{{12(1)(c)}}", "12(1)(&#8204;c)")


def pic(key, alt, cap=None, w=1100, pos=None, cls="", ar=None):
    st = ";".join(x for x in (f"object-position:{pos}" if pos else "", f"aspect-ratio:{ar}" if ar else "") if x)
    return (f'<figure class="{cls}"><img src="{uri(key, w)}" alt="{e(alt)}"' + (f' style="{st}"' if st else "") + ">"
            + (f"<figcaption>{e(cap)}</figcaption>" if cap else "") + "</figure>")
