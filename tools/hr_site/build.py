"""Genera hr-site/ (sito di TiTech HR). Uso: python3 tools/hr_site/build.py

Le cifre del cedolino vengono dal motore paghe di TiTech HR (hrms/regional/italy/engine.py), mese di novembre 2026,
senza addizionali: Sara 24.500 €/14, Luca 28.000 €/14, Ahmed 31.200 €/13, Ana 36.400 €/13, Marco 22.100 €/14.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from parts import APP, DEMO, SITE, WWW, closing, ico, page  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "hr-site"))

CHECK = ico("check")


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{CHECK}<span>{t}</span></li>" for t in items) + "</ul>"


# ---------------------------------------------------------------- product window
def side(active):
    items = [("home", "Home", ""), ("users", "Dipendenti", ""), ("clock", "Presenze", ""), ("cal", "Ferie e permessi", "3"),
             ("receipt", "Paghe", ""), ("wallet", "Note spese", ""), ("search", "Selezione", "")]
    rows = "".join(f'<div class="si{" is-on" if label == active else ""}">{ico(i)}<span>{label}</span>{f"<em>{n}</em>" if n else ""}</div>' for i, label, n in items)
    return f'''<div class="side" aria-hidden="true">
  <div class="ws"><img src="/assets/logo.svg" width="22" height="22" alt=""><div>TiTech Digital<small>Novara</small></div></div>
  {rows}
  <div class="side__sep"></div>
  <div class="si{" is-on" if active == "Prospetti" else ""}">{ico("filecheck")}<span>Prospetti</span></div>
  <div class="si">{ico("chart")}<span>Report</span></div>
  <div class="side__me"><span class="av av--7">ER</span><div><b style="font-weight:600;color:var(--ink)">Elena Ricci</b><small style="display:block;color:var(--faint);font-size:.75rem">Responsabile HR</small></div></div>
</div>'''


PEOPLE = [("SC", 1, "Sara Colombo", "Amministrazione"), ("LM", 2, "Luca Moretti", "Magazzino"), ("AB", 3, "Ahmed Benali", "Logistica"),
          ("AP", 4, "Ana Popescu", "Vendite"), ("MG", 5, "Marco Galli", "Produzione")]


def who(i):
    ini, c, name, dept = PEOPLE[i]
    return f'<div class="who"><span class="av av--{c}">{ini}</span><div>{name}<small>{dept}</small></div></div>'


def panel_ferie():
    rows = [
        (0, "Ferie", "3–7 ago", "5 giorni", "12 giorni"),
        (1, "Permesso ROL", "20 ago, 14:00–18:00", "4 ore", "28 ore"),
        (2, "Ferie", "24–28 ago", "5 giorni", "9 giorni"),
        (3, "Permesso Legge 104", "12 ago", "1 giorno", "2 giorni"),
    ]
    tr = "".join(f'<tr><td class="c-who">{who(i)}</td><td data-l="Tipo">{t}</td><td class="num" data-l="Periodo">{p}</td><td class="num" data-l="Durata">{d}</td><td class="num" data-l="Saldo dopo">{s}</td><td class="c-act"><span class="acts"><span>Approva</span><span>Rifiuta</span></span></td></tr>' for i, t, p, d, s in rows)
    return f'''<div class="main">
  <div class="main__h"><div><h3>Ferie e permessi</h3><p>Agosto 2026 · TiTech Digital</p></div>
    <div style="display:flex;gap:8px"><span class="fake-btn fake-btn--line">{ico("cal")}Calendario</span><span class="fake-btn">{ico("plus")}Nuova richiesta</span></div></div>
  <div class="seg"><span class="is-on">Da approvare<b>4</b></span><span>Approvate</span><span>Rifiutate</span></div>
  <div class="t-scroll"><table class="grid-t"><thead><tr><th>Dipendente</th><th>Tipo</th><th>Periodo</th><th>Durata</th><th>Saldo dopo</th><th></th></tr></thead><tbody>{tr}</tbody></table></div>
</div>'''


PAY = [(0, "Terziario · 14 mensilità", "1.750,00", "1.527,23", "ok", "Confermato"),
       (1, "Terziario · 14 mensilità", "2.000,00", "1.688,31", "ok", "Confermato"),
       (2, "Terziario · 13 mensilità", "2.400,00", "1.940,17", "warn", "Bozza"),
       (3, "Terziario · 13 mensilità", "2.800,00", "2.166,67", "ok", "Confermato"),
       (4, "Terziario · 14 mensilità", "1.578,57", "1.414,14", "warn", "Bozza")]


def panel_paghe():
    tr = "".join(f'<tr><td class="c-who">{who(i)}</td><td data-l="Contratto">{c}</td><td class="r num" data-l="Lordo">{l} €</td><td class="r num" data-l="Netto">{n} €</td><td class="c-st"><span class="pill pill--{k}">{s}</span></td></tr>' for i, c, l, n, k, s in PAY)
    return f'''<div class="main">
  <div class="main__h"><div><h3>Paghe · novembre 2026</h3><p>5 cedolini · F24 da versare entro il 16 dicembre</p></div>
    <div style="display:flex;gap:8px"><span class="fake-btn fake-btn--line">{ico("dl")}Libro Unico</span><span class="fake-btn">{ico("check")}Conferma cedolini</span></div></div>
  <div class="sum"><div><span>Lordo totale</span><strong class="num">10.528,57 €</strong></div><div><span>Netto in busta</span><strong class="num">8.736,52 €</strong></div>
    <div><span>IRPEF trattenuta</span><strong class="num">969,56 €</strong></div><div><span>Costo azienda</span><strong class="num">13.811,43 €</strong></div></div>
  <div class="t-scroll"><table class="grid-t"><thead><tr><th>Dipendente</th><th>Contratto</th><th class="r">Lordo</th><th class="r">Netto</th><th>Stato</th></tr></thead><tbody>{tr}</tbody></table></div>
</div>'''


def panel_persone():
    data = [(0, "Impiegata", "Indeterminato", "10 gen 2025"), (1, "Magazziniere", "Indeterminato", "3 mar 2025"),
            (2, "Autista", "Determinato", "2 giu 2026"), (3, "Commerciale", "Indeterminato", "15 set 2025"), (4, "Operaio", "Indeterminato", "7 apr 2026")]
    tr = "".join(f'<tr><td class="c-who">{who(i)}</td><td data-l="Ruolo">{r}</td><td data-l="Contratto"><span class="pill pill--{"info" if c == "Determinato" else "mute"} pill--plain">{c}</span></td><td class="num" data-l="Assunzione">{d}</td><td class="c-st"><span class="pill pill--ok">Attivo</span></td></tr>' for i, r, c, d in data)
    return f'''<div class="main">
  <div class="main__h"><div><h3>Dipendenti</h3><p>5 attivi · sede di Novara</p></div>
    <div style="display:flex;gap:8px"><span class="fake-btn fake-btn--line">{ico("dl")}Importa da Excel</span><span class="fake-btn">{ico("plus")}Nuovo dipendente</span></div></div>
  <div class="t-scroll"><table class="grid-t"><thead><tr><th>Nome</th><th>Ruolo</th><th>Contratto</th><th>Assunzione</th><th>Stato</th></tr></thead><tbody>{tr}</tbody></table></div>
</div>'''


def file_row(tag, title, sub, pill, ptxt):
    return f'<div class="file"><span class="file__ic">{tag}</span><div><strong>{title}</strong><small>{sub}</small></div><span class="pill pill--{pill}">{ptxt}</span><span class="dl">{ico("dl")}</span></div>'


def panel_file():
    files = "".join([
        file_row("F24", "F24 · novembre 2026", "Ritenute IRPEF, addizionali e contributi INPS · versamento entro il 16/12", "warn", "Da controllare"),
        file_row("XML", "UniEmens · novembre 2026", "Verificato contro lo schema pubblicato dall'INPS · invio entro il 31/12", "ok", "Schema valido"),
        file_row("LUL", "Libro Unico · novembre 2026", "PDF con presenze e voci di 5 dipendenti", "ok", "Pronto"),
        file_row("CU", "Certificazione Unica 2027", "Redditi 2026 di ogni dipendente", "mute", "A gennaio"),
    ])
    return f'''<div class="main">
  <div class="main__h"><div><h3>Prospetti per il consulente</h3><p>Generati dai cedolini confermati di novembre 2026</p></div>
    <span class="fake-btn">{ico("mail")}Invia al consulente</span></div>
  <div class="files">{files}</div>
</div>'''


def tour():
    tabs = [("ferie", "cal", "Ferie e permessi", "Ferie e permessi", panel_ferie), ("paghe", "receipt", "Paghe", "Paghe", panel_paghe),
            ("persone", "users", "Dipendenti", "Dipendenti", panel_persone), ("file", "filecheck", "Prospetti", "Prospetti", panel_file)]
    btns = "".join(f'<button class="tab" type="button" role="tab" id="tab-{k}" aria-controls="tp-{k}" aria-selected="{"true" if n == 0 else "false"}" tabindex="{0 if n == 0 else -1}">{ico(i)}{label}</button>'
                   for n, (k, i, label, _a, _f) in enumerate(tabs))
    panels = "".join(f'<div class="app" role="tabpanel" id="tp-{k}" aria-labelledby="tab-{k}"{"" if n == 0 else " hidden"} tabindex="0">{side(active)}{fn()}</div>'
                     for n, (k, _i, _l, active, fn) in enumerate(tabs))
    return f'<div class="stage"><div class="tabs" role="tablist" aria-label="Schermate di TiTech HR">{btns}</div>{panels}</div>'


def cal_aug():
    out = ['<span class="o"></span>'] * 5
    for d in range(1, 32):
        wd = (5 + d - 1) % 7  # 1 agosto 2026 = sabato (indice 5, lunedì = 0)
        cls = "fe" if d == 15 else "we" if wd >= 5 else "lv" if 3 <= d <= 7 else "pe" if d == 20 else ""
        out.append(f'<span class="{cls}">{d}</span>' if cls else f"<span>{d}</span>")
    head = "".join(f"<b>{x}</b>" for x in ("Lu", "Ma", "Me", "Gi", "Ve", "Sa", "Do"))
    return f'''<div class="cal__h"><span>Agosto 2026</span><small>Sara Colombo</small></div>
<div class="cal" role="img" aria-label="Calendario di agosto 2026: ferie dal 3 al 7, Ferragosto il 15, permesso il 20"><div style="display:contents" aria-hidden="true">{head}{"".join(out)}</div></div>
<div class="legend" aria-hidden="true"><span><i style="background:var(--ink)"></i>Ferie</span><span><i style="background:var(--acc-soft);border:1px solid var(--info)"></i>Permesso</span><span><i style="background:var(--bad-bg);border:1px solid var(--bad)"></i>Festività</span></div>'''


def phone():
    return f'''<div class="phone" role="img" aria-label="Spazio del dipendente sul telefono: cedolino di novembre, 12 giorni di ferie residue, una nota spese in attesa">
  <div class="phone__scr" aria-hidden="true">
    <div class="phone__hi">Ciao Sara<small>Martedì 1 dicembre</small></div>
    <div class="tile">{ico("receipt")}<div><strong>Cedolino di novembre</strong><small>Netto 1.527,23 €</small></div><span class="pill pill--info pill--plain">PDF</span></div>
    <div class="tile">{ico("cal")}<div><strong>Ferie residue</strong><small>Anno 2026</small></div><span class="pill pill--ok pill--plain">12 gg</span></div>
    <div class="tile">{ico("wallet")}<div><strong>Trasferta Torino</strong><small>86,40 € · 2 ricevute</small></div><span class="pill pill--warn pill--plain">In attesa</span></div>
    <div class="tile" style="justify-content:center;font-weight:600;color:var(--ink)">{ico("plus")}Chiedi ferie o permesso</div>
  </div>
</div>'''


def slip_breakdown():
    rows = [("Retribuzione lorda", "2.000,00 €", ""), ("Contributi INPS del dipendente (9,19%)", "−183,80 €", "color:var(--bad)"),
            ("Imponibile fiscale", "1.816,20 €", ""), ("Reddito annuo stimato per le detrazioni", "21.794,40 €", "color:var(--faint)"),
            ("IRPEF del mese, dopo le detrazioni", "−127,89 €", "color:var(--bad)")]
    tr = "".join(f'<div class="mini__row"><span>{a}</span><span class="num r" style="{s}">{b}</span></div>' for a, b, s in rows)
    return f'''<div class="mini" role="group" aria-label="Esempio di cedolino spiegato voce per voce">
  <div class="mini__h"><span>Luca Moretti · marzo 2026</span><small>RAL 28.000 € · 14 mensilità</small></div>
  {tr}
  <div class="mini__row" style="background:var(--soft);font-weight:700;color:var(--ink)"><span>Netto in busta</span><span class="num r">1.688,31 €</span></div>
</div>'''


FILINGS = [("Cedolino", "Calcolo completo e stampa in PDF per ogni dipendente", "ok", "Pronto"),
           ("Libro Unico (LUL)", "Stampa mensile con presenze e voci di ogni dipendente", "ok", "Pronto"),
           ("UniEmens", "File XML mensile, verificato contro lo schema pubblicato dall'INPS", "warn", "Da controllare col programma INPS"),
           ("F24", "File telematico con ritenute IRPEF, addizionali e contributi INPS", "warn", "Da controllare col Desktop Telematico"),
           ("Certificazione Unica", "File annuale con redditi, ritenute e contributi di ogni dipendente", "warn", "Da controllare col Desktop Telematico")]


def filings_table():
    rows = "".join(f'<div class="ft__r"><strong>{a}</strong><span>{b}</span><div><span class="pill pill--{k}">{s}</span></div></div>' for a, b, k, s in FILINGS)
    return f'<div class="ft" role="table" aria-label="Documenti preparati da TiTech HR"><div class="ft__r ft__h" role="row"><span>Documento</span><span>Cosa prepara TiTech HR</span><span>Stato oggi</span></div>{rows}</div>'


def faq(items):
    return "".join(f'<details><summary>{q}<span class="pl" aria-hidden="true"></span></summary><p>{a}</p></details>' for q, a in items)


def faq_ld(items):
    import re
    strip = lambda s: re.sub(r"<[^>]+>", "", s)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q), "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in items]}


ORG = {"@type": "Organization", "@id": WWW + "/#organization", "name": "TiTech Digital", "url": WWW + "/", "email": "info@titechdigital.it",
       "telephone": "+39 350 9205365", "vatID": "IT02829190038", "address": {"@type": "PostalAddress", "addressLocality": "Novara", "addressCountry": "IT"}}
APPLD = {"@type": "SoftwareApplication", "@id": SITE + "/#software", "name": "TiTech HR", "applicationCategory": "BusinessApplication", "operatingSystem": "Web",
         "url": SITE + "/", "inLanguage": ["it-IT", "en", "sq"], "publisher": {"@id": WWW + "/#organization"},
         "offers": [{"@type": "Offer", "name": "Persone", "price": "3.50", "priceCurrency": "EUR", "description": "Per dipendente attivo al mese, IVA esclusa, minimo 30 euro al mese"},
                    {"@type": "Offer", "name": "Persone + Paghe", "price": "9.00", "priceCurrency": "EUR", "description": "Per dipendente attivo al mese, IVA esclusa, minimo 80 euro al mese"}]}


def ld(*nodes):
    return json.dumps({"@context": "https://schema.org", "@graph": list(nodes)}, ensure_ascii=False)


# ---------------------------------------------------------------- home
HOME_FAQ = [
    ("TiTech HR sostituisce il consulente del lavoro?", "No. Calcola i cedolini e prepara i file di F24, UniEmens e Certificazione Unica. Il consulente del lavoro li controlla, li firma e li invia, come oggi, ma senza ricopiare i dati."),
    ("Quali contratti collettivi gestisce?", "Oggi ci sono profili pronti per il Terziario Confcommercio e per la Metalmeccanica. Per altri contratti impostiamo il profilo durante l'avvio: chiedici prima se il tuo è già coperto."),
    ("Quanto tempo serve per partire?", "Di solito una settimana: configuriamo azienda e contratto, importiamo i dipendenti dal tuo Excel e facciamo un'ora di formazione."),
    ("Dove sono i dati e chi li vede?", "In un data center nell'Unione europea, a Stoccolma, con copie di sicurezza giornaliere cifrate. Ogni dipendente vede solo i propri dati."),
    ("Funziona dal telefono?", "Sì, dal browser del telefono, senza installare niente: ferie, permessi, cedolini e note spese."),
]


def home():
    std = ["Scaglioni IRPEF 2026", "Taglio del cuneo fiscale", "Trattamento integrativo", "Circolari INPS 94/2009 e 30/2010", "Tracciato F24 telematico",
           "Schema UniEmens dell'INPS", "Certificazione Unica 2026", "CCNL Terziario Confcommercio", "CCNL Metalmeccanica"]
    body = f'''
<section class="hero" aria-labelledby="h-hero">
  <div class="wrap">
    <div class="hero__top">
      <h1 class="h-xl" id="h-hero">Ferie, presenze e buste paga. <em>Finalmente in ordine.</em></h1>
      <div>
        <p class="lead">TiTech HR è il posto unico dove l'azienda gestisce le persone e il consulente del lavoro trova i dati pronti, ogni mese.</p>
        <div class="hero__act">
          <a class="btn btn--lg" href="{DEMO}">Richiedi una demo</a>
          <a class="btn btn--lg btn--line" href="/prezzi/">Vedi i prezzi</a>
        </div>
        <p class="hero__fine">Demo di 20 minuti sui tuoi casi. Sviluppato a Novara.</p>
      </div>
    </div>
    {tour()}
    <div class="std"><p>Costruito sulle regole italiane del 2026</p><ul>{"".join(f"<li>{s}</li>" for s in std)}</ul></div>
  </div>
</section>

<section class="sec" aria-labelledby="h-bento">
  <div class="wrap">
    <div class="sh"><h2 id="h-bento">Persone, assenze e cedolini, collegati tra loro</h2>
      <p>Persone, assenze e cedolini restano collegati. Cambi un dato una volta e lo ritrovi ovunque, dal calendario al file per l'INPS.</p></div>
    <div class="bento">
      <article class="card c-4"><div class="card__t"><h3>Ogni numero del cedolino ha un perché</h3><p>Lordo, contributi, imponibile, detrazioni e IRPEF: vedi ogni passaggio, non solo il netto.</p></div><div class="card__v">{slip_breakdown()}</div></article>
      <article class="card c-2"><div class="card__t"><h3>Dal telefono, per tutti</h3><p>Il dipendente scarica il cedolino e chiede ferie, senza app da installare.</p></div><div class="card__v">{phone()}</div></article>
      <article class="card c-2"><div class="card__t"><h3>Festività già caricate</h3><p>Calendario nazionale dal 2026 al 2028, pronto dal primo giorno.</p></div>
        <div class="card__v"><div class="hol"><div><b>Ferragosto</b><span>15 agosto</span></div><div><b>Ognissanti</b><span>1 novembre</span></div><div><b>Immacolata</b><span>8 dicembre</span></div><div><b>Natale</b><span>25 dicembre</span></div></div></div></article>
      <article class="card c-2"><div class="card__t"><h3>Italiano, inglese e albanese</h3><p>Ognuno usa TiTech HR nella sua lingua, sugli stessi dati.</p></div>
        <div class="card__v"><div class="lang"><div lang="it"><small>Italiano</small><strong>Richiesta ferie</strong><span>Approvata</span></div><div lang="en"><small>English</small><strong>Leave request</strong><span>Approved</span></div><div lang="sq"><small>Shqip</small><strong>Kërkesë për pushime</strong><span>Miratuar</span></div></div></div></article>
      <article class="card c-2"><div class="card__t"><h3>Note spese con la ricevuta</h3><p>Foto della ricevuta, approvazione del responsabile, rimborso dall'amministrazione.</p></div>
        <div class="card__v"><div class="mini"><div class="mini__row"><span>Trasferta Torino</span><span class="pill pill--warn">In attesa</span></div><div class="mini__row"><span>Pranzo con cliente</span><span class="pill pill--ok">Rimborsata</span></div><div class="mini__row"><span>Parcheggio Malpensa</span><span class="pill pill--ok">Rimborsata</span></div></div></div></article>
    </div>
  </div>
</section>

<section class="sec sec--soft" aria-labelledby="h-month">
  <div class="wrap">
    <div class="sh"><h2 id="h-month">Come va un mese con TiTech HR</h2>
      <p>Ogni passaggio parte dai dati del precedente. Nessuno ricopia niente.</p></div>
    <ol class="tl">
      <li><b>Durante il mese</b><h3>Ferie e presenze</h3><p>Le richieste approvate entrano nel calendario e nel cedolino.</p></li>
      <li><b>Alla chiusura</b><h3>Cedolini calcolati</h3><p>Con assenze, straordinari e trasferte del mese.</p></li>
      <li><b>Lo stesso giorno</b><h3>Ogni dipendente ha il suo</h3><p>Il cedolino in PDF arriva nello spazio personale.</p></li>
      <li><b>Entro il 16</b><h3>F24 pronto</h3><p>Ritenute e contributi da versare, nel tracciato telematico.</p></li>
      <li><b>Entro fine mese</b><h3>UniEmens pronto</h3><p>Il file per l'INPS, verificato contro lo schema ufficiale.</p></li>
    </ol>
  </div>
</section>

<section class="sec" aria-labelledby="h-aud">
  <div class="wrap">
    <div class="sh"><h2 id="h-aud">Chi lo usa, e per fare cosa</h2></div>
    <div class="aud">
      <article><h3>Chi guida l'azienda</h3><p>Sai sempre chi c'è, chi è in ferie e quanto costa il personale.</p>
        <ul><li>{CHECK}Costo del personale per mese e per persona</li><li>{CHECK}Approvazioni in un tocco</li><li>{CHECK}Niente fogli che girano per email</li></ul>
        <a class="lnk" href="/funzioni/">Le funzioni {ico("arrow")}</a></article>
      <article><h3>Il consulente del lavoro</h3><p>Riceve cedolini calcolati e file nei formati ufficiali, da controllare e inviare.</p>
        <ul><li>{CHECK}LUL, F24, UniEmens e CU già compilati</li><li>{CHECK}Meno dati da ricopiare per ogni cliente</li><li>{CHECK}Ogni calcolo è spiegato voce per voce</li></ul>
        <a class="lnk" href="/consulenti/">Per i consulenti {ico("arrow")}</a></article>
      <article><h3>Chi lavora con te</h3><p>Ha il suo spazio: cedolini, ferie residue e richieste, anche dal telefono.</p>
        <ul><li>{CHECK}Cedolino in PDF sempre disponibile</li><li>{CHECK}Ferie e permessi senza chiedere a voce</li><li>{CHECK}In italiano, inglese o albanese</li></ul>
        <a class="lnk" href="/funzioni/spazio-dipendente/">Lo spazio del dipendente {ico("arrow")}</a></article>
    </div>
  </div>
</section>

<section class="sec sec--dk dk" aria-labelledby="h-paghe">
  <div class="wrap">
    <div class="sh"><h2 id="h-paghe">Cosa riceve il consulente del lavoro</h2>
      <p>Dai cedolini confermati TiTech HR prepara i file nei formati ufficiali. Il consulente li controlla con i programmi dell'Agenzia delle Entrate e dell'INPS, li firma e li invia.</p></div>
    {filings_table()}
    <p class="note-dk">Gli stati sono quelli reali di oggi. Li aggiorniamo quando i file passano i controlli ufficiali con i dati dei primi clienti.</p>
    <p style="margin-top:28px"><a class="btn btn--white" href="/paghe/">Come calcola le paghe</a></p>
  </div>
</section>

<section class="sec" aria-labelledby="h-sic">
  <div class="wrap">
    <div class="sh"><h2 id="h-sic">Dove stanno i dati, e chi li vede</h2></div>
    <div class="sg">
      <div>{ico("pin")}<div><h3>Server nell'Unione europea</h3><p>Data center a Stoccolma, su Amazon Web Services.</p></div></div>
      <div>{ico("history")}<div><h3>Copie di sicurezza ogni giorno</h3><p>Backup cifrati, con una prova di ripristino già eseguita.</p></div></div>
      <div>{ico("eye")}<div><h3>Ognuno vede solo il suo</h3><p>Accessi per ruolo, verificati con prove di accesso da dipendente.</p></div></div>
      <div>{ico("key")}<div><h3>Accesso a due fattori</h3><p>Per gli amministratori, con l'app di autenticazione.</p></div></div>
    </div>
    <p style="margin-top:24px"><a class="lnk" href="/sicurezza/">Tutto sulla sicurezza {ico("arrow")}</a></p>
  </div>
</section>

<section class="sec sec--soft" aria-labelledby="h-prz">
  <div class="wrap">
    <div class="sh"><h2 id="h-prz">Quanto costa</h2><p>Un prezzo per dipendente attivo al mese, più l'avvio una volta sola.</p></div>
    {plans()}
    <p style="margin-top:24px"><a class="lnk" href="/prezzi/">Calcola il costo per la tua azienda e confronta i piani {ico("arrow")}</a></p>
  </div>
</section>

<section class="sec" aria-labelledby="h-faq">
  <div class="wrap faq">
    <div><h2 class="h-l" id="h-faq">Domande frequenti</h2><p style="margin-top:16px;color:var(--muted)">Non trovi la risposta? Scrivi a <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.</p></div>
    <div class="faq__l">{faq(HOME_FAQ)}</div>
  </div>
</section>
{closing()}'''
    return page("/", "TiTech HR: ferie, presenze e buste paga per aziende italiane",
                "TiTech HR è il software online per gestire dipendenti, ferie, presenze e cedolini italiani, con F24, UniEmens e CU pronti per il consulente. Dati in Europa.",
                body, "", ld(ORG, APPLD, faq_ld(HOME_FAQ)))


def plans(full=False):
    def col(pid, name, desc, price, unit, note, cta, cta_cls, href, list_title, items):
        li = "".join(f"<li>{CHECK}<span>{t}</span></li>" for t in items)
        return f'''<article class="pc" aria-labelledby="{pid}">
    <header class="pc__h"><h3 id="{pid}">{name}</h3><p>{desc}</p></header>
    <div class="pc__p"><p class="pc__amt"><strong class="num">{price}</strong></p><p class="pc__unit">{unit}</p><p class="pc__note">{note}</p></div>
    <div class="pc__cta"><a class="btn {cta_cls}" href="{href}">{cta}</a></div>
    <div class="pc__l"><p>{list_title}</p><ul>{li}</ul></div>
  </article>'''
    a = col("pl-1", "Persone", "Dipendenti, ferie e presenze. Le buste paga restano al tuo consulente.", "3,50 €", "a dipendente attivo, al mese", "Minimo 30 € al mese",
            "Richiedi una demo", "btn--line", "mailto:info@titechdigital.it?subject=TiTech%20HR%20-%20piano%20Persone", "Comprende",
            ["Anagrafica, contratti e documenti", "Ferie, ROL, malattia, congedi, Legge 104", "Saldi di ferie e permessi automatici", "Festività 2026–2028 già caricate",
             "Spazio del dipendente dal telefono", "Note spese, selezione, valutazioni"])
    b = col("pl-2", "Persone + Paghe", "Dalle presenze al cedolino, con i file pronti per il consulente.", "9 €", "a dipendente attivo, al mese", "Minimo 80 € al mese",
            "Richiedi una demo", "", "mailto:info@titechdigital.it?subject=TiTech%20HR%20-%20piano%20Persone%20%2B%20Paghe", "Tutto Persone, più",
            ["Cedolino italiano 2026", "IRPEF, INPS, cuneo fiscale, TFR", "Tredicesima, quattordicesima, conguaglio", "Straordinari, trasferte, malattia, maternità",
             "Libro Unico, F24, UniEmens, CU", "Costo del personale per mese"])
    c = col("pl-3", "Avvio", "Una volta sola, con qualsiasi piano. Lo facciamo noi, da Novara.", "450 €", "una tantum", "IVA esclusa",
            "Parliamone", "btn--line", DEMO, "Comprende",
            ["Azienda, sedi e contratto collettivo", "Importazione dei dipendenti da Excel", "Saldi iniziali di ferie e permessi", "Un'ora di formazione per l'HR",
             "Festività e tipi di assenza", "Guida breve per i dipendenti"])
    return f'''<div class="pg">
  {a}
  {b}
  {c}
</div>
<p class="fine">Prezzi IVA esclusa. Si contano i dipendenti attivi in ogni mese.</p>'''


# ---------------------------------------------------------------- funzioni: illustrazioni
from features import FEATURES  # noqa: E402


def vis_employee():
    rows = [("Contratto", "Indeterminato · Terziario"), ("Mensilità", "13"), ("Orario", "40 ore a settimana"), ("Assunzione", "15 set 2025"), ("Sede", "Novara")]
    tr = "".join(f'<div class="mini__row"><span style="color:var(--faint)">{a}</span><span class="num r" style="color:var(--ink)">{b}</span></div>' for a, b in rows)
    files = "".join(f'<div class="mini__row">{ico("doc")}<span>{n}</span></div>' for n in ("Contratto firmato.pdf", "Documento d'identità.pdf"))
    return f'''<div class="mini" role="group" aria-label="Scheda dipendente">
  <div class="mini__h"><span style="display:flex;align-items:center;gap:10px">{who(3)}</span><span class="pill pill--ok">Attivo</span></div>
  {tr}
  <div class="mini__row" style="background:var(--soft);font-weight:600;color:var(--ink)"><span>Allegati</span></div>
  {files}
</div>'''


def vis_leave():
    rows = [(0, "Ferie", "3–7 ago"), (1, "Permesso ROL", "20 ago, 14:00–18:00"), (3, "Permesso Legge 104", "12 ago")]
    tr = "".join(f'<div class="mini__row">{who(i)}<span style="margin-left:auto;text-align:right"><b style="display:block;color:var(--ink);font-weight:600">{t}</b><small style="color:var(--faint)">{p}</small></span></div>' for i, t, p in rows)
    return f'''<div class="duo"><div>{cal_aug()}</div><div class="mini"><div class="mini__h"><span>Da approvare</span><small>Agosto 2026</small></div>{tr}</div></div>'''


def vis_claim():
    rows = [("Treno andata e ritorno", "31,80 €"), ("Pranzo", "22,60 €"), ("Taxi", "32,00 €")]
    tr = "".join(f'<div class="mini__row"><span>{a}</span><small style="color:var(--faint)">{ico("doc", "ico ico--s")} ricevuta</small><span class="num r">{b}</span></div>' for a, b in rows)
    return f'''<div class="mini" role="group" aria-label="Nota spese · Trasferta Torino">
  <div class="mini__h"><span>Nota spese · Trasferta Torino</span><small>Sara Colombo</small></div>
  {tr}
  <div class="mini__row" style="background:var(--soft);font-weight:700;color:var(--ink)"><span>Totale</span><span class="num r">86,40 €</span></div>
  <div class="mini__row"><span class="pill pill--warn">In attesa di approvazione · Elena Ricci</span></div>
</div>'''


def vis_pipe():
    cols = [("Candidature", [("GR", 6, "Giulia R."), ("DT", 3, "Davide T."), ("FK", 5, "Fatima K.")]),
            ("Colloquio", [("PB", 2, "Paolo B."), ("EM", 4, "Elira M.")]), ("Offerta", [("SN", 1, "Simone N.")])]
    html = "".join(f'<div><h4><span>{t}</span><span class="num">{len(p)}</span></h4>' + "".join(f'<div class="cd"><span class="av av--{c}">{i}</span><span>{n}</span></div>' for i, c, n in p) + "</div>" for t, p in cols)
    return f'<div role="img" aria-label="Esempio di selezione per un magazziniere: candidature, colloqui e offerta"><div class="pipe" aria-hidden="true">{html}</div></div>'


def vis_goals():
    rows = [("Inventario senza differenze", 80), ("Patentino del muletto", 100), ("Formazione sicurezza", 50)]
    tr = "".join(f'<div class="mini__row" style="display:block"><div style="display:flex;justify-content:space-between;gap:12px"><span>{a}</span><span class="num">{v}%</span></div><div class="prog"><i style="width:{v}%"></i></div></div>' for a, v in rows)
    return f'<div class="mini"><div class="mini__h"><span>Obiettivi 2026 · Luca Moretti</span><small>Magazzino</small></div>{tr}</div>'


def vis_profiles():
    return '''<div class="mini"><div class="mini__h"><span>Profili dei contratti collettivi</span><small>Impostabili per cliente</small></div>
      <div class="mini__row"><span><b style="color:var(--ink)">Terziario Confcommercio</b><br><small style="color:var(--faint)">Divisore orario 168 · straordinari 15, 20, 30, 50%</small></span><span class="pill pill--ok">Pronto</span></div>
      <div class="mini__row"><span><b style="color:var(--ink)">Metalmeccanica</b><br><small style="color:var(--faint)">Divisore orario 173 · straordinari 25%</small></span><span class="pill pill--ok">Pronto</span></div>
      <div class="mini__row"><span><b style="color:var(--ink)">Il tuo contratto</b><br><small style="color:var(--faint)">Lo impostiamo durante l'avvio</small></span><span class="pill pill--mute">Su richiesta</span></div></div>'''


def vis_files():
    return f'<div class="app app--flat">{panel_file()}</div>'


VISUALS = {"employee": vis_employee, "leave": vis_leave, "phone": lambda: phone(), "claim": vis_claim, "pipe": vis_pipe, "goals": vis_goals,
           "slip": lambda: slip_breakdown(), "files": vis_files, "profiles": vis_profiles}
SECTION = {"funzioni": ("Funzioni", "/funzioni/"), "paghe": ("Paghe", "/paghe/")}


def fpath(f):
    return f"/{f['section']}/{f['slug'][0]}/"


def feature_page(f):
    it = lambda t: t[0]  # noqa: E731
    sec_name, sec_path = SECTION[f["section"]]
    specs = "".join(f"<div><dt>{it(a)}</dt><dd>{it(b)}</dd></div>" for a, b in f["specs"])
    faqs = [(it(q), it(a)) for q, a in f["faqs"]]
    others = [g for g in FEATURES if g["key"] != f["key"]]
    rel = "".join(f'<li><a href="{fpath(g)}"><strong>{it(g["name"])}</strong><span>{it(g["line"])}</span></a></li>' for g in others)
    body = f'''
<section class="ph"><div class="wrap">
  <p class="crumb"><a href="/">TiTech HR</a> / <a href="{sec_path}">{sec_name}</a> / <span aria-current="page">{it(f["name"])}</span></p>
  <h1 class="h-xl">{it(f["h1"])}</h1>
  <p class="lead">{it(f["lead"])}</p>
  <div class="hero__act"><a class="btn btn--lg" href="{DEMO}">Richiedi una demo</a><a class="btn btn--lg btn--line" href="/prezzi/">Vedi i prezzi</a></div>
</div></section>
<section class="fv"><div class="wrap"><div class="vis vis--big">{VISUALS[f["visual"]]()}</div></div></section>
<section class="sec" aria-labelledby="h-spec"><div class="wrap spec">
  <h2 class="h-m" id="h-spec">Cosa fa</h2>
  <dl class="spec__l">{specs}</dl>
</div></section>
<section class="sec sec--soft" aria-labelledby="h-fq"><div class="wrap faq">
  <div><h2 class="h-l" id="h-fq">Domande</h2></div>
  <div class="faq__l">{faq(faqs)}</div>
</div></section>
<section class="sec" aria-labelledby="h-rel"><div class="wrap">
  <h2 class="h-m" id="h-rel">Altre funzioni</h2>
  <ul class="ix">{rel}</ul>
</div></section>
{closing()}'''
    return page(fpath(f), it(f["title"]), it(f["lead"]), body, "paghe" if f["section"] == "paghe" else "", ld(ORG, APPLD, faq_ld(faqs)))


def index_list(section):
    return "".join(f'<li><a href="{fpath(g)}"><strong>{g["name"][0]}</strong><span>{g["line"][0]}</span></a></li>' for g in FEATURES if g["section"] == section)


# ---------------------------------------------------------------- funzioni (indice)
def funzioni():
    body = f'''
<section class="ph"><div class="wrap">
  <p class="crumb"><a href="/">TiTech HR</a> / Funzioni</p>
  <h1 class="h-xl">Dall'assunzione al cedolino.</h1>
  <p class="lead">Dall'assunzione al cedolino: anagrafica, assenze, spazio del dipendente, note spese, selezione e valutazioni.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <h2 class="h-m">Persone</h2>
  <ul class="ix">{index_list("funzioni")}</ul>
  <h2 class="h-m" style="margin-top:56px">Paghe</h2>
  <ul class="ix">{index_list("paghe")}</ul>
</div></section>
{closing()}'''
    return page("/funzioni/", "Funzioni di TiTech HR: dipendenti, ferie, presenze, note spese",
                "Anagrafica, ferie e presenze, spazio del dipendente, note spese, selezione e valutazioni: tutte le funzioni di TiTech HR.", body, "",
                ld(ORG, APPLD))


# ---------------------------------------------------------------- paghe (indice)
def paghe():
    src = [("Circolare Agenzia delle Entrate 4/E del 2025", "Detrazioni per lavoro dipendente e taglio del cuneo fiscale"),
           ("Circolari INPS 94/2009 e 30/2010", "Retribuzione media giornaliera di impiegati e operai per malattia e maternità"),
           ("Specifiche tecniche F24 dell'Agenzia delle Entrate", "Tracciato del file telematico, record da 1.900 caratteri"),
           ("Schema UniEmens dell'INPS", "Ogni file viene verificato contro lo schema pubblicato sul sito dell'INPS"),
           ("Certificazione Unica 2026, Allegato A", "Tracciato dei record del file annuale"),
           ("CCNL Terziario Confcommercio e Metalmeccanica", "Maggiorazioni degli straordinari e integrazioni di malattia e infortunio")]
    srcs = "".join(f"<li><strong>{a}</strong><span>{b}</span></li>" for a, b in src)
    body = f'''
<section class="ph"><div class="wrap">
  <p class="crumb"><a href="/">TiTech HR</a> / Paghe</p>
  <h1 class="h-xl">Il cedolino italiano, calcolato e spiegato.</h1>
  <p class="lead">TiTech HR calcola le buste paga con le regole del 2026 e prepara i file ufficiali per il consulente del lavoro. Ogni passaggio è visibile.</p>
  <div class="hero__act"><a class="btn btn--lg" href="{DEMO}">Richiedi una demo</a><a class="btn btn--lg btn--line" href="/consulenti/">Sei un consulente?</a></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <ul class="ix">{index_list("paghe")}</ul>
</div></section>
<section class="sec sec--dk dk" aria-labelledby="h-pr"><div class="wrap">
  <div class="sh"><h2 id="h-pr">LUL, F24, UniEmens e CU, nei formati ufficiali.</h2>
    <p>I file partono dai cedolini confermati. Il consulente del lavoro li controlla con i programmi ufficiali, li firma e li invia: TiTech HR non invia niente al suo posto.</p></div>
  {filings_table()}
</div></section>
<section class="sec" aria-labelledby="h-src"><div class="wrap">
  <div class="sh"><h2 id="h-src">Le fonti dei calcoli</h2><p>Le regole vengono dai documenti dell'Agenzia delle Entrate, dell'INPS e dei contratti collettivi, letti alla fonte.</p></div>
  <ul class="src">{srcs}</ul>
  <p class="fine">I parametri fiscali vanno verificati dal consulente del lavoro prima di emettere cedolini veri.</p>
</div></section>
{closing("Portiamo i tuoi cedolini in TiTech HR.", "Mandaci una busta paga di esempio, senza dati personali: la ricalcoliamo e ti mostriamo il confronto voce per voce.")}'''
    return page("/paghe/", "Paghe con TiTech HR: cedolino italiano, F24, UniEmens e CU",
                "Cedolini italiani 2026 calcolati e spiegati voce per voce, con Libro Unico, F24, UniEmens e Certificazione Unica nei formati ufficiali per il consulente.",
                body, "paghe", ld(ORG, APPLD))


# ---------------------------------------------------------------- consulenti
CONS_FAQ = [
    ("Devo cambiare il mio programma paghe?", "No. Puoi controllare i file di TiTech HR con i programmi ufficiali e inviarli come fai oggi. TiTech HR riduce il lavoro di raccolta e di inserimento dei dati."),
    ("Chi è responsabile dei calcoli?", "Il consulente del lavoro resta responsabile di ciò che firma e invia. TiTech HR mostra ogni passaggio del calcolo, così il controllo è veloce."),
    ("Posso seguire più aziende?", "Sì. Ogni cliente ha la sua azienda in TiTech HR, con i suoi dati e il suo contratto collettivo."),
    ("Come funziona il prezzo per i miei clienti?", "Il cliente paga il suo piano. Se porti più clienti, scrivici: prepariamo un accordo per lo studio."),
]


def consulenti():
    body = f'''
<section class="ph"><div class="wrap">
  <p class="crumb"><a href="/">TiTech HR</a> / Consulenti del lavoro</p>
  <h1 class="h-xl">Dati dei clienti già pronti, ogni mese.</h1>
  <p class="lead">Basta inseguire presenze e ferie per email. I tuoi clienti usano TiTech HR, tu ricevi cedolini calcolati e file nei formati ufficiali, da controllare e inviare.</p>
  <div class="hero__act"><a class="btn btn--lg" href="mailto:info@titechdigital.it?subject=TiTech%20HR%20per%20consulenti">Parliamone</a><a class="btn btn--lg btn--line" href="/paghe/">Come calcola le paghe</a></div>
</div></section>
<section class="sec sec--soft" aria-labelledby="h-c1"><div class="wrap">
  <div class="sh"><h2 id="h-c1">Cosa ricevi da ogni cliente.</h2></div>
  <div class="sg sg--3">
    <div>{ico("clock")}<div><h3>Presenze e assenze approvate</h3><p>Ferie, permessi, malattia e straordinari, già approvati dal cliente.</p></div></div>
    <div>{ico("receipt")}<div><h3>Cedolini calcolati</h3><p>Con ogni passaggio visibile, dal lordo al netto.</p></div></div>
    <div>{ico("doc")}<div><h3>Libro Unico</h3><p>La stampa mensile con presenze e voci.</p></div></div>
    <div>{ico("filecheck")}<div><h3>F24</h3><p>Il file telematico con ritenute e contributi del mese.</p></div></div>
    <div>{ico("db")}<div><h3>UniEmens</h3><p>Il file XML, già verificato contro lo schema dell'INPS.</p></div></div>
    <div>{ico("book")}<div><h3>Certificazione Unica</h3><p>Il file annuale con redditi e ritenute di ogni dipendente.</p></div></div>
  </div>
</div></section>
<section class="sec" aria-labelledby="h-c2"><div class="wrap">
  <div class="sh"><h2 id="h-c2">Come va il mese con lo studio</h2></div>
  <div class="pr-wrap"><table class="pr"><caption class="sr-only">Chi fa cosa, e quando</caption>
    <thead><tr><th scope="col">Quando</th><th scope="col">Chi</th><th scope="col">Cosa succede</th><th scope="col">Cosa esce</th></tr></thead>
    <tbody>
      <tr><th scope="row">Durante il mese</th><td>Il cliente</td><td>Approva ferie, permessi, straordinari e note spese</td><td>Presenze del mese</td></tr>
      <tr><th scope="row">Fine mese</th><td>TiTech HR</td><td>Calcola i cedolini con le regole del contratto collettivo</td><td>Cedolini in bozza</td></tr>
      <tr><th scope="row">Inizio mese dopo</th><td>Tu</td><td>Controlli i cedolini e li confermi</td><td>Cedolini definitivi e Libro Unico</td></tr>
      <tr><th scope="row">Entro il 16</th><td>Tu</td><td>Scarichi l'F24, lo controlli con il Desktop Telematico e lo invii</td><td>F24</td></tr>
      <tr><th scope="row">Entro fine mese</th><td>Tu</td><td>Scarichi l'UniEmens, lo controlli con il programma dell'INPS e lo invii</td><td>UniEmens</td></tr>
    </tbody></table></div>
</div></section>
<section class="sec sec--soft" aria-labelledby="h-cf"><div class="wrap faq">
  <div><h2 class="h-l" id="h-cf">Domande dei consulenti</h2></div>
  <div class="faq__l">{faq(CONS_FAQ)}</div>
</div></section>
{closing("Proviamolo su un tuo cliente.", "Scegli un cliente con pochi dipendenti: lo configuriamo insieme e confrontiamo i cedolini con i tuoi.")}'''
    return page("/consulenti/", "TiTech HR per i consulenti del lavoro",
                "I clienti gestiscono ferie e presenze in TiTech HR, il consulente del lavoro riceve cedolini calcolati e file LUL, F24, UniEmens e CU da controllare e inviare.",
                body, "", ld(ORG, APPLD, faq_ld(CONS_FAQ)))


# ---------------------------------------------------------------- prezzi
PRICE_FAQ = [
    ("Come contate i dipendenti?", "Ogni mese contiamo i dipendenti attivi. Se assumi o qualcuno esce, il costo si adegua il mese dopo, sempre con il minimo del piano."),
    ("Cosa comprende l'avvio da 450 €?", "Configurazione di azienda e contratto, importazione dei dipendenti dal tuo foglio Excel o dal programma che usi, e un'ora di formazione."),
    ("Posso passare da un piano all'altro?", "Sì, dal mese successivo. I dati restano gli stessi."),
    ("I prezzi sono IVA inclusa?", "No, tutti i prezzi sono IVA esclusa."),
    ("Oltre 200 dipendenti o più aziende?", "Scrivici: prepariamo un'offerta su misura per gruppi e aziende più grandi."),
]


def prezzi():
    yes = f'<span class="yes" aria-label="Incluso">{ico("check")}</span>'
    no = '<span class="no" aria-label="Non incluso">—</span>'
    groups = [("Persone", [("Anagrafica e contratti", 1, 1), ("Ferie, permessi e presenze", 1, 1), ("Festività nazionali caricate", 1, 1), ("Spazio del dipendente", 1, 1),
                           ("Note spese e anticipi", 1, 1), ("Selezione e valutazioni", 1, 1), ("Italiano, inglese e albanese", 1, 1)]),
              ("Paghe", [("Cedolino italiano calcolato", 0, 1), ("Libro Unico", 0, 1), ("F24, UniEmens e Certificazione Unica", 0, 1), ("Costo del personale per mese", 0, 1),
                         ("Profilo del contratto collettivo", 0, 1)]),
              ("Sicurezza", [("Dati nell'Unione europea", 1, 1), ("Copie di sicurezza giornaliere", 1, 1), ("Accesso a due fattori per gli amministratori", 1, 1)])]
    rows = ""
    for g, items in groups:
        rows += f'<tr class="grp"><th scope="rowgroup" colspan="3">{g}</th></tr>'
        rows += "".join(f'<tr><th scope="row">{t}</th><td>{yes if a else no}</td><td>{yes if b else no}</td></tr>' for t, a, b in items)
    body = f'''
<section class="ph"><div class="wrap">
  <p class="crumb"><a href="/">TiTech HR</a> / Prezzi</p>
  <h1 class="h-xl">Quanto costa TiTech HR</h1>
  <p class="lead">Un prezzo per dipendente attivo al mese, più un costo di avvio una volta sola. Prezzi IVA esclusa.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  {plans()}
  <div class="calc" id="calc">
    <div><label for="emp-n">Quanti dipendenti hai?</label>
      <div class="calc__in"><input type="range" id="emp-range" min="1" max="200" value="20" aria-label="Numero di dipendenti, cursore"><input type="number" id="emp-n" min="1" max="5000" value="20" inputmode="numeric"></div></div>
    <div class="calc__out" aria-live="polite">
      <div><span>Persone</span><strong class="num" id="out-a">70 €</strong><em>al mese, IVA esclusa</em></div>
      <div><span>Persone + Paghe</span><strong class="num" id="out-b">180 €</strong><em>al mese, IVA esclusa</em></div>
    </div>
  </div>
  <p class="fine">A questi importi si aggiunge l'avvio di 450 €, una volta sola.</p>
</div></section>
<section class="sec sec--soft" aria-labelledby="h-cmp"><div class="wrap">
  <div class="sh"><h2 id="h-cmp">Confronta i piani</h2></div>
  <div class="cmp-wrap"><table class="cmp"><caption class="sr-only">Funzioni incluse in ogni piano</caption>
    <thead><tr><th scope="col">Funzione</th><th scope="col">Persone</th><th scope="col">Persone + Paghe</th></tr></thead><tbody>{rows}</tbody></table></div>
</div></section>
<section class="sec" aria-labelledby="h-pf"><div class="wrap faq">
  <div><h2 class="h-l" id="h-pf">Domande sui prezzi</h2></div>
  <div class="faq__l">{faq(PRICE_FAQ)}</div>
</div></section>
{closing()}'''
    return page("/prezzi/", "Prezzi di TiTech HR",
                "Persone a 3,50 € e Persone + Paghe a 9 € per dipendente al mese, IVA esclusa, con avvio una tantum di 450 €. Calcola il costo per la tua azienda.",
                body, "prezzi", ld(ORG, APPLD, faq_ld(PRICE_FAQ)))


# ---------------------------------------------------------------- sicurezza
def sicurezza():
    body = f'''
<section class="ph"><div class="wrap">
  <p class="crumb"><a href="/">TiTech HR</a> / Sicurezza</p>
  <h1 class="h-xl">Sicurezza e privacy</h1>
  <p class="lead">Buste paga, assenze per malattia e dati personali sono informazioni delicate. Qui trovi dove stanno, chi può vederle e come le proteggiamo.</p>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap">
  <div class="sg sg--3">
    <div>{ico("pin")}<div><h3>Server nell'Unione europea</h3><p>I dati stanno in un data center a Stoccolma, su Amazon Web Services.</p></div></div>
    <div>{ico("history")}<div><h3>Copie di sicurezza giornaliere</h3><p>Backup cifrati ogni giorno, con una prova di ripristino già eseguita.</p></div></div>
    <div>{ico("lock")}<div><h3>Connessione cifrata</h3><p>Tutto il traffico passa su HTTPS.</p></div></div>
    <div>{ico("eye")}<div><h3>Accessi per ruolo</h3><p>Il dipendente vede solo i suoi dati; responsabili e amministrazione vedono quello che serve al loro lavoro. Verificato con prove di accesso da dipendente.</p></div></div>
    <div>{ico("key")}<div><h3>Accesso a due fattori</h3><p>Per gli amministratori, con un codice dall'app di autenticazione sul telefono.</p></div></div>
    <div>{ico("shield")}<div><h3>Aggiornamenti controllati</h3><p>Ogni nuova versione fa una copia del database prima di partire e torna indietro da sola se qualcosa non va.</p></div></div>
  </div>
</div></section>
<section class="sec sec--soft" aria-labelledby="h-gdpr"><div class="wrap">
  <div class="sh"><h2 id="h-gdpr">Privacy e GDPR</h2><p>Per i dati dei tuoi dipendenti TiTech Digital tratta i dati per tuo conto, come responsabile del trattamento. Firmiamo con te l'atto di nomina previsto dal GDPR.</p></div>
  <ul class="src">
    <li><strong>Informativa privacy</strong><span><a href="{WWW}/privacy-titechhr/">Leggi l'informativa di TiTech HR</a></span></li>
    <li><strong>Condizioni d'uso</strong><span><a href="{WWW}/termini-titechhr/">Leggi le condizioni d'uso</a></span></li>
    <li><strong>Chi accede ai dati</strong><span>Solo le persone della tua azienda che autorizzi. Noi accediamo solo per l'assistenza che ci chiedi.</span></li>
    <li><strong>Contatto</strong><span><a href="mailto:info@titechdigital.it">info@titechdigital.it</a></span></li>
  </ul>
</div></section>
{closing("Domande sulla sicurezza?", "Ti rispondiamo per iscritto, anche con il tuo responsabile IT o il tuo DPO.")}'''
    return page("/sicurezza/", "Sicurezza e privacy di TiTech HR",
                "Server nell'Unione europea, copie di sicurezza giornaliere cifrate, accessi per ruolo e accesso a due fattori: come TiTech HR protegge i dati dei dipendenti.",
                body, "", ld(ORG, APPLD))


def notfound():
    body = f'''<section class="ph"><div class="wrap"><h1 class="h-xl">Questa pagina non esiste.</h1>
<p class="lead">Forse il link è vecchio. Torna alla pagina iniziale di TiTech HR.</p>
<div class="hero__act"><a class="btn btn--lg" href="/">Vai alla pagina iniziale</a></div></div></section>'''
    return page("/404", "Pagina non trovata · TiTech HR", "Pagina non trovata.", body).replace('<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">', '<meta name="robots" content="noindex">')


PAGES = {"index.html": home, "funzioni/index.html": funzioni, "paghe/index.html": paghe, "consulenti/index.html": consulenti,
         "prezzi/index.html": prezzi, "sicurezza/index.html": sicurezza, "404.html": notfound}


def main():
    from i18n import translate
    from parts import PATHS

    for f in FEATURES:
        base = {"funzioni": PATHS["/funzioni/"], "paghe": PATHS["/paghe/"]}[f["section"]]
        PATHS[fpath(f)] = {"en": f'{base["en"]}{f["slug"][1]}/', "sq": f'{base["sq"]}{f["slug"][2]}/'}
        PAGES[fpath(f).strip("/") + "/index.html"] = (lambda g: lambda: feature_page(g))(f)

    def write(rel, html):
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

    urls = []
    for rel, fn in PAGES.items():
        html = fn()
        write(rel, html)
        it_path = "/" + rel[: -len("index.html")] if rel.endswith("index.html") else None
        if it_path in PATHS:
            urls.append(it_path)
            for lang in ("en", "sq"):
                lp = PATHS[it_path][lang]
                write(lp.strip("/") + "/index.html", translate(html, lang))
                urls.append(lp)
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        f.write("".join(f"  <url><loc>{SITE}{u}</loc><lastmod>2026-12-18</lastmod></url>\n" for u in urls))
        f.write("</urlset>\n")
    print("ok:", ", ".join(PAGES))


if __name__ == "__main__":
    main()
