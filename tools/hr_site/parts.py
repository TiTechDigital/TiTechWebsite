"""Parti condivise del sito hr.titechdigital.it: icone, testata con menu a tendina, menu mobile, chiusura, piè di pagina."""

SITE = "https://hr.titechdigital.it"
APP = "https://cloudhr.titechdigital.it/login"
DEMO = "https://www.titechdigital.it/contatti/?per=hr&cosa=demo"
QUOTE = "https://www.titechdigital.it/contatti/?per=hr&cosa=preventivo"
INFO = "https://www.titechdigital.it/contatti/?per=hr&cosa=info"
WA = "https://wa.me/393509205365?text=Ciao%20TiTech,%20vorrei%20una%20demo%20di%20TiTech%20HR."
WWW = "https://www.titechdigital.it"

# Indirizzi delle pagine nelle tre lingue (chiave = indirizzo italiano)
PATHS = {
    "/": {"en": "/en/", "sq": "/sq/"},
    "/funzioni/": {"en": "/en/features/", "sq": "/sq/funksionet/"},
    "/paghe/": {"en": "/en/payroll/", "sq": "/sq/pagat/"},
    "/consulenti/": {"en": "/en/consultants/", "sq": "/sq/konsulentet/"},
    "/prezzi/": {"en": "/en/pricing/", "sq": "/sq/cmimet/"},
    "/sicurezza/": {"en": "/en/security/", "sq": "/sq/siguria/"},
}
LANGS = (("it", "Italiano"), ("en", "English"), ("sq", "Shqip"))


def lpath(path, lang):
    if path not in PATHS:
        path = "/"
    return path if lang == "it" else PATHS[path][lang]


def langs(path, cls):
    links = "".join(f'<a href="{lpath(path, code)}" hreflang="{code}" lang="{code}" data-lang="{code}">{name}</a>' for code, name in LANGS)
    return f'<div class="{cls}"><span>Lingua</span>{links}</div>'

ICONS = {
    "check": '<path d="M20 6 9 17l-5-5"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "menu": '<path d="M4 7h16M4 12h16M4 17h16"/>',
    "x": '<path d="M18 6 6 18M6 6l12 12"/>',
    "chev": '<path d="m6 9 6 6 6-6"/>',
    "pin": '<path d="M12 21s-7-6.2-7-11a7 7 0 0 1 14 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/>',
    "lang": '<path d="M4 5h9M8.5 3v2M6 5c0 4 3 7 6 8M11 5c0 4-3 7-7 8"/><path d="m13 21 4-9 4 9M14.5 18h5"/>',
    "doc": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h6"/>',
    "lock": '<rect x="4" y="11" width="16" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/>',
    "shield": '<path d="M12 3 4 6v6c0 5 3.4 8.3 8 9 4.6-.7 8-4 8-9V6z"/><path d="m9 12 2 2 4-4"/>',
    "db": '<ellipse cx="12" cy="5" rx="8" ry="3"/><path d="M4 5v6c0 1.7 3.6 3 8 3s8-1.3 8-3V5M4 11v6c0 1.7 3.6 3 8 3s8-1.3 8-3v-6"/>',
    "key": '<circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3M15 8l2 2"/>',
    "user": '<circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/>',
    "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14.2a6.5 6.5 0 0 1 3.5 5.8"/>',
    "cal": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>',
    "wallet": '<path d="M3 7a2 2 0 0 1 2-2h13v4"/><path d="M3 7v11a2 2 0 0 0 2 2h15V9H5a2 2 0 0 1-2-2z"/><path d="M16 14h.01"/>',
    "home": '<path d="m3 11 9-7 9 7"/><path d="M5 10v10h14V10"/>',
    "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
    "brief": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "target": '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
    "chart": '<path d="M4 20V10M10 20V4M16 20v-7M22 20H2"/>',
    "dl": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "building": '<rect x="4" y="3" width="16" height="18" rx="1.5"/><path d="M9 7h.01M15 7h.01M9 11h.01M15 11h.01M9 15h.01M15 15h.01M10 21v-3h4v3"/>',
    "filecheck": '<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 15l2 2 4-4"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "scale": '<path d="M12 3v18M7 21h10M5 7h14M5 7l-3 7a3.5 3.5 0 0 0 6 0zM19 7l-3 7a3.5 3.5 0 0 0 6 0z"/>',
    "book": '<path d="M4 4.5A2.5 2.5 0 0 1 6.5 2H20v17H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 19.5V4.5M20 19v3H6.5"/>',
    "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/>',
    "phone": '<rect x="7" y="2" width="10" height="20" rx="2.5"/><path d="M11 18h2"/>',
    "plug": '<path d="M9 3v5M15 3v5M6 8h12v3a6 6 0 0 1-12 0zM12 17v4"/>',
    "receipt": '<path d="M5 3h14v18l-3-2-2 2-2-2-2 2-2-2-3 2z"/><path d="M9 8h6M9 12h6"/>',
    "search": '<circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/>',
    "eye": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "history": '<path d="M3 12a9 9 0 1 0 3-6.7L3 8"/><path d="M3 3v5h5M12 7v5l3 2"/>',
}


