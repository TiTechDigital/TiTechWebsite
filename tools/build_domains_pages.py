# -*- coding: utf-8 -*-
"""Builds the domains service pages: /domini/ (Italian) and /en/domains/ (English).

Same shell, styles and components as the other service pages (the SEO page of each language is
the template for head, header and footer). The text promises no price and no registrar partnership:
domains are registered in the client's name, the cost is written in the proposal.
Also adds the tile to both service hubs and the two URLs to sitemap.xml.

Run: python tools/build_domains_pages.py
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'
DATE = '2026-11-30'
PATH = {'it': '/domini/', 'en': '/en/domains/'}
SHELL = {'it': 'servizi/seo/index.html', 'en': 'en/services/seo/index.html'}
SHELL_PATH = {'it': '/servizi/seo/', 'en': '/en/services/seo/'}
MONTH = {'it': 'novembre', 'en': 'November'}

ARROW = '<svg class="m-link__arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M2 8h11M9 3.5 13.5 8 9 12.5"/></svg>'

C = {
    'it': dict(
        title='TiTech Domains: registrazione domini, in preparazione',
        description="TiTech Domains è un nuovo servizio per registrare e gestire domini, con un occhio al .al e guide in più lingue. È in preparazione: la lista d'attesa è aperta.",
        og_description="TiTech Domains: registrazione e gestione domini, con focus .al. In preparazione, lista d'attesa aperta, nessun prezzo ancora.",
        crumbs='Percorso', home='/', services='/servizi/', services_label='Servizi', crumb='TiTech Domains', eyebrow='Domini · In preparazione',
        h1='TiTech Domains',
        lead="Stiamo costruendo un posto semplice dove comprare e gestire domini, con un occhio al .al e guide in italiano, inglese e albanese. Il servizio non è ancora aperto: qui vedi cosa stiamo preparando e come lasciarci un contatto.",
        cta1=('/contatti/', 'Scrivici'), cta2=('/servizi/', 'Tutti i servizi'),
        byline='Aggiornato il 30 novembre 2026', role='CEO, TiTech Digital', author='/chi-siamo/#enea-muja',
        take_title='In breve', take=[("Ancora non vendiamo.", "Non accettiamo ordini e non mostriamo prezzi finché le condizioni con i fornitori non sono confermate."),
                                      ("Focus sul .al.", "La registrazione passa da un registrar albanese accreditato; i tempi dipendono da lui."),
                                      ("Il dominio resta tuo.", "Il titolare registrato del dominio sei tu, non noi.")],
        toc_label='In questa pagina',
        what_title='Cosa stiamo preparando', what_lead="Cinque cose che vogliamo fare bene.",
        checks=[('Acquisto guidato per il .al', "Passi e dati richiesti spiegati in italiano, inglese e albanese, anche per titolari fuori dall'Albania."),
                ('Protezione dalle scadenze', "Promemoria chiari prima della scadenza, così il dominio non si perde per distrazione."),
                ('DNS sicuro', "Le modifiche al DNS vengono conservate e si possono annullare."),
                ('Controllo email', "Una verifica semplice di SPF, DKIM e DMARC, perché le tue email non finiscano nello spam."),
                ('Per agenzie e sviluppatori', "Un'API e, più avanti, strumenti per gestire molti domini insieme.")],
        facts_title='Cosa sappiamo e cosa no', facts_lead="Non promettiamo cose che non abbiamo confermato.",
        facts=["Il servizio è in preparazione: non ci sono ancora prezzi né ordini.",
               "La registrazione di un dominio .al passa da un registrar accreditato da AKEP; non promettiamo registrazioni istantanee.",
               "Le nuove regole AKEP per il .al entrano in vigore il 1° luglio 2027; le seguiamo e le riporteremo qui.",
               "I prezzi saranno pubblicati solo dopo aver ricevuto per iscritto quelli dei fornitori."],
        list_title='Lascia un contatto', list_lead='Scrivici, senza impegno.',
        list_text='Se vuoi essere avvisato quando il servizio apre, o hai un\'esigenza concreta (un dominio .al per la tua attività, molti domini per i tuoi clienti), scrivici dalla pagina <a href="/contatti/">contatti</a> e indica "TiTech Domains" nel messaggio.',
        faq_title='Domande frequenti',
        faq=[("Posso registrare un dominio adesso?", "Non tramite TiTech Domains: il servizio non è ancora aperto. Scrivici se vuoi essere avvisato all'apertura."),
             ("Quanto costa un dominio?", "I prezzi non sono pubblicati. Li comunicheremo quando avremo confermato le condizioni con i fornitori."),
             ("Chi è il titolare del dominio?", "Tu. Secondo le regole di registrazione il cliente è il titolare, non l'intermediario."),
             ("Quanto ci vuole per registrare un .al?", "Dipende dal registrar albanese accreditato; con i rivenditori può richiedere da uno a più giorni. Non promettiamo registrazioni istantanee.")],
        rel_title='Continua a leggere',
        related=[('/contatti/', 'Contatti', "Scrivici."), ('/servizi/', 'Servizi', "Cosa facciamo."), ('/servizi/siti-web/', 'Siti web', "Il dominio si sceglie insieme al sito.")],
        cta_title='Vuoi essere avvisato?', cta_text='Scrivici e indica "TiTech Domains". Ti rispondiamo quando il servizio apre.',
        cta_links=[('/contatti/', 'Scrivi a TiTech'), ('/servizi/siti-web/', 'Vedi siti web')],
        lang='it-IT'),
    'en': dict(
        title='TiTech Domains: domain registration, in preparation',
        description="TiTech Domains is a new service for registering and managing domains, with a focus on .al and guides in several languages. It is in preparation: the waiting list is open.",
        og_description="TiTech Domains: domain registration and management, focused on .al. In preparation, waiting list open, no prices yet.",
        crumbs='Breadcrumb', home='/en/', services='/en/services/', services_label='Services', crumb='TiTech Domains', eyebrow='Domains · In preparation',
        h1='TiTech Domains',
        lead="We are building a simple place to buy and manage domains, with a focus on .al and guides in Italian, English and Albanian. The service is not open yet: here you can see what we are preparing and how to leave us your contact.",
        cta1=('/en/contact/', 'Write to us'), cta2=('/en/services/', 'All services'),
        byline='Updated 30 November 2026', role='CEO, TiTech Digital', author='/en/about/#enea-muja',
        take_title='In short', take=[("We are not selling yet.", "We do not take orders and we show no prices until the terms with our suppliers are confirmed."),
                                      ("Focus on .al.", "Registration goes through an accredited Albanian registrar; the timing depends on it."),
                                      ("The domain stays yours.", "You are the registered holder of the domain, not us.")],
        toc_label='On this page',
        what_title="What we are preparing", what_lead="Five things we want to do well.",
        checks=[('Guided purchase for .al', "Steps and required details explained in Italian, English and Albanian, including for holders outside Albania."),
                ('Protection from expiry', "Clear reminders before expiry, so the domain is not lost by distraction."),
                ('Safe DNS', "DNS changes are saved and can be rolled back."),
                ('Email check', "A simple check of SPF, DKIM and DMARC, so your emails do not end up in spam."),
                ('For agencies and developers', "An API and, later, tools to manage many domains at once.")],
        facts_title="What is known and what is not", facts_lead="We do not promise things we have not confirmed.",
        facts=["The service is in preparation: there are no prices or orders yet.",
               "Registering a .al domain goes through a registrar accredited by AKEP; we do not promise instant registration.",
               "The new AKEP rules for .al come into force on 1 July 2027; we follow them and will reflect them here.",
               "Prices will be published only once we have the suppliers' prices in writing."],
        list_title='Leave your contact', list_lead='Write to us, no obligation.',
        list_text='If you want to be told when the service opens, or you have a concrete need (a .al domain for a business, many domains for your clients), write to us from the <a href="/en/contact/">contact</a> page and put "TiTech Domains" in the message.',
        faq_title='Frequently asked questions',
        faq=[("Can I register a domain now?", "Not through TiTech Domains: the service is not open yet. Write to us if you want to be told when it opens."),
             ("How much does a domain cost?", "Prices are not published. We will give them once the terms with suppliers are confirmed."),
             ("Who is the holder of the domain?", "You. Under the registration rules the client is the holder, not the intermediary."),
             ("How long does a .al take to register?", "It depends on the accredited Albanian registrar; with resellers it can take from one to several days. We do not promise instant registration.")],
        rel_title='Keep reading',
        related=[('/en/contact/', 'Contact', "Write to us."), ('/en/services/', 'Services', "What we do."), ('/en/services/website-design/', 'Website design', "The domain is chosen together with the site.")],
        cta_title='Want to be told when it opens?', cta_text='Write to us and mention "TiTech Domains". We reply when the service opens.',
        cta_links=[('/en/contact/', 'Write to TiTech'), ('/en/services/website-design/', 'See website design')],
        lang='en'),
}


def esc(t):
    return html.escape(t, quote=False)


def strip_tags(t):
    return html.unescape(re.sub(r'<[^>]+>', '', t))


def build(lang):
    d = C[lang]
    twin = 'en' if lang == 'it' else 'it'
    raw = open(os.path.join(ROOT, SHELL[lang]), encoding='utf-8').read()
    url = SITE + PATH[lang]
    head = raw[:raw.index('<script type="application/ld+json">')]
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(d['title']), head, flags=re.S)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', r'\g<1>%s\g<2>' % html.escape(d['description']), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', r'\g<1>%s\g<2>' % html.escape(d['title'] + ' | TiTech Digital'), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', r'\g<1>%s\g<2>' % html.escape(d['og_description']), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*(")', r'\g<1>%s\2' % url, head)
    head = re.sub(r'(<link rel="alternate" hreflang="it-IT" href=")[^"]*(")', r'\g<1>%s%s\2' % (SITE, PATH['it']), head)
    head = re.sub(r'(<link rel="alternate" hreflang="en" href=")[^"]*(")', r'\g<1>%s%s\2' % (SITE, PATH['en']), head)
    head = re.sub(r'(<link rel="alternate" hreflang="x-default" href=")[^"]*(")', r'\g<1>%s%s\2' % (SITE, PATH['it']), head)

    # structured data: the shell's graph with this page's Service, breadcrumb, webpage and FAQ
    graph = json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>', raw, re.S).group(1))
    nodes = []
    for n in graph['@graph']:
        t = n.get('@type')
        if t == 'BreadcrumbList':
            n = {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + d['home']},
                {'@type': 'ListItem', 'position': 2, 'name': d['services_label'], 'item': SITE + d['services']},
                {'@type': 'ListItem', 'position': 3, 'name': d['crumb'], 'item': url}]}
        elif t == 'Service':
            continue
        elif t == 'WebPage':
            n = dict(n)
            n.update({'@id': url + '#webpage', 'url': url, 'name': d['title'], 'breadcrumb': {'@id': url + '#breadcrumb'}, 
                      'datePublished': DATE, 'dateModified': DATE, 'inLanguage': d['lang']})
        nodes.append(n)
    nodes.append({'@type': 'FAQPage', '@id': url + '#faq', 'isPartOf': {'@id': url + '#webpage'}, 'inLanguage': d['lang'],
                  'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in d['faq']]})
    ld = '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': nodes}, ensure_ascii=False, indent=2) + '\n</script>\n</head>\n'

    header = raw[raw.index('<body>'):raw.index('<main id="main">')].replace(SHELL_PATH[twin], PATH[twin])
    footer = raw[raw.index('<footer id="footer"'):]

    checks = '\n'.join('        <li><strong>%s</strong><span>%s</span></li>' % (esc(t), esc(x)) for t, x in d['checks'])
    take = '\n'.join('        <li><strong>%s</strong> %s</li>' % (esc(t), esc(x)) for t, x in d['take'])
    facts = ''.join('<li>%s</li>' % esc(f) for f in d['facts'])
    faq = '\n'.join('        <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a) for q, a in d['faq'])
    toc = '\n'.join('        <li><a href="#%s"><span class="toc__num">%02d</span><span>%s</span></a></li>' % (i, n + 1, esc(t)) for n, (i, t) in enumerate([('cosa', d['what_title']), ('fatti', d['facts_title']), ('lista', d['list_title'])]))
    rel = '\n'.join('        <article class="tile">\n          <h3><a href="%s">%s</a></h3>\n          <p>%s</p>\n        </article>' % (u, esc(t), esc(x)) for u, t, x in d['related'])
    main = '''<main id="main">
  <div class="shell page">
    <nav aria-label="%(crumbs)s">
      <ol class="crumbs">
        <li><a href="%(home)s">Home</a></li>
        <li><a href="%(services)s">%(services_label)s</a></li>
        <li aria-current="page">%(crumb)s</li>
      </ol>
    </nav>
    <div class="head">
      <p class="m-eyebrow">%(eyebrow)s</p>
      <h1 class="m-text-3 head__title">%(h1)s<span class="m-dot" aria-hidden="true"></span></h1>
      <p class="m-text-5 head__lead">%(lead)s</p>
      <div class="head__actions">
        <a class="m-btn" href="%(c1u)s"><span>%(c1l)s</span></a>
        <a class="m-link" href="%(c2u)s"><span class="m-link__label">%(c2l)s</span>%(arrow)s</a>
      </div>
      <p class="byline"><a class="byline__name" href="%(author)s" style="color:inherit">Enea Muja</a><span class="byline__role">%(role)s</span><time class="byline__date" datetime="%(date)s">%(byline)s</time></p>
    </div>

    <aside class="takeaways" aria-labelledby="takeaways-title">
      <h2 class="m-text-7" id="takeaways-title">%(take_title)s</h2>
      <ul>
%(take)s
      </ul>
    </aside>

    <nav class="toc" aria-label="%(toc_label)s">
      <ol>
%(toc)s
      </ol>
    </nav>

    <section class="sect" id="cosa" aria-labelledby="cosa-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="cosa-title">%(what_title)s</h2>
        <p class="m-text">%(what_lead)s</p>
      </div>
      <div class="prose">
        <ul class="checks">
%(checks)s
        </ul>
      </div>
    </section>

    <section class="sect" id="fatti" aria-labelledby="fatti-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="fatti-title">%(facts_title)s</h2>
        <p class="m-text">%(facts_lead)s</p>
      </div>
      <div class="prose">
        <ul>%(facts)s</ul>
      </div>
    </section>

    <section class="sect" id="lista" aria-labelledby="lista-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="lista-title">%(list_title)s</h2>
        <p class="m-text">%(list_lead)s</p>
      </div>
      <div class="prose">
        <p>%(list_text)s</p>
      </div>
    </section>

    <section class="sect" id="faq" aria-labelledby="faq-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="faq-title">%(faq_title)s</h2>
      </div>
      <div class="faq">
%(faq)s
      </div>
    </section>

    <section class="sect" aria-labelledby="correlati-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="correlati-title">%(rel_title)s</h2>
      </div>
      <div class="tiles">
%(rel)s
      </div>
    </section>

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">%(cta_title)s<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">%(cta_text)s</p>
        <div class="cta__actions">
          <a class="m-btn-2" href="%(k1u)s"><span>%(k1l)s</span></a>
          <a class="m-link" href="%(k2u)s" style="color:inherit"><span class="m-link__label">%(k2l)s</span>%(arrow)s</a>
        </div>
      </div>
    </section>
  </div>
</main>
''' % {'crumbs': d['crumbs'], 'home': d['home'], 'services': d['services'], 'services_label': d['services_label'], 'crumb': d['crumb'],
       'eyebrow': d['eyebrow'], 'h1': esc(d['h1']), 'lead': esc(d['lead']), 'c1u': d['cta1'][0], 'c1l': esc(d['cta1'][1]), 'c2u': d['cta2'][0], 'c2l': esc(d['cta2'][1]),
       'arrow': ARROW, 'author': d['author'], 'role': d['role'], 'date': DATE, 'byline': d['byline'],
       'take_title': esc(d['take_title']), 'take': take, 'toc_label': d['toc_label'], 'toc': toc, 'what_title': esc(d['what_title']), 'what_lead': esc(d['what_lead']),
       'checks': checks, 'facts_title': esc(d['facts_title']), 'facts_lead': esc(d['facts_lead']), 'facts': facts, 'list_title': esc(d['list_title']), 'list_lead': esc(d['list_lead']),
       'list_text': d['list_text'], 'faq_title': esc(d['faq_title']), 'faq': faq, 'rel_title': esc(d['rel_title']), 'rel': rel, 'cta_title': esc(d['cta_title']), 'cta_text': esc(d['cta_text']),
       'k1u': d['cta_links'][0][0], 'k1l': esc(d['cta_links'][0][1]), 'k2u': d['cta_links'][1][0], 'k2l': esc(d['cta_links'][1][1])}
    out = os.path.join(ROOT, PATH[lang].strip('/'))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + ld + header + main + footer)
    words = len(re.sub(r'<[^>]+>', ' ', main).split())
    print('wrote %s (%d words)' % (PATH[lang], words))


def hub_tile(lang):
    d = C[lang]
    if lang == 'it':
        return ('        <article class="tile">\n          <span class="tile__num">07</span>\n          <h3><a href="/domini/">TiTech Domains</a></h3>\n'
                '          <p>TiTech Domains: registrazione e gestione domini, con focus .al. In preparazione, lista d\'attesa aperta.</p>\n        </article>\n')
    return ('        <article class="tile">\n          <span class="tile__num">07</span>\n          <h3><a href="/en/domains/">TiTech Domains</a></h3>\n'
            '          <p>TiTech Domains: domain registration and management, focused on .al. In preparation, waiting list open.</p>\n        </article>\n')


def update_hubs():
    for lang, f in (('it', 'servizi/index.html'), ('en', 'en/services/index.html')):
        p = os.path.join(ROOT, f)
        s = open(p, encoding='utf-8').read()
        if PATH[lang] in s:
            s = re.sub(r'        <article class="tile">\n          <span class="tile__num">07</span>.*?</article>\n', lambda m: hub_tile(lang), s, count=1, flags=re.S)
            open(p, 'w', encoding='utf-8', newline='\n').write(s)
            continue
        i = s.index('<div class="tiles">')
        j = s.index('      </div>', i)
        s = s[:j] + hub_tile(lang) + s[j:]
        open(p, 'w', encoding='utf-8', newline='\n').write(s)


def update_sitemap():
    p = os.path.join(ROOT, 'sitemap.xml')
    s = open(p, encoding='utf-8').read()
    if SITE + PATH['it'] in s:
        return
    rows = ''
    for lang in ('it', 'en'):
        rows += ('  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n'
                 '    <xhtml:link rel="alternate" hreflang="it-IT" href="%s%s"/>\n    <xhtml:link rel="alternate" hreflang="en" href="%s%s"/>\n'
                 '    <xhtml:link rel="alternate" hreflang="x-default" href="%s%s"/>\n  </url>\n'
                 % (SITE, PATH[lang], DATE, SITE, PATH['it'], SITE, PATH['en'], SITE, PATH['it']))
    open(p, 'w', encoding='utf-8', newline='\n').write(s.replace('</urlset>', rows + '</urlset>'))


if __name__ == '__main__':
    build('it')
    build('en')
    update_hubs()
    update_sitemap()
