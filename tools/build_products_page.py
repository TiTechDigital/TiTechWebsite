# -*- coding: utf-8 -*-
"""The TiTech ecosystem page: /prodotti/ (IT) and /en/products/ (EN).

Stokka WMS, TiTechERP, TiTech HR, Semaforo and TiJarvis, how they connect, which one you need and the real status of each.
Facts only from the product pages: stokka/, semaforo/, tijarvis/, erp-site/ (Stokka Connection), hr-site/.
Run: python tools/build_products_page.py   (then build_sitemap.py)"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from stokka_page import esc, section, table, prose, strip_tags  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'
DATE = '2026-12-18'
PATHS = {'it': '/prodotti/', 'en': '/en/products/'}


def products(items):
    return '<div class="eco">\n' + '\n'.join(
        '  <article class="eco__item"><p class="eco__kind">%s</p><h3 class="eco__name"><a href="%s">%s</a></h3><p class="eco__text">%s</p>'
        '<ul class="eco__list">%s</ul><p class="eco__status"><span>%s</span> %s</p><a class="m-link" href="%s"><span class="m-link__label">%s</span></a></article>'
        % (esc(k), u, esc(n), esc(t), ''.join('<li>%s</li>' % esc(x) for x in li), esc(sl), esc(st), u, esc(more))
        for k, n, u, t, li, sl, st, more in items) + '\n</div>'


IT = dict(
    lang='it', title="L'ecosistema TiTech: Stokka WMS, TiTechERP e TiTech HR",
    description="Magazzino, gestionale, personale e margini: Stokka WMS, TiTechERP, TiTech HR e Semaforo, sviluppati a Novara. Cosa fa ciascuno, come si collegano e a che punto è.",
    crumbs=('Home', 'Prodotti'), eyebrow='Prodotti',
    h1="Magazzino, gestionale e personale, sviluppati a Novara",
    lead="Software che si usano da soli o insieme: Stokka WMS per il magazzino, TiTechERP per vendite, acquisti e contabilità, TiTech HR per il personale e le buste paga, Semaforo per sapere quali ordini convengono. Li sviluppiamo noi, quindi se ti serve una modifica la facciamo noi.",
    cta1=('/contatti/?per=ecosistema', 'Parliamo della tua azienda'), cta2=('#come', 'Come si collegano'),
    items=[
        ('Magazzino', 'Stokka WMS', '/stokka/', "Il gestionale di magazzino cloud: segue la merce dal ricevimento alla spedizione, da computer e da palmare.",
         ['Scorte, ubicazioni e inventari ciclici', 'Ricevimento, stoccaggio, picking e spedizione', 'Lotti, numeri di serie e resi', 'EDI EDIFACT con clienti e partner', 'Collegamento a Claude e ChatGPT'],
         'Stato', 'disponibile, con prova dal vivo.', 'Scopri Stokka WMS'),
        ('Gestionale', 'TiTechERP', 'https://erp.titechdigital.it/', "Il gestionale per le aziende italiane: vendite, acquisti, contabilità con piano dei conti italiano e fattura elettronica.",
         ['Piano dei conti italiano', 'Fattura elettronica', 'Ordini, DDT e fatture', 'Magazzino collegato a Stokka WMS', 'Demo online'],
         'Stato', 'disponibile, con demo online.', 'Scopri TiTechERP'),
        ('Personale', 'TiTech HR', 'https://hr.titechdigital.it/', "Ferie, presenze, dipendenti e cedolini italiani, con i file per il consulente del lavoro.",
         ['Ferie, permessi, timbrature e turni', 'Cedolino italiano 2026', 'Libro Unico, F24, UniEmens e CU', 'Spazio del dipendente dal telefono', 'Italiano, inglese e albanese'],
         'Stato', 'aperto ai primi clienti; le paghe sono in prova con il consulente del lavoro.', 'Scopri TiTech HR'),
        ('Margini', 'Semaforo', '/semaforo/', "Dice quanto resta davvero di ogni ordine, dopo lavoro, corriere, resi e attesa dei soldi.",
         ['Luce verde, gialla o rossa su preventivi e ordini', 'Quanta merce o quanto trasporto serve per non perdere', 'Clienti e ordini che costano più di quanto rendono', 'Analisi da un file Excel, con qualsiasi gestionale'],
         'Stato', 'aperto ai primi clienti; la luce sugli ordini è dentro TiTechERP.', 'Scopri Semaforo'),
        ('Assistente vocale', 'TiJarvis', '/tijarvis/', "Tu parli e lui usa il computer: apre programmi, risponde alle mail, prende appunti e crea siti. È gratuito e non dipende dagli altri prodotti.",
         ['Mouse, tastiera e schermo, a voce', 'Mail lette e scritte, con il tuo sì prima di inviare', 'Appunti delle riunioni con decisioni e cose da fare', 'Il tuo computer dal telefono', 'Italiano, inglese e albanese'],
         'Stato', 'gratis per Windows e Arch Linux; serve un tuo abbonamento a Claude o ChatGPT.', 'Scopri TiJarvis'),
    ],
    how_title='Come si collegano', how_lead="Ognuno fa il suo mestiere; i dati passano da soli, senza ricopiarli.",
    how_cap='Cosa passa tra i prodotti', how_head=['Da', 'A', 'Cosa passa'],
    how_rows=[('TiTechERP', 'Stokka WMS', "Articoli scelti e ordini di vendita confermati, da preparare e spedire."),
              ('Stokka WMS', 'TiTechERP', "Giacenze ogni 15 minuti (disponibile e prenotato) e spedizioni, da cui il gestionale prepara la bozza del documento di trasporto."),
              ('TiTech HR', 'TiTechERP', "Stessa piattaforma: i due si possono usare insieme; i dettagli si valutano caso per caso."),
              ('TiTechERP', 'Semaforo', "Preventivi, ordini e consegne con i costi della merce; Semaforo risponde con il colore e il consiglio."),
              ('Stokka WMS', 'Claude e ChatGPT', "Giacenze e movimenti in lettura, e le operazioni che il tuo ruolo consente, con conferma."),
              ('Stokka WMS', 'Clienti e partner', "Ordini, avvisi di spedizione, fatture e conferme in EDI, via AS2, SFTP o API.")],
    how_more="Il collegamento tra gestionale e magazzino è spiegato in <a href=\"https://erp.titechdigital.it/stokka-connection/\">Stokka Connection</a>; il collegamento con l'AI in <a href=\"/stokka/stokka-per-claude-e-chatgpt/\">Stokka per Claude e ChatGPT</a>.",
    which_title='Da dove partire', which_lead="Non serve prenderli tutti: parti dal problema che ti costa di più.",
    which_cap='Quale prodotto per quale problema', which_head=['Se oggi', 'Parti da'],
    which_rows=[("Le giacenze non tornano, si sbagliano i prelievi, l'inventario ferma il magazzino", 'Stokka WMS'),
                ("Ordini, fatture e contabilità sono su programmi diversi o su fogli Excel", 'TiTechERP'),
                ("Le ferie si chiedono su WhatsApp e il consulente ricopia presenze e buste paga", 'TiTech HR'),
                ("Il magazzino deve parlare con il gestionale, senza ricopiare ordini e DDT", 'TiTechERP con Stokka WMS'),
                ("Spedisci tanti ordini piccoli e a fine mese resta poco", 'Semaforo, anche solo con un Excel'),
                ("Vuoi usare il computer a voce, mail e appunti compresi", 'TiJarvis, che è gratuito'),
                ("Vuoi un solo fornitore per magazzino, gestionale e personale", "Tutti, un passo alla volta")],
    why_title='Perché un solo ecosistema',
    why=["<p><strong>Un solo fornitore che sviluppa.</strong> Non rivendiamo software di altri: se un cliente o un partner chiede un campo in più, lo aggiungiamo noi.</p>",
         "<p><strong>Dati in Europa.</strong> I server sono nell'Unione europea, con copie di sicurezza giornaliere cifrate.</p>",
         "<p><strong>Un passo alla volta.</strong> Si parte da un prodotto e si aggiungono gli altri quando servono, senza rifare il lavoro già fatto.</p>"],
    faq=[("Devo comprare tutti i prodotti?", "No. Parti da quello che ti serve e aggiungi gli altri quando vuoi. Solo la luce di Semaforo sugli ordini ha bisogno di TiTechERP; la sua analisi da Excel no."),
         ("Stokka WMS funziona con un gestionale diverso da TiTechERP?", "Sì: si collega ad altri gestionali con EDI o API. Con TiTechERP il collegamento è già pronto."),
         ("Dove sono i dati?", "Su server nell'Unione europea, con copie di sicurezza giornaliere cifrate. Ogni utente vede solo quello che il suo ruolo consente."),
         ("Come si chiede una demo?", "Dal <a href=\"/contatti/?per=ecosistema&amp;cosa=demo\">modulo dei contatti</a>: scegli il prodotto, e ti mostriamo il software sui tuoi casi.")],
    faq_title='Domande frequenti',
    end_title='Parliamo della tua azienda', end_text="Dicci cosa fate, quante persone siete e cosa usate oggi per magazzino, gestionale e personale. Ti rispondiamo con una proposta da dove partire.",
    end_cta=('/contatti/?per=ecosistema', 'Scrivi a TiTech'),
)

EN = dict(
    lang='en', title='The TiTech ecosystem: Stokka WMS, TiTechERP and TiTech HR',
    description='Warehouse, ERP, people and margins: Stokka WMS, TiTechERP, TiTech HR and Semaforo, built in Novara, Italy. What each does, how they connect and its real status.',
    crumbs=('Home', 'Products'), eyebrow='Products',
    h1='Warehouse, ERP and people, built in Novara',
    lead="Software you can use on its own or together: Stokka WMS for the warehouse, TiTechERP for sales, purchasing and accounting, TiTech HR for people and payroll, Semaforo to know which orders pay. We build them ourselves, so if you need a change, we make it.",
    cta1=('/en/contact/?per=ecosistema', "Let's talk about your company"), cta2=('#how', 'How they connect'),
    items=[
        ('Warehouse', 'Stokka WMS', '/en/stokka/', 'The cloud warehouse management system: it follows goods from receiving to shipping, on desktop and handheld.',
         ['Stock, locations and cycle counts', 'Receiving, put-away, picking and shipping', 'Lots, serial numbers and returns', 'EDIFACT EDI with customers and partners', 'Connection to Claude and ChatGPT'],
         'Status', 'available, with a live trial.', 'Discover Stokka WMS'),
        ('ERP', 'TiTechERP', 'https://erp.titechdigital.it/en/', 'The ERP for companies in Italy: sales, purchasing and accounting with the Italian chart of accounts and e-invoicing.',
         ['Italian chart of accounts', 'Italian e-invoicing', 'Orders, delivery notes and invoices', 'Warehouse linked to Stokka WMS', 'Online demo'],
         'Status', 'available, with an online demo.', 'Discover TiTechERP'),
        ('People', 'TiTech HR', 'https://hr.titechdigital.it/en/', 'Time off, attendance, employees and Italian payslips, with the files for the payroll consultant.',
         ['Time off, clock-ins and shifts', '2026 Italian payslip', 'Libro Unico, F24, UniEmens and CU', 'Employee space on the phone', 'Italian, English and Albanian'],
         'Status', 'open to the first clients; payroll is being tested with the payroll consultant.', 'Discover TiTech HR'),
        ('Margins', 'Semaforo', '/en/semaforo/', 'It tells you what is really left of every order after labour, courier, returns and waiting to be paid.',
         ['Green, yellow or red light on quotations and orders', 'How much more to sell, or charge for delivery, to stop losing', 'Customers and orders that cost more than they earn', 'Analysis from an Excel file, with any ERP'],
         'Status', 'open to the first clients; the light on orders is inside TiTechERP.', 'Discover Semaforo'),
        ('Voice assistant', 'TiJarvis', '/en/tijarvis/', 'You talk and he runs the computer: he opens programs, answers mails, takes notes and builds websites. He is free and does not depend on the other products.',
         ['Mouse, keyboard and screen, by voice', 'Mails read and written, with your yes before sending', 'Meeting notes with decisions and things to do', 'Your computer on your phone', 'English, Italian and Albanian'],
         'Status', 'free for Windows and Arch Linux; you need your own Claude or ChatGPT plan.', 'Discover TiJarvis'),
    ],
    how_title='How they connect', how_lead='Each one does its own job; data moves by itself, with no re-typing.',
    how_cap='What moves between the products', how_head=['From', 'To', 'What moves'],
    how_rows=[('TiTechERP', 'Stokka WMS', 'Selected items and confirmed sales orders, to pick and ship.'),
              ('Stokka WMS', 'TiTechERP', 'Stock every 15 minutes (available and reserved) and shipments, from which the ERP drafts the delivery note.'),
              ('TiTech HR', 'TiTechERP', 'Same platform: the two can be used together; details are assessed case by case.'),
              ('TiTechERP', 'Semaforo', 'Quotations, orders and deliveries with the cost of the goods; Semaforo answers with the colour and the advice.'),
              ('Stokka WMS', 'Claude and ChatGPT', 'Stock and movements to read, and the operations your role allows, with confirmation.'),
              ('Stokka WMS', 'Customers and partners', 'Orders, despatch advice, invoices and confirmations over EDI, via AS2, SFTP or API.')],
    how_more="The ERP and warehouse link is explained in <a href=\"https://erp.titechdigital.it/en/stokka-connection/\">Stokka Connection</a>; the AI link in <a href=\"/en/stokka/claude-and-chatgpt/\">Stokka for Claude and ChatGPT</a>.",
    which_title='Where to start', which_lead="You don't need them all: start from the problem that costs you most.",
    which_cap='Which product for which problem', which_head=['If today', 'Start with'],
    which_rows=[("Stock doesn't add up, picks go wrong, the stock count stops the warehouse", 'Stokka WMS'),
                ('Orders, invoices and accounts live in different programs or in Excel', 'TiTechERP'),
                ('Time off is requested on WhatsApp and the consultant re-types attendance and payslips', 'TiTech HR'),
                ('The warehouse must talk to the ERP, without re-typing orders and delivery notes', 'TiTechERP with Stokka WMS'),
                ('You ship many small orders and little is left at the end of the month', 'Semaforo, even with just an Excel file'),
                ('You want to use the computer by voice, mails and notes included', 'TiJarvis, which is free'),
                ('You want one supplier for warehouse, ERP and people', 'All of them, one step at a time')],
    why_title='Why one ecosystem',
    why=["<p><strong>One supplier who builds.</strong> We don't resell other people's software: if a customer or partner asks for an extra field, we add it ourselves.</p>",
         "<p><strong>Data in Europe.</strong> Servers are in the European Union, with daily encrypted backups.</p>",
         "<p><strong>One step at a time.</strong> Start with one product and add the others when you need them, without redoing the work.</p>"],
    faq=[('Do I need to buy all the products?', 'No. Start with the one you need and add the others when you want. Only the Semaforo light on orders needs TiTechERP; its analysis from Excel does not.'),
         ('Does Stokka WMS work with an ERP other than TiTechERP?', 'Yes: it connects to other ERPs via EDI or API. With TiTechERP the connection is ready.'),
         ('Where is the data?', 'On servers in the European Union, with daily encrypted backups. Each user sees only what their role allows.'),
         ('How do I ask for a demo?', 'Through the <a href="/en/contact/?per=ecosistema&amp;cosa=demo">contact form</a>: pick the product and we show you the software on your own cases.')],
    faq_title='Frequently asked questions',
    end_title="Let's talk about your company", end_text='Tell us what you do, how many people you are and what you use today for warehouse, ERP and people. We reply with a proposal on where to start.',
    end_cta=('/en/contact/?per=ecosistema', 'Write to TiTech'),
)

CSS = """<style>
.eco{display:grid;gap:16px}
@media (min-width:980px){.eco{grid-template-columns:repeat(2,minmax(0,1fr))}.eco__item:last-child:nth-child(odd){grid-column:1/-1}}
.eco__item{display:flex;flex-direction:column;gap:10px;padding:26px;border:1px solid color-mix(in srgb,currentColor 14%,transparent);border-radius:14px}
.eco__kind{margin:0;font-size:13px;font-weight:600;color:#8fb0ff}
.eco__name{margin:0;font-family:var(--font-1);font-size:26px;letter-spacing:-.02em}
.eco__name a{color:inherit;text-decoration:none}
.eco__text{margin:0;color:color-mix(in srgb,currentColor 78%,transparent)}
.eco__list{margin:6px 0 0;padding:0 0 0 18px;display:grid;gap:4px}
.eco__status{margin:auto 0 0;padding-top:14px;border-top:1px solid color-mix(in srgb,currentColor 12%,transparent);font-size:14px;color:color-mix(in srgb,currentColor 78%,transparent)}
.eco__status span{font-weight:600;color:currentColor}
.eco-why{display:grid;gap:18px}
@media (min-width:900px){.eco-why{grid-template-columns:repeat(3,minmax(0,1fr))}}
</style>
"""


def build(p):
    lang = p['lang']
    shell_f = os.path.join(ROOT, 'stokka', 'index.html') if lang == 'it' else os.path.join(ROOT, 'en', 'stokka', 'index.html')
    src = open(shell_f, encoding='utf-8').read()
    head = src[:src.index('<script type="application/ld+json">')] if '<script type="application/ld+json">' in src else src[:src.index('</head>')]
    nav = src[src.index('<body>'):src.index('<main id="main">')]
    foot = src[src.index('<footer id="footer"'):]
    url = SITE + PATHS[lang]
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(p['title']), head, flags=re.S)
    for k, v in (('name="description"', p['description']), ('property="og:title"', p['title']), ('property="og:description"', p['description'])):
        head = re.sub(r'(<meta %s content=")[^"]*(")' % k, lambda m: m.group(1) + esc(v) + m.group(2), head, count=1)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*"[^>]*>', '', head)
    head = head.replace('<link rel="icon" href="/favicon.ico"', '<link rel="alternate" hreflang="it-IT" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n<link rel="icon" href="/favicon.ico"'
                        % (SITE + PATHS['it'], SITE + PATHS['en'], SITE + PATHS['it']), 1)
    graph = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'TiTech Digital', 'url': SITE + '/'},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': p['title'], 'description': p['description'], 'inLanguage': 'it-IT' if lang == 'it' else 'en',
         'datePublished': DATE, 'dateModified': '2026-12-25', 'publisher': {'@id': SITE + '/#organization'}},
        {'@type': 'ItemList', 'name': p['h1'], 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': it[1], 'url': it[2] if it[2].startswith('http') else SITE + it[2]} for i, it in enumerate(p['items'])]},
        {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in p['faq']]},
    ]}
    ld = '<script type="application/ld+json">\n' + json.dumps(graph, ensure_ascii=False, indent=2) + '\n</script>\n' + CSS + '</head>\n'
    how_id = 'come' if lang == 'it' else 'how'
    body = '\n\n'.join([
        section('prodotti' if lang == 'it' else 'products', 'Cosa facciamo' if lang == 'it' else 'What we make', products(p['items'])),
        section(how_id, p['how_title'], table(p['how_cap'], p['how_head'], p['how_rows']), prose(p['how_more']), lead=p['how_lead']),
        section('partire' if lang == 'it' else 'start', p['which_title'], table(p['which_cap'], p['which_head'], p['which_rows']), lead=p['which_lead']),
        section('perche' if lang == 'it' else 'why', p['why_title'], '<div class="eco-why prose">%s</div>' % ''.join(p['why'])),
        section('faq', p['faq_title'], '<div class="faq">\n' + '\n'.join(
            '  <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a)
            for q, a in p['faq']) + '\n</div>'),
    ])
    home = '/' if lang == 'it' else '/en/'
    main = '''<main id="main">
  <div class="shell page stokka-page">
    <nav aria-label="%(crumbs_label)s"><ol class="crumbs"><li><a href="%(home)s">%(c1)s</a></li><li aria-current="page">%(c2)s</li></ol></nav>

    <div class="head">
      <p class="m-eyebrow">%(eyebrow)s</p>
      <h1 class="m-text-3 head__title">%(h1)s<span class="m-dot" aria-hidden="true"></span></h1>
      <p class="m-text-5 head__lead">%(lead)s</p>
      <div class="head__actions">
        <a class="m-btn" href="%(a1)s"><span>%(t1)s</span></a>
        <a class="m-link" href="%(a2)s"><span class="m-link__label">%(t2)s</span></a>
      </div>
    </div>

%(body)s

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">%(end_title)s<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">%(end_text)s</p>
        <div class="cta__actions"><a class="m-btn-2" href="%(ea)s"><span>%(et)s</span></a></div>
      </div>
    </section>
  </div>
</main>
''' % dict(crumbs_label='Percorso' if lang == 'it' else 'Breadcrumb', home=home, c1=p['crumbs'][0], c2=esc(p['crumbs'][1]), eyebrow=esc(p['eyebrow']), h1=esc(p['h1']),
           lead=esc(p['lead']), a1=p['cta1'][0], t1=esc(p['cta1'][1]), a2=p['cta2'][0], t2=esc(p['cta2'][1]), body=body,
           end_title=esc(p['end_title']), end_text=esc(p['end_text']), ea=p['end_cta'][0], et=esc(p['end_cta'][1]))
    other = PATHS['en'] if lang == 'it' else PATHS['it']
    nav = re.sub(r'(class="nav__lang" href=")[^"]*(")', r'\g<1>%s\2' % other, nav)
    nav = re.sub(r'(class="menu__lang" href=")[^"]*(")', r'\g<1>%s\2' % other, nav)
    out = os.path.join(ROOT, PATHS[lang].strip('/'))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + ld + nav + main + foot)
    print('wrote', PATHS[lang])


if __name__ == '__main__':
    build(IT)
    build(EN)
