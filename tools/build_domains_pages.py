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
        title='TiTech Domains: registra e gestisci i tuoi domini',
        description="Cerca e registra domini .it, .com, .eu, .al e altri su domains.titechdigital.it, con DNS guidato, promemoria di scadenza e controllo quotidiano del dominio. Il titolare sei tu.",
        og_description="TiTech Domains: cerca, registra e gestisci domini (.it, .com, .eu, .al e altri). DNS guidato, promemoria di scadenza, dominio intestato a te.",
        crumbs='Percorso', home='/', services='/servizi/', services_label='Servizi', crumb='TiTech Domains', eyebrow='Domini · Online',
        h1='TiTech Domains',
        lead="Cerca un dominio, registralo e gestiscilo da un posto solo, in italiano, inglese o albanese. Il servizio è online su domains.titechdigital.it: i prezzi li vedi nella ricerca, prima di pagare.",
        cta1=('https://domains.titechdigital.it/it', 'Cerca un dominio'), cta2=('/contatti/', 'Hai bisogno di aiuto?'),
        byline='Aggiornato il 30 novembre 2026', role='CEO, TiTech Digital', author='/chi-siamo/#enea-muja',
        take_title='In breve', take=[("Cerchi, paghi e registri online.", "La ricerca mostra disponibilità e prezzo del dominio; il pagamento avviene online."),
                                      ("Il dominio è tuo.", "Il titolare registrato sei tu, e puoi trasferirlo a un altro fornitore."),
                                      ("Il .al non è istantaneo.", "La registrazione passa da un registro: finché non è confermata, l'ordine resta in attesa.")],
        toc_label='In questa pagina',
        what_title='Cosa puoi fare', what_lead="Dalla ricerca ai rinnovi, nello stesso posto.",
        checks=[('Cercare e registrare', "Controlli se un nome è libero e lo registri. Estensioni disponibili tra cui .it, .com, .eu, .net, .org, .al e .com.al."),
                ('Gestire il DNS', "DNS Studio: modelli pronti e controlli automatici che intercettano gli errori più comuni prima che rompano sito o email. Le modifiche sono conservate e si possono annullare."),
                ('Non perdere il dominio', "Promemoria via email a 60, 30 e 7 giorni dalla scadenza. Il rinnovo automatico è facoltativo: parte solo se lo attivi tu."),
                ('Controllo quotidiano', "Guardian verifica ogni giorno che il dominio funzioni e, se qualcosa si rompe, ti scrive prima che se ne accorgano i visitatori."),
                ('Accedere senza password', "Entri con un link inviato per email, valido pochi minuti."),
                ('Per agenzie e sviluppatori', "Chiavi API, webhook firmati e operazioni su molti domini, per gestire i domini dei tuoi clienti dal tuo software.")],
        facts_title='Cose da sapere', facts_lead="Quello che conviene sapere prima di ordinare.",
        facts=["Il prezzo che vedi nella ricerca è per un anno; il rinnovo si paga alla scadenza.",
               "La registrazione di un dominio .al passa da un registrar accreditato da AKEP e non è mai istantanea: l'ordine resta in attesa finché il registro non conferma.",
               "Se un ordine non va a buon fine dopo il pagamento, lo completiamo a mano oppure rimborsiamo l'importo.",
               "Le nuove regole AKEP per il .al entrano in vigore il 1° luglio 2027; le seguiamo e le riporteremo qui."],
        list_title='Serve una mano?', list_lead="Se preferisci, ci pensiamo noi.",
        list_text='Se hai già un sito con noi, o vuoi sistemare più domini insieme (DNS, email, passaggio da un altro fornitore), scrivici dalla pagina <a href="/contatti/">contatti</a>: ti diciamo cosa conviene fare. Per un servizio completo di sito e dominio, vedi anche <a href="/servizi/siti-web/">siti web</a>.',
        faq_title='Domande frequenti',
        faq=[("Dove registro un dominio?", "Su domains.titechdigital.it. Cerchi il nome, scegli l'estensione e vedi il prezzo prima di pagare."),
             ("Quanto costa un dominio?", "Dipende dall'estensione. Il prezzo annuale è mostrato nella ricerca, prima dell'ordine: non lo pubblichiamo qui perché può cambiare."),
             ("Chi è il titolare del dominio?", "Tu. Il dominio è registrato a tuo nome e puoi trasferirlo a un altro fornitore."),
             ("Quanto ci vuole per registrare un .al?", "Dipende dal registro: l'ordine resta in attesa finché non è confermato, da uno a più giorni. Non promettiamo registrazioni istantanee."),
             ("Cosa succede se dimentico di rinnovare?", "Ti scriviamo a 60, 30 e 7 giorni dalla scadenza. Il rinnovo automatico è facoltativo e si attiva solo con la tua spunta.")],
        rel_title='Continua a leggere',
        related=[('/servizi/siti-web/', 'Siti web', "Il dominio si sceglie insieme al sito."), ('/servizi/seo/', 'SEO', "Cambiare dominio senza perdere posizioni."), ('/contatti/', 'Contatti', "Scrivici.")],
        cta_title='Trova il tuo dominio', cta_text="Cerca il nome che ti serve su domains.titechdigital.it: vedi subito se è libero e quanto costa.",
        cta_links=[('https://domains.titechdigital.it/it', 'Cerca un dominio'), ('/contatti/', 'Scrivi a TiTech')],
        lang='it-IT'),
    'en': dict(
        title='TiTech Domains: register and manage your domains',
        description="Search and register .it, .com, .eu, .al and other domains at domains.titechdigital.it, with guided DNS, expiry reminders and a daily domain check. You are the holder.",
        og_description="TiTech Domains: search, register and manage domains (.it, .com, .eu, .al and more). Guided DNS, expiry reminders, the domain is in your name.",
        crumbs='Breadcrumb', home='/en/', services='/en/services/', services_label='Services', crumb='TiTech Domains', eyebrow='Domains · Online',
        h1='TiTech Domains',
        lead="Search for a domain, register it and manage it from one place, in Italian, English or Albanian. The service is online at domains.titechdigital.it: you see the price in the search, before you pay.",
        cta1=('https://domains.titechdigital.it/en', 'Search for a domain'), cta2=('/en/contact/', 'Need a hand?'),
        byline='Updated 30 November 2026', role='CEO, TiTech Digital', author='/en/about/#enea-muja',
        take_title='In short', take=[("Search, pay and register online.", "The search shows availability and the price of the domain; payment is online."),
                                      ("The domain is yours.", "You are the registered holder, and you can transfer it to another supplier."),
                                      (".al is not instant.", "Registration goes through a registry: until it is confirmed, the order stays pending.")],
        toc_label='On this page',
        what_title='What you can do', what_lead="From search to renewals, in one place.",
        checks=[('Search and register', "Check whether a name is free and register it. Extensions available include .it, .com, .eu, .net, .org, .al and .com.al."),
                ('Manage DNS', "DNS Studio: ready templates and automatic checks that catch common mistakes before they break your site or email. Changes are saved and can be rolled back."),
                ("Do not lose the domain", "Email reminders 60, 30 and 7 days before expiry. Auto-renewal is optional: it starts only if you turn it on."),
                ('A daily check', "Guardian checks every day that your domain still works and, if something breaks, emails you before your visitors notice."),
                ('Sign in without a password', "You sign in with a link sent by email, valid for a few minutes."),
                ('For agencies and developers', "API keys, signed webhooks and bulk operations, to manage your clients' domains from your own software.")],
        facts_title='Good to know', facts_lead="What is worth knowing before you order.",
        facts=["The price you see in the search is for one year; the renewal is paid at expiry.",
               "Registering a .al domain goes through a registrar accredited by AKEP and is never instant: the order stays pending until the registry confirms.",
               "If an order fails after payment, we complete it by hand or refund the amount.",
               "The new AKEP rules for .al come into force on 1 July 2027; we follow them and will reflect them here."],
        list_title='Need a hand?', list_lead="If you prefer, we take care of it.",
        list_text='If you already have a website with us, or want to sort out several domains together (DNS, email, moving from another supplier), write to us from the <a href="/en/contact/">contact</a> page and we will tell you what makes sense. For a complete website-and-domain service, see also <a href="/en/services/website-design/">website design</a>.',
        faq_title='Frequently asked questions',
        faq=[("Where do I register a domain?", "At domains.titechdigital.it. You search for the name, choose the extension and see the price before paying."),
             ("How much does a domain cost?", "It depends on the extension. The yearly price is shown in the search, before the order: we do not publish it here because it can change."),
             ("Who is the holder of the domain?", "You. The domain is registered in your name and you can transfer it to another supplier."),
             ("How long does a .al take to register?", "It depends on the registry: the order stays pending until confirmed, from one to several days. We do not promise instant registration."),
             ("What if I forget to renew?", "We email you 60, 30 and 7 days before expiry. Auto-renewal is optional and starts only with your tick.")],
        rel_title='Keep reading',
        related=[('/en/services/website-design/', 'Website design', "The domain is chosen together with the site."), ('/en/services/seo/', 'SEO', "Changing domain without losing positions."), ('/en/contact/', 'Contact', "Write to us.")],
        cta_title='Find your domain', cta_text="Search for the name you need at domains.titechdigital.it: you see at once whether it is free and what it costs.",
        cta_links=[('https://domains.titechdigital.it/en', 'Search for a domain'), ('/en/contact/', 'Write to TiTech')],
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
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(__import__('infra_strip').insert(head + ld + header + main + footer, lang))
    words = len(re.sub(r'<[^>]+>', ' ', main).split())
    print('wrote %s (%d words)' % (PATH[lang], words))


def hub_tile(lang):
    d = C[lang]
    if lang == 'it':
        return ('        <article class="tile">\n          <span class="tile__num">07</span>\n          <h3><a href="/domini/">TiTech Domains</a></h3>\n'
                '          <p>TiTech Domains: cerca, registra e gestisci i domini (.it, .com, .eu, .al e altri), con DNS guidato e promemoria di scadenza.</p>\n        </article>\n')
    return ('        <article class="tile">\n          <span class="tile__num">07</span>\n          <h3><a href="/en/domains/">TiTech Domains</a></h3>\n'
            '          <p>TiTech Domains: search, register and manage domains (.it, .com, .eu, .al and more), with guided DNS and expiry reminders.</p>\n        </article>\n')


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
