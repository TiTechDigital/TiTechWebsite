"""Builds /stokka/wms-novara/, the local landing page of Stokka WMS (Italian only).

Reuses header, footer and head of /stokka/. Says only what is true and checkable:
Stokka is developed by TiTech Digital in Novara and TiTech does not resell third-party
software. No superlatives about competitors, no clients, no prices.

Run: python tools/build_wms_novara_page.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'
URL = SITE + '/stokka/wms-novara/'
DATE = '2026-12-09'
TITLE = 'WMS a Novara: software di magazzino sviluppato a Novara | Stokka'
DESC = ("Stokka è il WMS sviluppato a Novara da TiTech Digital: non rivendiamo software di altri. "
        "Ricevimento, ubicazioni, picking, spedizioni e tracciabilità, con assistenza diretta.")
H1 = 'WMS a Novara'
LEAD = ("Stokka è il software di magazzino che sviluppiamo noi, a Novara. Non siamo rivenditori: chi risponde al telefono "
        "è la squadra che scrive il codice. Pensato per aziende della zona industriale di Novara che vogliono sapere cosa c'è in magazzino e dove.")

src = open(os.path.join(ROOT, 'stokka', 'index.html'), encoding='utf-8').read()
head_raw = src[:src.index('</head>')]
nav = src[src.index('<body>'):src.index('<main id="main">')]
nav = nav.replace('href="/en/stokka/"', 'href="/en/stokka/"')  # language switch stays on the Stokka twin
footer = src[src.index('<footer id="footer"'):]


def esc(t):
    return html.escape(t, quote=True)


def strip_tags(t):
    return re.sub(r'<[^>]+>', '', t)


head = head_raw
head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(TITLE), head)
head = re.sub(r'(<meta name="description" content=")[^"]*(")', r'\g<1>%s\g<2>' % esc(DESC), head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', r'\g<1>%s\g<2>' % esc(TITLE), head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', r'\g<1>%s\g<2>' % esc(DESC), head)
head = head.replace('https://www.titechdigital.it/stokka/"', URL + '"')
head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*"[^>]*>', '', head)
head = head.replace('<link rel="icon" href="/favicon.ico"', '<link rel="alternate" hreflang="it-IT" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n<link rel="icon" href="/favicon.ico"' % (URL, URL), 1)

FAQ = [
    ("Stokka è un prodotto di TiTech Digital o lo rivendete?",
     "È un prodotto nostro: lo sviluppiamo e lo manteniamo noi, a Novara. Non rivendiamo software di terzi."),
    ("Dove si trova la vostra sede?",
     "A Novara. Lavoriamo con aziende di tutta Italia a distanza e, per chi è in zona, possiamo incontrarci in magazzino."),
    ("Per che tipo di aziende è adatto?",
     "Distributori, aziende manifatturiere con magazzino materie prime e prodotto finito, operatori logistici e conto terzi, e-commerce con magazzino proprio."),
    ("Funziona con il mio gestionale?",
     "Stokka ha API e webhook e si collega al gestionale con scambio di eventi o di file. Si valuta in base al sistema che usi. Il nostro gestionale TiTechERP è già collegato."),
    ("Funziona se la rete in magazzino è debole?",
     "Sì. Il palmare conserva le operazioni e le invia quando la rete torna, senza perdere o duplicare movimenti."),
    ("Come si prova?",
     "Con una prova guidata sui tuoi articoli e sulle tue ubicazioni, su un flusso alla volta. Non usiamo dati di esempio."),
    ("Quanto costa?",
     "Dipende da sedi, utenti e integrazioni. Non pubblichiamo cifre generiche: dopo una prima conversazione ti diamo una proposta scritta."),
]

FEATURES = [
    ("Scorte e ubicazioni", "Giacenze per sede e ubicazione, zone e scaffali, trasferimenti, rettifiche e inventario ciclico."),
    ("Ricevimento e stoccaggio", "Arrivi attesi, differenze registrate subito e merce assegnata all'ubicazione giusta."),
    ("Picking, imballaggio e spedizione", "Prelievo con scansione di ubicazione e articolo, controllo del collo, etichette e documenti di trasporto."),
    ("Lotti, seriali e resi", "Tracciabilità dal ricevimento all'ordine spedito, resi con quarantena e rimessa a stock."),
    ("Palmare anche senza rete", "Le operazioni restano sul dispositivo e si sincronizzano al ritorno del collegamento."),
    ("Più sedi e più aziende", "Un solo accesso per più aziende e magazzini, trasferimenti tra siti e viste di rete."),
    ("Tracking per il destinatario", "Una pagina pubblica per seguire la spedizione, senza accedere al sistema."),
    ("API, webhook e documenti", "Integrazione con il gestionale e editor per etichette e documenti, con stampa su stampanti termiche."),
]

AUDIENCE = [
    ("Distributori e grossisti", "Molti articoli, ordini frequenti, orari di chiusura stretti: servono ubicazioni chiare e picking guidato."),
    ("Aziende manifatturiere", "Materie prime, semilavorati e prodotto finito con lotti e scadenze. Vedi la guida per <a href=\"/blog/gestionale-magazzino-aziende-manifatturiere-novarese/\">le aziende che producono</a>."),
    ("Operatori logistici e conto terzi", "Più clienti nello stesso magazzino, tracking e documenti per cliente. Vedi <a href=\"/blog/wms-operatori-logistici-conto-terzi-novara/\">WMS per il conto terzi</a>."),
    ("E-commerce con magazzino proprio", "Ordini da più canali, spedizioni giornaliere e resi. Parti da <a href=\"/blog/da-excel-a-wms-quando-passare/\">Excel e vedi quando passare a un WMS</a>."),
]

STEPS = [
    ("Conversazione e flussi", "Capiamo cosa entra, cosa esce e dove si perde tempo. Se serve, veniamo in magazzino."),
    ("Prova sui tuoi dati", "Carichiamo articoli e ubicazioni reali e proviamo un flusso con i tuoi operatori."),
    ("Avvio per gradi", "Si parte da ricevimento e stoccaggio, poi picking e spedizioni, senza fermare l'attività."),
    ("Assistenza diretta", "Un unico referente, la squadra che scrive il codice. Le richieste di modifica arrivano a chi può farle."),
]

GUIDES = [
    ('/blog/logistica-novara-magazzino-area-industriale/', "Logistica a Novara: come organizzare il magazzino", "Flussi, ubicazioni e tempi per le aziende dell'area industriale."),
    ('/blog/software-magazzino-novara-sviluppatore-o-rivenditore/', "Software di magazzino: sviluppatore o rivenditore?", "Le domande da fare a qualsiasi fornitore."),
    ('/blog/wms-operatori-logistici-conto-terzi-novara/', "WMS per operatori logistici e conto terzi", "Più clienti, tracking e documenti per cliente."),
    ('/blog/gestionale-magazzino-aziende-manifatturiere-novarese/', "Gestionale di magazzino per chi produce", "Materie prime, semilavorati e prodotto finito."),
    ('/blog/da-excel-a-wms-quando-passare/', "Da Excel a un WMS", "I segnali, i costi nascosti e il passaggio per gradi."),
    ('/blog/wms-magazzino-cose-come-scegliere/', "WMS di magazzino: cos'è e come scegliere", "Quando serve e come provarlo."),
]

graph = [
    {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'TiTech Digital', 'url': SITE + '/',
     'logo': SITE + '/assets/img/logo-512x512.png', 'email': 'info@titechdigital.it', 'telephone': '+39 350 9205365',
     'address': {'@type': 'PostalAddress', 'addressLocality': 'Novara', 'addressCountry': 'IT'}},
    {'@type': 'BreadcrumbList', '@id': URL + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Stokka WMS', 'item': SITE + '/stokka/'},
        {'@type': 'ListItem', 'position': 3, 'name': H1, 'item': URL}]},
    {'@type': 'SoftwareApplication', '@id': URL + '#software', 'name': 'Stokka WMS', 'applicationCategory': 'BusinessApplication',
     'operatingSystem': 'Web', 'description': DESC, 'url': SITE + '/stokka/',
     'author': {'@id': SITE + '/#organization'}, 'publisher': {'@id': SITE + '/#organization'}},
    {'@type': 'WebPage', '@id': URL + '#webpage', 'url': URL, 'name': TITLE, 'inLanguage': 'it-IT',
     'description': DESC, 'datePublished': DATE, 'dateModified': DATE,
     'breadcrumb': {'@id': URL + '#breadcrumb'}, 'about': {'@id': URL + '#software'},
     'isPartOf': {'@id': SITE + '/#organization'}},
    {'@type': 'FAQPage', '@id': URL + '#faq', 'isPartOf': {'@id': URL + '#webpage'}, 'inLanguage': 'it-IT',
     'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in FAQ]},
]
ld = '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2) + '\n</script>\n</head>\n'

tiles = lambda items: '\n'.join('        <article class="tile"><h3>%s</h3><p>%s</p></article>' % (esc(t), d if '<a' in d else esc(d)) for t, d in items)
steps = '\n'.join('        <div class="step">\n          <h3 class="m-text-7">%s</h3>\n          <p class="m-text">%s</p>\n        </div>' % (esc(t), esc(d)) for t, d in STEPS)
faq = '\n'.join('        <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a) for q, a in FAQ)
cards = '\n'.join('        <article class="card card--link"><h3 class="card__title"><a href="%s">%s</a></h3><p class="card__text">%s</p></article>' % (u, esc(t), esc(d)) for u, t, d in GUIDES)

main = '''<main id="main">
  <div class="shell page stokka-page">
    <nav aria-label="Percorso"><ol class="crumbs"><li><a href="/">Home</a></li><li><a href="/stokka/">Stokka WMS</a></li><li aria-current="page">%(h1)s</li></ol></nav>

    <div class="head stokka-hero">
      <div class="stokka-hero__copy">
        <p class="m-eyebrow">Software di magazzino · Novara</p>
        <h1 class="m-text-3 head__title">%(h1)s<span class="m-dot" aria-hidden="true"></span></h1>
        <p class="m-text-5 head__lead">%(lead)s</p>
        <div class="head__actions">
          <a class="m-btn" href="/contatti/"><span>Parliamo del tuo magazzino</span></a>
          <a class="m-link" href="/stokka/"><span class="m-link__label">Tutte le funzioni di Stokka</span></a>
        </div>
      </div>
      <div class="stokka-mark"><img src="/assets/img/stokka/icon.svg" width="136" height="136" alt=""></div>
    </div>

    <section class="sect" aria-labelledby="locale-title">
      <div class="sect__top"><h2 class="m-text-4" id="locale-title">Perché un WMS sviluppato a Novara</h2></div>
      <div class="tiles">
        <article class="tile"><h3>Lo sviluppiamo noi</h3><p>Stokka nasce in TiTech Digital, a Novara. Non rivendiamo software di terzi: se serve una funzione, la scriviamo noi.</p></article>
        <article class="tile"><h3>Un solo interlocutore</h3><p>Chi ti risponde conosce il prodotto dall'interno. Nessuna catena di rivenditori e produttori da attraversare.</p></article>
        <article class="tile"><h3>Vicini al tuo magazzino</h3><p>Se sei a Novara o nelle vicinanze possiamo guardare i flussi sul posto, formare gli operatori e mettere a punto palmari e stampanti. Lavoriamo anche a distanza.</p></article>
      </div>
      <p class="m-text">Leggi <a href="/blog/come-nasce-stokka-wms/">come nasce Stokka</a> e come valutare un fornitore nella guida <a href="/blog/software-magazzino-novara-sviluppatore-o-rivenditore/">sviluppatore o rivenditore</a>.</p>
    </section>

    <section class="sect" aria-labelledby="funzioni-title">
      <div class="sect__top"><h2 class="m-text-4" id="funzioni-title">Cosa fa Stokka</h2></div>
      <div class="tiles">
%(features)s
      </div>
    </section>

    <section class="sect" aria-labelledby="per-chi-title">
      <div class="sect__top"><h2 class="m-text-4" id="per-chi-title">Per quali aziende</h2></div>
      <div class="tiles">
%(audience)s
      </div>
    </section>

    <section class="sect" aria-labelledby="come-title">
      <div class="sect__top"><h2 class="m-text-4" id="come-title">Come iniziamo</h2></div>
      <div class="steps">
%(steps)s
      </div>
    </section>

    <section class="sect" id="faq" aria-labelledby="faq-title">
      <div class="sect__top"><h2 class="m-text-4" id="faq-title">Domande frequenti</h2></div>
      <div class="faq">
%(faq)s
      </div>
    </section>

    <section class="sect" aria-labelledby="guide-title">
      <div class="sect__top"><h2 class="m-text-4" id="guide-title">Guide per chi gestisce un magazzino</h2></div>
      <div class="cards">
%(cards)s
      </div>
    </section>

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">Mostraci il tuo magazzino<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">Dicci quanti articoli e ubicazioni hai e che gestionale usi. Ti rispondiamo con una prima valutazione, senza impegno.</p>
        <div class="cta__actions">
          <a class="m-btn-2" href="/contatti/"><span>Scrivi a TiTech</span></a>
          <a class="m-link" href="/stokka/" style="color:inherit"><span class="m-link__label">Scopri Stokka</span></a>
        </div>
      </div>
    </section>
  </div>
</main>
''' % {'h1': esc(H1), 'lead': esc(LEAD), 'features': tiles(FEATURES), 'audience': tiles(AUDIENCE), 'steps': steps, 'faq': faq, 'cards': cards}

out = os.path.join(ROOT, 'stokka', 'wms-novara')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(head + ld + nav + main + footer)
print('wrote stokka/wms-novara/index.html')
