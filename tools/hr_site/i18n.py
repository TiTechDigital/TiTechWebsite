"""Traduce le pagine italiane generate da build.py in inglese e albanese.

Ogni testo visibile (nodi di testo, aria-label, title, alt, meta description, JSON-LD) viene cercato nella tabella
di i18n_table.py. Un testo che manca fa fallire la build: nessuna pagina esce mezza tradotta.
"""
import json
import re

from i18n_table import ROWS, HREFS
from parts import PATHS, SITE, WWW

from features import FEATURES, VIS_ROWS

TABLE = {"en": {}, "sq": {}}
_rows = list(ROWS) + list(VIS_ROWS)
for _f in FEATURES:
    _rows += [_f[k] for k in ("name", "line", "title", "h1", "lead")]
    for _a, _b in _f["specs"] + _f["faqs"]:
        _rows += [_a, _b]
for it, en, sq in _rows:
    TABLE["en"][it] = en
    TABLE["sq"][it] = sq

LOCALE = {"en": "en_GB", "sq": "sq_AL"}
NAMES = {"Sara Colombo", "Luca Moretti", "Ahmed Benali", "Ana Popescu", "Marco Galli", "Elena Ricci", "Giulia R.", "Davide T.", "Fatima K.", "Paolo B.",
         "Elira M.", "Simone N.", "Terziario Confcommercio", "Metalmeccanica", "CCNL Terziario Confcommercio", "CCNL Metalmeccanica", "Libro Unico", "Libro Unico (LUL)"}
KEEP = re.compile(r"^(?:[A-Z]{1,3}|[\d\s.,:/–·%+−-]+|TiTech Digital|TiTech HR|TiTechERP|Stokka WMS|English|Italiano|Shqip|"
                  r"F24|UniEmens|CU|LUL|XML|PDF|Blog|Cookie|Privacy|Report|Home|Novara|Menu|info@titechdigital\.it|website|summary|noindex|#ffffff|"
                  r"index, follow.*|width=device-width.*|Kërkesë për pushime|Miratuar|Leave request|Approved)$")
MONEY = re.compile(r"^([−-]?)(\d{1,3}(?:\.\d{3})*|\d+)(?:,(\d{2}))? €$")


def _money_en(t):
    m = MONEY.match(t)
    if not m:
        return None
    sign, whole, dec = m.groups()
    whole = whole.replace(".", ",")
    return f"{sign}€{whole}" + (f".{dec}" if dec else "")


class Missing(Exception):
    pass


def tr(text, lang, missing):
    core = text.strip()
    if not core or not re.search(r"[A-Za-zÀ-ÿ€]", core):
        return text
    if core in TABLE[lang]:
        out = TABLE[lang][core]
    elif lang == "en" and _money_en(core):
        out = _money_en(core)
    elif lang == "sq" and MONEY.match(core):
        out = core
    elif core in NAMES or KEEP.match(core):
        out = core
    else:
        missing.add(core)
        return text
    lead = text[: len(text) - len(text.lstrip())]
    trail = text[len(text.rstrip()):]
    return lead + out + trail


def map_href(href, lang):
    if href in HREFS[lang]:
        return HREFS[lang][href]
    if href.startswith("/") and not href.startswith("//"):
        path, _, frag = href.partition("#")
        if path in PATHS:
            return PATHS[path][lang] + (f"#{frag}" if frag else "")
        return href
    if href.startswith(WWW):
        base, _, frag = href.partition("#")
        if base in HREFS[lang]:
            return HREFS[lang][base] + (f"#{frag}" if frag else "")
    return href


def _jsonld(m, lang, missing):
    data = json.loads(m.group(2))

    def walk(v):
        if isinstance(v, dict):
            out = {}
            for k, x in v.items():
                if k == "inLanguage":
                    out[k] = x
                elif k in ("url", "@id") and isinstance(x, str) and x.startswith(SITE):
                    path = x[len(SITE):].partition("#")
                    out[k] = SITE + map_href(path[0], lang) + (f"#{path[2]}" if path[2] else "")
                else:
                    out[k] = walk(x)
            return out
        if isinstance(v, list):
            return [walk(x) for x in v]
        if isinstance(v, str) and re.search(r"[a-zà-ÿ]{3}", v) and not v.startswith("http") and " " in v:
            return tr(v, lang, missing)
        return v

    return m.group(1) + json.dumps(walk(data), ensure_ascii=False) + "</script>"


ATTR = re.compile(r'\b(aria-label|title|alt|content|data-l)="([^"]*)"')
HREF = re.compile(r'(<a\b[^>]*?)\bhref="([^"]*)"')


def _tag(tag, lang, missing):
    if tag.startswith("<!") or tag.startswith("</"):
        return tag
    skip_href = "hreflang=" in tag
    if not skip_href:
        tag = re.sub(r'\b(href|content)="(/[^"]*|https?://[^"]*|mailto:[^"]*)"',
                     lambda m: f'{m.group(1)}="{map_href(m.group(2), lang) if not m.group(2).startswith(SITE) else SITE + map_href(m.group(2)[len(SITE):], lang)}"', tag)
    if tag.startswith("<meta") and ('property="og:locale"' in tag):
        return tag.replace('content="it_IT"', f'content="{LOCALE[lang]}"')
    if tag.startswith("<html"):
        return tag.replace('lang="it"', f'lang="{lang}"')
    if 'data-lang="' + lang + '"' in tag:
        tag = tag.replace("<a ", '<a aria-current="true" ', 1)

    def attr(m):
        name, val = m.group(1), m.group(2)
        if name == "content" and not (tag.startswith("<meta") and re.search(r'(name="description"|property="og:(title|description)")', tag)):
            return m.group(0)
        return f'{name}="{tr(val, lang, missing)}"'

    return ATTR.sub(attr, tag)


def translate(html, lang):
    missing = set()
    kept = []

    def keep(m):
        kept.append(m.group(0))
        return f"\x00{len(kept) - 1}\x00"

    # le righe di esempio nelle tre lingue restano come sono
    html = re.sub(r'<div lang="(?:it|en|sq)">.*?</div>', keep, html, flags=re.S)
    html = re.sub(r'(<script type="application/ld\+json">)(.*?)</script>', lambda m: _jsonld(m, lang, missing), html, flags=re.S)
    parts = re.split(r"(<script\b.*?</script>|<svg width=\"0\".*?</svg>|<[^>]+>)", html, flags=re.S)
    out = []
    for p in parts:
        if not p:
            continue
        if p.startswith("<script") or p.startswith('<svg width="0"'):
            out.append(p)
        elif p.startswith("<"):
            out.append(_tag(p, lang, missing))
        else:
            out.append(tr(p, lang, missing))
    if missing:
        raise Missing(f"{lang}: {len(missing)} testi senza traduzione:\n" + "\n".join(sorted(missing)))
    res = "".join(out)
    return re.sub(r"\x00(\d+)\x00", lambda m: kept[int(m.group(1))], res)
