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
        title='Registrazione e gestione domini per aziende',
        description="Registrazione, trasferimento e gestione dei domini per la tua azienda: DNS, email sul dominio, HTTPS e rinnovi, con il dominio sempre intestato a te.",
        og_description="Registrazione, trasferimento e gestione dei domini: DNS, email, HTTPS e rinnovi. Il dominio resta intestato a te.",
        crumbs='Percorso', home='/', services='/servizi/', services_label='Servizi', crumb='Domini', eyebrow='Servizi · 07',
        h1='Registrazione e gestione dei domini',
        lead="Il dominio è l'indirizzo della tua azienda su internet e, quasi sempre, anche quello delle sue email. Ci occupiamo di sceglierlo, registrarlo, collegarlo a sito e posta e tenerlo rinnovato: sempre intestato a te, con gli accessi in mano tua.",
        cta1=('/contatti/', 'Chiedi un controllo dei tuoi domini'), cta2=('/come-lavoriamo/', 'Tempi e investimento'),
        byline='Aggiornato il 30 novembre 2026', role='CEO, TiTech Digital', author='/chi-siamo/#enea-muja',
        what_title='Cosa comprende il servizio', what_lead="Sei attività, dalla scelta del nome ai rinnovi.",
        tiles=[('Scelta e registrazione', "Ti aiutiamo a scegliere un nome breve, facile da dettare e libero da conflitti evidenti con altri marchi, lo verifichiamo e lo registriamo a tuo nome, nell'estensione giusta per il tuo mercato (.it, .com, .eu e altre)."),
               ('Trasferimento', "Dal fornitore attuale a uno più adatto, senza interrompere sito e posta: si prepara tutto prima e si cambia solo il minimo necessario."),
               ('DNS e collegamento al sito', "Configuriamo i record perché il dominio punti a sito e hosting, con e senza «www», e impostiamo i reindirizzamenti corretti."),
               ('Email sul dominio', "Indirizzi come info@tuaazienda.it, con inoltro o casella vera, e le impostazioni (SPF, DKIM, DMARC) che riducono il rischio di finire nello spam."),
               ('HTTPS e sicurezza', "Certificato attivo e rinnovato, protezione contro i trasferimenti non autorizzati dove l'estensione la prevede e accessi con verifica in due passaggi."),
               ('Rinnovi e controlli', "Calendario delle scadenze con promemoria, per non perdere il dominio per distrazione, e un controllo periodico di cosa è registrato e a nome di chi.")],
        rules_title='Le regole che applichiamo', rules_lead='Quattro impegni, scritti.',
        rules=["<strong>Il dominio è intestato a te.</strong> Titolare e contatti sono i tuoi, non i nostri.",
               "<strong>Gli accessi sono tuoi.</strong> Ti consegniamo le credenziali o un accesso delegato, per iscritto.",
               "<strong>Nessun vincolo.</strong> Se un giorno cambi fornitore, ti diamo il codice di trasferimento e le impostazioni.",
               "<strong>Costi chiari.</strong> Dipendono da estensione e fornitore: li scriviamo nella proposta, rinnovo compreso, senza sorprese."],
        rules_note='Per cosa chiedere al fornitore quando affidi un sito, vedi anche <a href="/blog/come-scegliere-una-web-agency/">come scegliere una web agency</a>.',
        how_title='Come si svolge il lavoro',
        steps=[('Analisi', "Elenchiamo i domini che hai, chi è l'intestatario, dove sono configurati e quando scadono. Se parti da zero, scegliamo insieme il nome."),
               ('Registrazione o trasferimento', "A tuo nome; se serve, un trasferimento pianificato per evitare interruzioni di sito e posta."),
               ('Configurazione', "DNS, sito, posta, HTTPS e reindirizzamenti, con prove prima di cambiare l'indirizzo."),
               ('Presidio', "Promemoria di scadenza, verifiche periodiche e supporto quando qualcosa cambia.")],
        faq_title='Domande frequenti',
        faq=[("Il dominio sarà intestato a me?", "Sì, sempre. Il titolare del dominio è la tua azienda, con i tuoi dati. Noi lo gestiamo per tuo conto, con un accesso che puoi revocare."),
             ("Quanto costa un dominio?", "Dipende dall'estensione e dal fornitore, e c'è un rinnovo ogni anno. Non pubblichiamo un listino: nella proposta scritta trovi costo di registrazione e di rinnovo."),
             ("Devo trasferire il dominio a voi?", "No. Puoi lasciarlo dove si trova e darci l'accesso necessario per configurare DNS e posta. Se preferisci, lo trasferiamo in modo pianificato."),
             ("Cosa succede se un dominio scade?", "Dipende dall'estensione: in genere c'è un periodo in cui si può ancora recuperare, ma può costare di più e il sito e la posta si fermano. Meglio non arrivarci: per questo teniamo un calendario dei rinnovi."),
             ("Quale estensione conviene scegliere?", "In genere .it per chi lavora in Italia e .com per un mercato internazionale. Per un Paese specifico può avere senso l'estensione locale (per esempio .al per l'Albania). Se hai più domini, uno è quello principale e gli altri si reindirizzano."),
             ("Posso avere email con il mio dominio?", "Sì: con un semplice inoltro verso la tua casella o con una casella dedicata. Configuriamo anche SPF, DKIM e DMARC, che aiutano le tue email ad arrivare e non finire nello spam."),
             ("Cambiare dominio fa perdere posizioni su Google?", "Può succedere se non si fanno i reindirizzamenti dal vecchio indirizzo. Con una migrazione fatta bene il rischio si riduce molto, ma non si può garantire.")],
        rel_title='Vicino a questo servizio',
        related=[('/servizi/siti-web/', 'Siti web', "Il dominio si sceglie insieme al sito: nome, struttura e indirizzi delle pagine."),
                 ('/servizi/seo/', 'SEO', "Cambiare dominio o indirizzi senza perdere posizioni: reindirizzamenti e verifica."),
                 ('/blog/manutenzione-sito-web/', 'Manutenzione sito web', "Scadenze, aggiornamenti e controlli che tengono il sito in piedi dopo il lancio.")],
        cta_title='Facciamo il punto sui tuoi domini', cta_text="Elencaci i domini che hai e dove sono registrati: ti diciamo a nome di chi sono, quando scadono e cosa conviene sistemare.",
        cta_links=[('/contatti/', 'Scrivi a TiTech'), ('/servizi/siti-web/', 'Vedi siti web')],
        service_name='Registrazione e gestione domini', service_type='Registrazione e gestione di nomi di dominio',
        service_desc="Registrazione, trasferimento e gestione dei domini per le aziende: scelta del nome, DNS, email sul dominio, HTTPS e rinnovi, con il dominio intestato al cliente.",
        lang='it-IT', locale='it_IT', og='it'),
    'en': dict(
        title='Domain registration and management for businesses',
        description="Domain registration, transfer and management for your business: DNS, email on your domain, HTTPS and renewals, with the domain always in your name.",
        og_description="Domain registration, transfer and management: DNS, email, HTTPS and renewals. The domain stays in your name.",
        crumbs='Breadcrumb', home='/en/', services='/en/services/', services_label='Services', crumb='Domains', eyebrow='Services · 07',
        h1='Domain registration and management',
        lead="Your domain is your company's address on the internet and, almost always, the address of its email too. We choose it, register it, connect it to your site and mail and keep it renewed: always in your name, with the logins in your hands.",
        cta1=('/en/contact/', 'Ask for a check of your domains'), cta2=('/en/how-we-work/', 'Timelines and investment'),
        byline='Updated 30 November 2026', role='CEO, TiTech Digital', author='/en/about/#enea-muja',
        what_title='What the service includes', what_lead='Six activities, from choosing the name to renewals.',
        tiles=[('Choosing and registering', "We help you pick a short name that is easy to say out loud and free of obvious clashes with other brands, check it and register it in your name, in the right extension for your market (.it, .com, .eu and others)."),
               ('Transfers', "From your current supplier to a better fit, without interrupting site and email: everything is prepared first and only the minimum is changed."),
               ('DNS and connecting the site', "We set the records so the domain points to the site and hosting, with and without \"www\", and put the right redirects in place."),
               ('Email on your domain', "Addresses like info@yourcompany.com, with forwarding or a real mailbox, and the settings (SPF, DKIM, DMARC) that lower the risk of landing in spam."),
               ('HTTPS and security', "A certificate that is active and renewed, protection against unauthorised transfers where the extension offers it, and logins with two-step verification."),
               ('Renewals and checks', "A calendar of expiry dates with reminders, so you do not lose the domain by distraction, and a regular check of what is registered and in whose name.")],
        rules_title='The rules we follow', rules_lead='Four commitments, in writing.',
        rules=["<strong>The domain is in your name.</strong> Owner and contacts are yours, not ours.",
               "<strong>The logins are yours.</strong> We hand over the credentials or a delegated access, in writing.",
               "<strong>No lock-in.</strong> If one day you change supplier, we give you the transfer code and the settings.",
               "<strong>Clear costs.</strong> They depend on the extension and the supplier: we write them in the proposal, renewal included, with no surprises."],
        rules_note='For what to ask a supplier when you hand over a website, see also <a href="/en/blog/website-maintenance/">website maintenance</a>.',
        how_title='How the work goes',
        steps=[('Analysis', "We list the domains you have, who the registrant is, where they are configured and when they expire. If you start from scratch, we choose the name together."),
               ('Registration or transfer', "In your name; if needed, a planned transfer to avoid interrupting site and email."),
               ('Configuration', "DNS, site, email, HTTPS and redirects, tested before the address is changed."),
               ('Oversight', "Expiry reminders, regular checks and support when something changes.")],
        faq_title='Frequently asked questions',
        faq=[("Will the domain be in my name?", "Yes, always. The domain's owner is your company, with your details. We manage it on your behalf, with an access you can revoke."),
             ("How much does a domain cost?", "It depends on the extension and the supplier, and there is a renewal every year. We do not publish a price list: the written proposal gives the registration and renewal cost."),
             ("Do I have to transfer my domain to you?", "No. You can leave it where it is and give us the access we need to set up DNS and email. If you prefer, we transfer it in a planned way."),
             ("What happens if a domain expires?", "It depends on the extension: generally there is a period in which it can still be recovered, but it may cost more and the site and email stop working. Better not to get there: that is why we keep a renewal calendar."),
             ("Which extension should I choose?", "Generally .it if you work in Italy and .com for an international market. For a specific country the local extension can make sense (for example .al for Albania). If you have several domains, one is the main one and the others redirect to it."),
             ("Can I have email on my domain?", "Yes: with simple forwarding to your own mailbox or with a dedicated mailbox. We also set SPF, DKIM and DMARC, which help your email arrive and not land in spam."),
             ("Does changing domain lose Google rankings?", "It can if redirects from the old address are not put in place. With a well-done migration the risk drops a lot, but it cannot be guaranteed.")],
        rel_title='Near this service',
        related=[('/en/services/website-design/', 'Website design', "The domain is chosen together with the site: name, structure and page addresses."),
                 ('/en/services/seo/', 'SEO', "Changing domain or addresses without losing positions: redirects and checks."),
                 ('/en/blog/website-maintenance/', 'Website maintenance', "Renewals, updates and checks that keep the site standing after launch.")],
        cta_title="Let's review your domains", cta_text="List the domains you have and where they are registered: we tell you whose name they are in, when they expire and what is worth fixing.",
        cta_links=[('/en/contact/', 'Write to TiTech'), ('/en/services/website-design/', 'See website design')],
        service_name='Domain registration and management', service_type='Registration and management of domain names',
        service_desc="Domain registration, transfer and management for businesses: choosing the name, DNS, email on the domain, HTTPS and renewals, with the domain in the client's name.",
        lang='en', locale='en_US', og='en'),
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
            n = {'@type': 'Service', '@id': url + '#service', 'name': d['service_name'], 'serviceType': d['service_type'], 'description': d['service_desc'],
                 'url': url, 'provider': {'@id': SITE + '/#organization'}, 'areaServed': ['IT', 'AL']}
        elif t == 'WebPage':
            n = dict(n)
            n.update({'@id': url + '#webpage', 'url': url, 'name': d['title'], 'breadcrumb': {'@id': url + '#breadcrumb'}, 'about': {'@id': url + '#service'},
                      'datePublished': DATE, 'dateModified': DATE, 'inLanguage': d['lang']})
        nodes.append(n)
    nodes.append({'@type': 'FAQPage', '@id': url + '#faq', 'isPartOf': {'@id': url + '#webpage'}, 'inLanguage': d['lang'],
                  'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in d['faq']]})
    ld = '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': nodes}, ensure_ascii=False, indent=2) + '\n</script>\n</head>\n'

    header = raw[raw.index('<body>'):raw.index('<main id="main">')].replace(SHELL_PATH[twin], PATH[twin])
    footer = raw[raw.index('<footer id="footer"'):]

    tiles = '\n'.join('        <article class="tile">\n          <span class="tile__num">%02d</span>\n          <h3>%s</h3>\n          <p>%s</p>\n        </article>' % (i + 1, esc(t), esc(x)) for i, (t, x) in enumerate(d['tiles']))
    rules = '\n'.join('          <li>%s</li>' % r for r in d['rules'])
    steps = '\n'.join('        <div class="step">\n          <h3 class="m-text-7">%s</h3>\n          <p class="m-text">%s</p>\n        </div>' % (esc(t), esc(x)) for t, x in d['steps'])
    faq = '\n'.join('        <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a) for q, a in d['faq'])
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

    <section class="sect" aria-labelledby="cosa-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="cosa-title">%(what_title)s</h2>
        <p class="m-text">%(what_lead)s</p>
      </div>
      <div class="tiles">
%(tiles)s
      </div>
    </section>

    <section class="sect" aria-labelledby="regole-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="regole-title">%(rules_title)s</h2>
        <p class="m-text">%(rules_lead)s</p>
      </div>
      <div class="prose">
        <ul>
%(rules)s
        </ul>
        <p>%(rules_note)s</p>
      </div>
    </section>

    <section class="sect" aria-labelledby="come-title">
      <div class="sect__top">
        <h2 class="m-text-4" id="come-title">%(how_title)s</h2>
      </div>
      <div class="steps">
%(steps)s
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
       'arrow': ARROW, 'author': d['author'], 'role': d['role'], 'date': DATE, 'byline': d['byline'], 'what_title': esc(d['what_title']), 'what_lead': esc(d['what_lead']),
       'tiles': tiles, 'rules_title': esc(d['rules_title']), 'rules_lead': esc(d['rules_lead']), 'rules': rules, 'rules_note': d['rules_note'], 'how_title': esc(d['how_title']),
       'steps': steps, 'faq_title': esc(d['faq_title']), 'faq': faq, 'rel_title': esc(d['rel_title']), 'rel': rel, 'cta_title': esc(d['cta_title']), 'cta_text': esc(d['cta_text']),
       'k1u': d['cta_links'][0][0], 'k1l': esc(d['cta_links'][0][1]), 'k2u': d['cta_links'][1][0], 'k2l': esc(d['cta_links'][1][1])}
    out = os.path.join(ROOT, PATH[lang].strip('/'))
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + ld + header + main + footer)
    words = len(re.sub(r'<[^>]+>', ' ', main).split())
    print('wrote %s (%d words)' % (PATH[lang], words))


def hub_tile(lang):
    d = C[lang]
    if lang == 'it':
        return ('        <article class="tile">\n          <span class="tile__num">07</span>\n          <h3><a href="/domini/">Domini</a></h3>\n'
                '          <p>Registrazione, trasferimento e gestione dei domini, con DNS, email e rinnovi: sempre intestati a te.</p>\n        </article>\n')
    return ('        <article class="tile">\n          <span class="tile__num">07</span>\n          <h3><a href="/en/domains/">Domains</a></h3>\n'
            '          <p>Registration, transfer and management of domains, with DNS, email and renewals: always in your name.</p>\n        </article>\n')


def update_hubs():
    for lang, f in (('it', 'servizi/index.html'), ('en', 'en/services/index.html')):
        p = os.path.join(ROOT, f)
        s = open(p, encoding='utf-8').read()
        if PATH[lang] in s:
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