def ico(name, cls="ico"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def sprite():
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false">{syms}</svg>'


def mi(href, icon, title, text):
    return f'<li><a class="mi" href="{href}"><span class="mi__ic">{ico(icon)}</span><span><strong>{title}</strong><span>{text}</span></span></a></li>'


PRODOTTO = [
    ("Persone", [
        ("/funzioni/dipendenti/", "users", "Dipendenti e contratti", "Anagrafica, documenti e storico"),
        ("/funzioni/ferie-presenze/", "cal", "Ferie e presenze", "Richieste, approvazioni, calendario"),
        ("/funzioni/spazio-dipendente/", "phone", "Spazio del dipendente", "Cedolini e richieste dal telefono"),
    ]),
    ("Paghe", [
        ("/paghe/cedolino/", "receipt", "Cedolino italiano", "IRPEF, INPS, cuneo fiscale, TFR"),
        ("/paghe/prospetti/", "filecheck", "F24, UniEmens e CU", "File nei formati ufficiali"),
        ("/paghe/contratti-collettivi/", "scale", "Contratti collettivi", "Terziario e Metalmeccanica"),
    ]),
    ("Altro", [
        ("/funzioni/note-spese/", "wallet", "Note spese", "Richiesta, approvazione, rimborso"),
        ("/funzioni/selezione/", "search", "Selezione", "Annunci, candidature, colloqui"),
        ("/funzioni/valutazioni/", "target", "Valutazioni e obiettivi", "Cicli di valutazione"),
    ]),
]
SOLUZIONI = [
    ("Per chi", [
        ("/funzioni/", "building", "Piccole e medie imprese", "Da 5 a 200 dipendenti"),
        ("/consulenti/", "brief", "Consulenti del lavoro", "Dati dei clienti già pronti"),
        ("/funzioni/spazio-dipendente/", "user", "Dipendenti", "Tutto il loro lavoro in un posto"),
    ]),
    ("Con", [
        ("https://erp.titechdigital.it/", "plug", "TiTechERP", "Il gestionale sulla stessa piattaforma"),
        (f"{WWW}/stokka/", "db", "Stokka WMS", "Il software di magazzino"),
        (f"{WWW}/prodotti/", "plug", "Tutti i prodotti TiTech", "Magazzino, gestionale e personale"),
        ("/sicurezza/", "shield", "Sicurezza e privacy", "Dati in Europa, accessi per ruolo"),
    ]),
]
RISORSE = [
    ("Leggi", [
        (f"{WWW}/blog/ferie-permessi-presenze-piccole-imprese/", "book", "Ferie e presenze senza Excel", "Guida per le piccole imprese"),
        (f"{WWW}/blog/software-buste-paga-cosa-fa-cosa-resta-al-consulente/", "book", "Software paghe e consulente", "Cosa fa il software, cosa resta a lui"),
        (f"{WWW}/blog/taglio-cuneo-fiscale-2026-busta-paga/", "book", "Taglio del cuneo fiscale 2026", "Come entra nel cedolino"),
        (f"{WWW}/blog/", "book", "Blog di TiTech", "Tutti gli articoli"),
    ]),
    ("Azienda", [
        ("/sicurezza/", "shield", "Sicurezza", "Come proteggiamo i dati"),
        (f"{WWW}/privacy-titechhr/", "lock", "Privacy", "Informativa di TiTech HR"),
        (f"{WWW}/contatti/", "mail", "Contatti", "Novara, email e telefono"),
    ]),
]


def _feature(title, text, link_text, href):
    return (f'<a class="feat" href="{href}"><div class="feat__img" aria-hidden="true"><i></i><i></i><i></i><b><i></i><i></i><i></i></b></div>'
            f'<div><strong>{title}</strong><p>{text}</p></div><span class="lnk">{link_text} {ico("arrow")}</span></a>')


def _panel(pid, groups, feature, three=False):
    cols = "".join(f'<div><h2>{g}</h2><ul>{"".join(mi(*it) for it in items)}</ul></div>' for g, items in groups)
    cls = "mega__in mega__in--3" if three else "mega__in"
    return f'<div class="mega" id="{pid}" data-panel><div class="wrap {cls}">{cols}{feature}</div></div>'


def header(current="", path="/"):
    def cur(name):
        return ' aria-current="page"' if current == name else ""

    panels = (
        _panel("m-prodotto", PRODOTTO, _feature("Guarda TiTech HR dal vivo", "20 minuti sui tuoi casi: ferie, cedolini e file per il consulente.", "Prenota una demo", DEMO))
        + _panel("m-soluzioni", SOLUZIONI, _feature("Sei un consulente del lavoro?", "Ricevi dai clienti cedolini calcolati e file pronti da controllare.", "Scopri come", "/consulenti/"), three=True)
        + _panel("m-risorse", RISORSE, _feature("Costruito su regole ufficiali", "Circolari dell'Agenzia delle Entrate e dell'INPS, schemi ufficiali, contratti collettivi.", "Vedi le paghe", "/paghe/"), three=True)
    )
    btn = lambda pid, label: f'<button class="mnu__t" type="button" aria-expanded="false" aria-controls="{pid}" data-mega>{label} {ico("chev", "ico chev")}</button>'
    return f'''<header class="hdr" id="top">
  <div class="wrap hdr__in">
    <a class="brand" href="/"><img src="/assets/logo.svg" width="28" height="28" alt=""><span>TiTech HR</span></a>
    <nav aria-label="Principale">
      <ul class="mnu">
        <li>{btn("m-prodotto", "Prodotto")}</li>
        <li>{btn("m-soluzioni", "Soluzioni")}</li>
        <li>{btn("m-risorse", "Risorse")}</li>
        <li><a class="mnu__t" href="/paghe/"{cur("paghe")}>Paghe</a></li>
        <li><a class="mnu__t" href="/prezzi/"{cur("prezzi")}>Prezzi</a></li>
      </ul>
    </nav>
    <div class="hdr__act">
      <a class="btn btn--sm btn--line hdr__login" href="{APP}">Accedi</a>
      <a class="btn btn--sm btn--demo" href="{DEMO}">Richiedi una demo</a>
      <button class="burger" type="button" aria-haspopup="dialog" aria-controls="sheet" aria-label="Apri il menu">{ico("menu")}</button>
    </div>
  </div>
  {panels}
</header>
<div class="scrim" aria-hidden="true"></div>
{sheet(path)}'''


def sheet(path="/"):
    def acc(title, groups):
        links = "".join(f'<li><a href="{h}">{t}</a></li>' for _, items in groups for (h, _i, t, _d) in items)
        return f'<details><summary>{title} {ico("chev", "ico chev")}</summary><ul>{links}</ul></details>'

    return f'''<dialog class="sheet" id="sheet" aria-label="Menu" tabindex="-1">
  <div class="sheet__top">
    <a class="brand" href="/"><img src="/assets/logo.svg" width="28" height="28" alt=""><span>TiTech HR</span></a>
    <button class="burger" type="button" data-close aria-label="Chiudi il menu">{ico("x")}</button>
  </div>
  <nav class="sheet__body" aria-label="Menu mobile">
    {acc("Prodotto", PRODOTTO)}
    {acc("Soluzioni", SOLUZIONI)}
    {acc("Risorse", RISORSE)}
    <a class="sheet__link" href="/paghe/">Paghe</a>
    <a class="sheet__link" href="/prezzi/">Prezzi</a>
    <div class="sheet__cta">
      <a class="btn" href="{DEMO}">Richiedi una demo</a>
      <a class="btn btn--line" href="{APP}">Accedi</a>
    </div>
    {langs(path, "lsw lsw--sheet")}
  </nav>
</dialog>'''


def closing(title="Ti mostriamo TiTech HR in 20 minuti.", text="Dicci quante persone hai, che contratto collettivo applichi e chi fa oggi le buste paga. La demo la facciamo sui tuoi casi, non su dati di esempio."):
    return f'''<section class="end" aria-labelledby="h-end">
  <div class="wrap">
    <h2 id="h-end">{title}</h2>
    <p>{text}</p>
    <div class="end__act">
      <a class="btn btn--lg" href="{DEMO}">Richiedi una demo</a>
      <a class="btn btn--lg btn--line" href="{WA}">Scrivici su WhatsApp</a>
    </div>
  </div>
</section>'''


def footer(path="/"):
    def col(title, links):
        items = "".join('<li><a href="%s">%s</a></li>' % (h, t) for h, t in links)
        return f'<div><h2>{title}</h2><ul>{items}</ul></div>'
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr__g">
      <div class="ftr__b">
        <a class="brand" href="/"><img src="/assets/logo.svg" width="28" height="28" alt=""><span>TiTech HR</span></a>
        <p>Personale e buste paga per le aziende italiane. Sviluppato a Novara.</p>
      </div>
      {col("Prodotto", [("/funzioni/", "Funzioni"), ("/paghe/", "Paghe"), ("/prezzi/", "Prezzi"), (APP, "Accedi")])}
      {col("Soluzioni", [("/funzioni/", "Piccole e medie imprese"), ("/consulenti/", "Consulenti del lavoro"), ("https://erp.titechdigital.it/", "TiTechERP"), (WWW + "/stokka/", "Stokka WMS")])}
      {col("Azienda", [(WWW + "/chi-siamo/", "Chi siamo"), (WWW + "/blog/", "Blog"), ("/sicurezza/", "Sicurezza"), (WWW + "/contatti/", "Contatti")])}
      {col("Legale", [(WWW + "/privacy-titechhr/", "Privacy"), (WWW + "/termini-titechhr/", "Condizioni d'uso"), (WWW + "/cookie/", "Cookie"), ("mailto:info@titechdigital.it", "info@titechdigital.it")])}
    </div>
    {langs(path, "lsw")}
    <div class="ftr__l">
      <span>© 2026 TiTech Digital · Novara · P.IVA 02829190038</span>
      <a href="tel:+393509205365" style="color:inherit">+39 350 920 5365</a>
    </div>
  </div>
</footer>'''


def page(path, title, desc, body, current="", jsonld=""):
    url = SITE + path
    alts = ""
    if path in PATHS:
        alts = "".join(f'<link rel="alternate" hreflang="{c}" href="{SITE}{lpath(path, c)}">\n' for c, _n in LANGS)
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{lpath(path, "en")}">'

    ld = f'<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<meta name="theme-color" content="#ffffff">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="it_IT">
{alts}
<meta property="og:site_name" content="TiTech HR">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/logo.png">
<meta name="twitter:card" content="summary">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/logo.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch.png">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="/assets/hr.css?v=6">
{ld}
</head>
<body>
<a class="skip" href="#main">Vai al contenuto</a>
{sprite()}
{header(current, path)}
<main id="main">
{body}
</main>
{footer(path)}
<script src="/assets/hr.js?v=6" defer></script>
</body>
</html>
'''
