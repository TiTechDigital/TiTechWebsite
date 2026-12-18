"""TiTech HR on the main site (IT + EN): product page, privacy notice and terms.
Facts only from the repository and the AWS setup (HR software on the TiTechERP platform, hosting in the EU,
daily encrypted backups, Italian payroll calculation in testing). A first draft for review by a lawyer: not legal advice.
Run: python tools/build_titechhr_pages.py   (then build_sitemap.py, build_csp.py)

ATTENZIONE (18/12/2026): le pagine pubblicate sono state aggiornate dopo questo file (prezzi, file per il consulente, lingue,
collegamento a hr.titechdigital.it e al modulo contatti). Prima di rilanciarlo riporta qui quelle modifiche, o le perdi."""
import json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stokka_page as sp  # noqa: E402
from stokka_page import checks, prose, section, table, esc, strip_tags, cards  # noqa: E402
import build_legal_pages as lg  # noqa: E402

SITE = sp.SITE
DATE = '2026-12-14'

IT = {
    'slug': 'titechhr', 'software': False,
    'title': 'TiTech HR: personale, ferie e buste paga per aziende italiane',
    'description': "TiTech HR è il software di TiTech Digital per il personale: anagrafica, ferie e permessi, note spese, selezione e calcolo del cedolino italiano. Su richiesta, con lo stato reale di ogni funzione.",
    'h1': 'TiTech HR: personale, ferie e buste paga', 'eyebrow': 'TiTech HR · In prova, su richiesta',
    'lead': "TiTech HR è il nostro software per gestire il personale: anagrafica, ferie e permessi, note spese, selezione e calcolo del cedolino italiano. Oggi lo apriamo su richiesta, azienda per azienda. Qui sotto trovi cosa è pronto e cosa no, scritto senza giri di parole.",
    'sections': [
        section('oggi', 'Cosa c\'è oggi', checks([
            ("Anagrafica dei dipendenti", "Dati del dipendente, contratto, mensilità annue (12, 13 o 14) e dati per il cedolino."),
            ("Ferie, permessi e presenze", "Tipi di assenza italiani (ferie, permessi ROL, malattia, congedi, Legge 104) e festività nazionali 2026–2028 già caricate."),
            ("Note spese e anticipi", "Richiesta, approvazione e rimborso."),
            ("Selezione del personale", "Annunci, candidature e colloqui."),
            ("Valutazioni e obiettivi", "Cicli di valutazione e obiettivi per dipendente."),
            ("Cedolino italiano calcolato", "Lordo, INPS, IRPEF, detrazioni, taglio del cuneo fiscale, tredicesima e quattordicesima, conguaglio di dicembre, TFR e costi a carico azienda. Stampa del cedolino in PDF e riepilogo mensile per il consulente del lavoro."),
            ("Ogni dipendente vede solo il suo", "Un dipendente accede solo al proprio cedolino e ai propri dati; verificato con prove."),
        ]), lead="Quello che funziona oggi."),
        section('stato', 'Lo stato reale delle altre funzioni', table("Le scriviamo come stanno.",
            ['Funzione', 'Stato'],
            [('Parametri fiscali del cedolino (2026)', 'In prova: vanno verificati dal consulente del lavoro prima di emettere cedolini veri'),
             ('LUL, UniEmens, F24, Certificazione Unica', 'Non inclusi: li prepara il consulente del lavoro partendo dai cedolini'),
             ('Trattamento integrativo, malattia e maternità INPS, CCNL e livelli', 'Non ancora'),
             ('Lingua', "Interfaccia in inglese; italiano e albanese coprono per ora le parti di paghe e assenze"),
             ('Accesso', 'Su richiesta: non ancora aperto al pubblico')]),
            lead="Se ti servono queste funzioni, parliamone prima: ti diciamo cosa è pronto e cosa no."),
        section('costi', 'Piano gratuito e prezzi', prose(
            "<p>Il piano gratuito comprende fino a <strong>5 dipendenti attivi</strong>. Oltre, si paga per dipendente attivo al mese: ti inviamo il listino per iscritto, senza impegno. TiTech HR gira sulla stessa piattaforma di <a href=\"/stokka/titecherp/\">TiTechERP</a>, quindi i due si possono usare insieme; i dettagli si valutano caso per caso.</p>"),
            lead="Chiaro fin dall'inizio."),
        section('dati', 'Dove sono i dati', prose(
            "<p>Hosting nell'Unione europea (Stoccolma, Amazon Web Services), copie di sicurezza giornaliere cifrate e una prova di ripristino già eseguita. Vedi l'<a href=\"/privacy-titechhr/\">informativa privacy</a> e le <a href=\"/termini-titechhr/\">condizioni d'uso</a>.</p>"),
            lead="Dati dei dipendenti, quindi dati delicati."),
    ],
    'faq': [
        ("TiTech HR sostituisce il consulente del lavoro?", "No. Calcola il cedolino e prepara i dati; LUL, UniEmens, F24 e Certificazione Unica restano compito del consulente del lavoro, che deve anche verificare i parametri fiscali prima dell'uso."),
        ("Quanti dipendenti posso gestire gratis?", "Fino a 5 dipendenti attivi. Oltre si paga per dipendente attivo."),
        ("Dove sono i dati dei dipendenti?", "In un data center nell'Unione europea (Stoccolma), con copie di sicurezza giornaliere cifrate."),
        ("È già disponibile?", "Lo apriamo su richiesta, azienda per azienda. Alcune funzioni sono ancora in prova: lo stato di ciascuna è scritto in questa pagina."),
    ],
    'related': [('/stokka/titecherp/', 'TiTechERP', 'Il nostro gestionale.'),
                ('/stokka/', 'Stokka WMS', 'Il software di magazzino.'),
                ('/contatti/', 'Contatti', 'Chiedi una prova.')],
}

EN = {
    'slug': 'titechhr',
    'title': 'TiTech HR: people, leave and payroll for Italian companies',
    'description': "TiTech HR is TiTech Digital's HR software: employee records, leave, expenses, recruiting and Italian payslip calculation. On request, with the real status of every feature.",
    'h1': 'TiTech HR: people, leave and payroll', 'eyebrow': 'TiTech HR · In testing, on request',
    'lead': "TiTech HR is our software for managing staff: employee records, leave, expenses, recruiting and Italian payslip calculation. Today we open it on request, company by company. Below you will find what is ready and what is not, written plainly.",
    'sections': [
        section('today', 'What is there today', checks([
            ("Employee records", "Employee data, contract, yearly salaries (12, 13 or 14) and the data needed for the payslip."),
            ("Leave, time off and attendance", "Italian leave types (holiday, ROL permits, sickness, parental leave, Law 104) and the 2026–2028 national holidays already loaded."),
            ("Expenses and advances", "Request, approval and reimbursement."),
            ("Recruiting", "Job openings, applications and interviews."),
            ("Appraisals and goals", "Appraisal cycles and goals per employee."),
            ("Italian payslip calculation", "Gross pay, INPS, IRPEF, tax credits, tax wedge reduction, 13th and 14th salary, December year-end adjustment, TFR and employer costs. PDF payslip and a monthly summary for the payroll consultant."),
            ("Each employee sees only their own", "An employee can open only their own payslip and data; checked with tests."),
        ]), lead="What works today."),
        section('status', 'The real status of the other features', table("We write them as they are.",
            ['Feature', 'Status'],
            [('Payslip tax parameters (2026)', 'In testing: a payroll consultant must check them before real payslips are issued'),
             ('LUL, UniEmens, F24, annual tax certificate', 'Not included: the payroll consultant prepares them from the payslips'),
             ('Integrative treatment, INPS sickness and maternity, collective agreements and levels', 'Not yet'),
             ('Language', 'Interface in English; Italian and Albanian cover payroll and leave parts for now'),
             ('Access', 'On request: not yet open to the public')]),
            lead="If you need these features, let us talk first: we tell you what is ready and what is not."),
        section('price', 'Free plan and prices', prose(
            "<p>The free plan includes up to <strong>5 active employees</strong>. Beyond that you pay per active employee per month: we send you the price list in writing, no commitment. TiTech HR runs on the same platform as <a href=\"/en/stokka/titecherp/\">TiTechERP</a>, so the two can be used together; details are assessed case by case.</p>"),
            lead="Clear from the start."),
        section('data', 'Where the data is', prose(
            "<p>Hosting in the European Union (Stockholm, Amazon Web Services), encrypted daily backups and a restore test already carried out. See the <a href=\"/en/privacy-titechhr/\">privacy notice</a> and the <a href=\"/en/terms-titechhr/\">terms of use</a>.</p>"),
            lead="Employee data, so sensitive data."),
    ],
    'faq': [
        ("Does TiTech HR replace the payroll consultant?", "No. It calculates the payslip and prepares the data; LUL, UniEmens, F24 and the annual tax certificate remain the consultant's job, and the consultant must also check the tax parameters before use."),
        ("How many employees can I manage for free?", "Up to 5 active employees. Beyond that you pay per active employee."),
        ("Where is employee data stored?", "In a data centre in the European Union (Stockholm), with encrypted daily backups."),
        ("Is it available yet?", "We open it on request, company by company. Some features are still in testing: the status of each one is written on this page."),
    ],
    'related': [('/en/stokka/titecherp/', 'TiTechERP', 'Our ERP.'),
                ('/en/stokka/', 'Stokka WMS', 'The warehouse software.'),
                ('/en/contact/', 'Contact', 'Ask for a trial.')],
}


def _jsonld(page, url, lang, name_stokka):
    graph = [
        {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'TiTech Digital', 'url': SITE + '/',
         'logo': SITE + '/assets/img/logo-512x512.png', 'email': 'info@titechdigital.it', 'telephone': '+39 350 9205365',
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Novara', 'addressCountry': 'IT'}},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + ('/en/' if lang == 'en' else '/')},
            {'@type': 'ListItem', 'position': 2, 'name': name_stokka, 'item': SITE + ('/en/stokka/' if lang == 'en' else '/stokka/')},
            {'@type': 'ListItem', 'position': 3, 'name': page['h1'], 'item': url}]},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': page['title'], 'inLanguage': 'en' if lang == 'en' else 'it-IT',
         'description': page['description'], 'datePublished': DATE, 'dateModified': DATE, 'breadcrumb': {'@id': url + '#breadcrumb'},
         'publisher': {'@id': SITE + '/#organization'}},
        {'@type': 'SoftwareApplication', '@id': url + '#software', 'name': 'TiTech HR', 'applicationCategory': 'BusinessApplication',
         'operatingSystem': 'Web', 'url': url, 'author': {'@id': SITE + '/#organization'}},
        {'@type': 'FAQPage', '@id': url + '#faq', 'inLanguage': 'en' if lang == 'en' else 'it-IT',
         'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in page['faq']]},
    ]
    graph[2]['about'] = {'@id': url + '#software'}
    return '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2) + '\n</script>\n</head>\n'


def build_en(page):
    src = open(os.path.join(sp.ROOT, 'en', 'stokka', 'index.html'), encoding='utf-8').read()
    head = src[:src.index('</head>')]
    nav = src[src.index('<body>'):src.index('<main id="main">')]
    foot = src[src.index('<footer id="footer"'):]
    url = '%s/en/stokka/%s/' % (SITE, page['slug'])
    it_url = '%s/stokka/%s/' % (SITE, page['slug'])
    t, d = page['title'], page['description']
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(t), head)
    for k in ('description', 'og:title', 'og:description'):
        attr = 'name' if k == 'description' else 'property'
        val = d if 'description' in k else t
        head = re.sub(r'(<meta %s="%s" content=")[^"]*(")' % (attr, k), lambda m: m.group(1) + esc(val) + m.group(2), head, count=1)
    head = head.replace('https://www.titechdigital.it/en/stokka/"', url + '"')
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*"[^>]*>', '', head)
    head = head.replace('<link rel="icon" href="/favicon.ico"',
                        '<link rel="alternate" hreflang="it-IT" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n<link rel="icon" href="/favicon.ico"' % (it_url, url, it_url), 1)
    body = '\n\n'.join(page['sections'])
    body += '\n\n' + section('faq', 'Frequently asked questions', '<div class="faq">\n' + '\n'.join(
        '  <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a)
        for q, a in page['faq']) + '\n</div>')
    body += '\n\n' + section('correlati', 'Keep reading', cards(page['related']))
    main = '''<main id="main">
  <div class="shell page stokka-page">
    <nav aria-label="Breadcrumb"><ol class="crumbs"><li><a href="/en/">Home</a></li><li><a href="/en/stokka/">Stokka WMS</a></li><li aria-current="page">%(h1)s</li></ol></nav>

    <div class="head">
      <p class="m-eyebrow">%(eyebrow)s</p>
      <h1 class="m-text-3 head__title">%(h1)s<span class="m-dot" aria-hidden="true"></span></h1>
      <p class="m-text-5 head__lead">%(lead)s</p>
      <div class="head__actions">
        <a class="m-btn" href="/en/contact/"><span>Ask for a trial</span></a>
        <a class="m-link" href="/en/stokka/titecherp/"><span class="m-link__label">What is TiTechERP</span></a>
      </div>
    </div>

%(body)s

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">Tell us about your team<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">Tell us how many employees you have and who prepares your payroll today. We reply with a first assessment, no commitment.</p>
        <div class="cta__actions">
          <a class="m-btn-2" href="/en/contact/"><span>Write to TiTech</span></a>
        </div>
      </div>
    </section>
  </div>
</main>
''' % {'h1': esc(page['h1']), 'eyebrow': esc(page['eyebrow']), 'lead': esc(page['lead']), 'body': body}
    out = os.path.join(sp.ROOT, 'en', 'stokka', page['slug'])
    os.makedirs(out, exist_ok=True)
    nav = nav.replace('class="nav__lang" href="/stokka/"', 'class="nav__lang" href="/stokka/titechhr/"').replace('class="menu__lang" href="/stokka/"', 'class="menu__lang" href="/stokka/titechhr/"')
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n').write(head + _jsonld(page, url, 'en', 'Stokka WMS') + nav + main + foot)
    print('wrote en/stokka/%s/index.html' % page['slug'])


# ---------------------------------------------------------------- legal pages
PRIV_EN = dict(path='/en/privacy-titechhr/', tpl='en/privacy/index.html', other='/privacy-titechhr/', lang='en',
 title='TiTech HR privacy notice | TiTech Digital', crumb='TiTech HR privacy notice', eyebrow='Notice · updated %s' % lg.DATE_EN,
 desc='How TiTech HR handles employee data and payroll data: hosting in the EU, who we share data with, how long we keep it, health-related absence data and your rights.',
 lead='This notice explains how TiTech HR, the HR and payroll service of TiTech Digital, handles personal data. The website itself is covered by the general privacy policy.',
 sections=[
 ('who', 'Who is who', lg.pp('TiTech HR is provided by <strong>TiTech Digital</strong> (VAT number 02829190038, Novara, Italy). The company that uses TiTech HR (the customer, the employer) is the <strong>controller</strong> of the data of its employees and candidates. TiTech Digital acts as the <strong>processor</strong> on the customer\'s behalf, under a data processing agreement (Article 28 GDPR) signed with each customer.', 'Contact for data protection: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.')),
 ('data', 'Which data', lg.ul(['<strong>Account data</strong>: names and email addresses of the users of the customer.', '<strong>Employee records</strong>: name, tax code, contact details, contract and role, leave and attendance records, expense claims.', '<strong>Payroll data</strong>: pay components, contributions, withheld tax, payslips and the bank details needed to pay employees, if the customer enters them.', '<strong>Recruiting data</strong>: candidates\' contact details and application documents entered by the customer.', '<strong>Health-related data</strong>: absence for sickness is data about health (special category, Article 9 GDPR). The customer decides what to record; we recommend recording only the type of absence and the dates, never a diagnosis.'])),
 ('where', 'Where data is stored and who processes it', lg.ul(['<strong>Amazon Web Services</strong>: hosting and backups, in a data centre in the European Union (Stockholm, Sweden).', '<strong>An email delivery service</strong>: to send system emails such as leave approvals, only if the customer turns it on; the provider is named in the agreement with the customer.'])+lg.pp('We do not sell data and we do not use it for advertising.')),
 ('keep', 'How long we keep data', lg.pp('Data stays for as long as the customer uses the service. Payroll and employment records are kept as long as the customer needs them to meet legal obligations. When the contract ends the customer can export its data; after that, data and backups are deleted within a reasonable time set in the agreement, except where the law requires us to keep them.')),
 ('security', 'Security', lg.ul(['Connections are encrypted (HTTPS).', 'Access is limited to authorised users, with roles and permissions inside the application: an employee can open only their own payslip and records.', 'Daily encrypted backups are kept in the EU, and a restore test has been carried out.'])),
 ('rights', 'Your rights', lg.pp('You can ask the controller (your employer, the customer) for access, correction, deletion, limitation, portability and object to processing (Articles 15 to 22 GDPR). If you are an employee or a candidate, write to that company; we help it answer. You can also write to <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>, and you can complain to the Italian data protection authority (Garante per la protezione dei dati personali).')),
 ('changes', 'Changes', lg.pp('If services or recipients change we update this page and the date above. For general website data see the <a href="/en/privacy/">website privacy policy</a>.'))])

TERMS_EN = dict(path='/en/terms-titechhr/', tpl='en/privacy/index.html', other='/termini-titechhr/', lang='en',
 title='TiTech HR terms of use | TiTech Digital', crumb='TiTech HR terms of use', eyebrow='Terms · updated %s' % lg.DATE_EN,
 desc='Terms of use of TiTech HR, the HR and payroll service of TiTech Digital: what the service includes, the free plan, fees, payroll as a calculation aid, data and termination.',
 lead='These terms describe how the TiTech HR service works and what each side is responsible for. The signed contract, if any, prevails over this page.',
 sections=[
 ('service', 'The service', lg.pp('TiTech HR is an online HR and payroll-calculation service provided by <strong>TiTech Digital</strong> (VAT number 02829190038, Novara, Italy). It includes hosting, backups and updates. A free plan (up to 5 active employees) and a paid plan (per active employee per month) exist; prices are in the current price list. Some functions are marked <em>in testing</em> on the <a href="/en/stokka/titechhr/">product page</a>.')),
 ('payroll', 'Payroll is a calculation aid', lg.ul(['TiTech HR calculates a payslip with the parameters entered in the settings. The default parameters must be <strong>checked and signed off by a qualified payroll consultant</strong> before real payslips are issued.', 'It does not produce the Italian employer payroll register (LUL), the UniEmens filing, the F24 tax payment form or the annual tax certificate: the consultant prepares them.', 'TiTech HR is not tax, employment or legal advice. The customer is responsible for the payslips it issues.'])),
 ('customer', 'What the customer is responsible for', lg.ul(['Entering correct data, informing employees as the law requires and recording only the personal data it needs.', 'Keeping its access credentials safe and assigning roles to its users.', 'Using the service lawfully and not trying to harm it or other customers.'])),
 ('fees', 'Fees and billing', lg.ul(['Monthly fees are billed in advance, or yearly in advance with the discount in the price list. Prices are shown without VAT.', 'The price of a signed contract stays fixed for 12 months; after that, changes need 60 days\' written notice.', 'Setup and training are billed as quoted.'])),
 ('availability', 'Availability and support', lg.pp('We aim to keep the service available and to announce planned maintenance in advance, but we do not guarantee uninterrupted operation. Support is by email in office hours, usually with a reply within one working day. The free plan has no support commitment.')),
 ('liability', 'Liability', lg.pp('TiTech Digital is liable according to the law and the signed contract. Nothing in these terms limits liability that cannot be limited by law. To the extent the law allows, we are not liable for indirect losses or for decisions taken on data the customer entered or on functions marked as in testing.')),
 ('end', 'Ending the contract and your data', lg.ul(['The customer can cancel with 30 days\' notice, without penalty.', 'On exit, the customer can export its data in open formats, free of charge.', 'We can suspend an account for serious misuse or for non-payment after notice; inactive free accounts can be closed after 12 months.'])),
 ('law', 'Law and contact', lg.pp('Italian law applies, without affecting the rights consumers have under the law of their country. Questions: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.'))])

PRIV_IT = dict(path='/privacy-titechhr/', tpl='privacy/index.html', other='/en/privacy-titechhr/', lang='it',
 title='Informativa privacy TiTech HR | TiTech Digital', crumb='Informativa privacy TiTech HR', eyebrow='Informativa · aggiornata a %s' % lg.DATE_IT,
 desc="Come TiTech HR tratta i dati dei dipendenti e delle paghe: hosting nell'UE, a chi li comunichiamo, per quanto tempo li conserviamo, dati sulle assenze per malattia e i tuoi diritti.",
 lead="Questa informativa spiega come TiTech HR, il servizio di personale e paghe di TiTech Digital, tratta i dati personali. Il sito web è coperto dall'informativa privacy generale.",
 sections=[
 ('who', 'Chi è chi', lg.pp("TiTech HR è offerto da <strong>TiTech Digital</strong> (partita IVA 02829190038, Novara). L'azienda che usa TiTech HR (il cliente, il datore di lavoro) è <strong>titolare del trattamento</strong> dei dati dei propri dipendenti e candidati. TiTech Digital agisce come <strong>responsabile del trattamento</strong> per suo conto, con un accordo ai sensi dell'art. 28 GDPR firmato con ogni cliente.", 'Contatto per la protezione dei dati: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.')),
 ('data', 'Quali dati', lg.ul(["<strong>Dati dell'account</strong>: nomi e indirizzi email degli utenti del cliente.", '<strong>Anagrafica dei dipendenti</strong>: nome, codice fiscale, recapiti, contratto e mansione, assenze e presenze, note spese.', '<strong>Dati delle paghe</strong>: voci di retribuzione, contributi, imposte trattenute, cedolini e coordinate bancarie per il pagamento, se il cliente le inserisce.', "<strong>Dati di selezione</strong>: recapiti e documenti dei candidati inseriti dal cliente.", "<strong>Dati sulla salute</strong>: l'assenza per malattia è un dato sulla salute (categoria particolare, art. 9 GDPR). Decide il cliente cosa registrare; consigliamo di registrare solo il tipo di assenza e le date, mai la diagnosi."])),
 ('where', 'Dove sono i dati e chi li tratta', lg.ul(["<strong>Amazon Web Services</strong>: hosting e backup, in un data center nell'Unione europea (Stoccolma, Svezia).", "<strong>Un servizio di invio email</strong>: per inviare email di sistema come le approvazioni di ferie, solo se il cliente lo attiva; il fornitore è indicato nell'accordo con il cliente."])+lg.pp('Non vendiamo i dati e non li usiamo per pubblicità.')),
 ('keep', 'Per quanto tempo', lg.pp("I dati restano finché il cliente usa il servizio. Le paghe e i dati del rapporto di lavoro si conservano per il tempo che serve al cliente per gli obblighi di legge. Alla fine del contratto il cliente può esportare i dati; poi dati e copie di sicurezza vengono cancellati in un tempo ragionevole definito nell'accordo, salvo obblighi di legge.")),
 ('security', 'Sicurezza', lg.ul(['Connessioni cifrate (HTTPS).', "Accesso limitato agli utenti autorizzati, con ruoli e permessi nell'applicazione: un dipendente apre solo il proprio cedolino e i propri dati.", "Copie di sicurezza giornaliere cifrate, nell'UE, con una prova di ripristino già eseguita."])),
 ('rights', 'I tuoi diritti', lg.pp("Puoi chiedere al titolare (il tuo datore di lavoro, il cliente) accesso, rettifica, cancellazione, limitazione, portabilità e opporti al trattamento (artt. 15–22 GDPR). Se sei un dipendente o un candidato, scrivi a quell'azienda: la aiutiamo a rispondere. Puoi anche scrivere a <a href=\"mailto:info@titechdigital.it\">info@titechdigital.it</a> e presentare reclamo al Garante per la protezione dei dati personali.")),
 ('changes', 'Modifiche', lg.pp("Se cambiano servizi o destinatari aggiorniamo questa pagina e la data. Per i dati del sito web vedi l'<a href=\"/privacy/\">informativa privacy del sito</a>."))])

TERMS_IT = dict(path='/termini-titechhr/', tpl='privacy/index.html', other='/en/terms-titechhr/', lang='it',
 title="Condizioni d'uso di TiTech HR | TiTech Digital", crumb="Condizioni d'uso TiTech HR", eyebrow='Condizioni · aggiornate a %s' % lg.DATE_IT,
 desc="Condizioni d'uso di TiTech HR, il servizio di personale e paghe di TiTech Digital: cosa include, piano gratuito, canoni, paghe come strumento di calcolo, dati e disdetta.",
 lead="Queste condizioni descrivono come funziona il servizio TiTech HR e di cosa risponde ciascuna parte. Se c'è un contratto firmato, prevale su questa pagina.",
 sections=[
 ('service', 'Il servizio', lg.pp("TiTech HR è un servizio online di gestione del personale e calcolo dei cedolini offerto da <strong>TiTech Digital</strong> (partita IVA 02829190038, Novara). Include hosting, copie di sicurezza e aggiornamenti. Esistono un piano gratuito (fino a 5 dipendenti attivi) e un piano a pagamento (per dipendente attivo al mese); i prezzi sono nel listino in vigore. Alcune funzioni sono segnate <em>in prova</em> nella <a href=\"/stokka/titechhr/\">pagina del prodotto</a>.")),
 ('payroll', 'Le paghe sono uno strumento di calcolo', lg.ul(["TiTech HR calcola un cedolino con i parametri inseriti nelle impostazioni. I parametri preimpostati vanno <strong>verificati e firmati da un consulente del lavoro abilitato</strong> prima di emettere cedolini veri.", "Non produce il Libro Unico del Lavoro, l'UniEmens, l'F24 né la Certificazione Unica: li prepara il consulente.", "TiTech HR non è consulenza fiscale, del lavoro o legale. Il cliente risponde dei cedolini che emette."])),
 ('customer', 'Di cosa risponde il cliente', lg.ul(['Inserire dati corretti, informare i dipendenti come previsto dalla legge e registrare solo i dati personali che gli servono.', 'Custodire le proprie credenziali e assegnare i ruoli ai propri utenti.', 'Usare il servizio in modo lecito e non cercare di danneggiarlo o di danneggiare altri clienti.'])),
 ('fees', 'Canoni e fatturazione', lg.ul(['I canoni mensili si fatturano in anticipo, oppure annuali in anticipo con lo sconto del listino. I prezzi sono IVA esclusa.', 'Il prezzo di un contratto firmato resta fisso per 12 mesi; dopo, le variazioni richiedono 60 giorni di preavviso scritto.', 'Avvio e formazione si fatturano come da preventivo.'])),
 ('availability', 'Disponibilità e assistenza', lg.pp("Puntiamo a tenere il servizio disponibile e ad annunciare per tempo le manutenzioni programmate, ma non garantiamo un funzionamento ininterrotto. L'assistenza è via email in orario d'ufficio, di norma con risposta entro un giorno lavorativo. Il piano gratuito non ha impegni di assistenza.")),
 ('liability', 'Responsabilità', lg.pp("TiTech Digital risponde secondo la legge e il contratto firmato. Nulla in queste condizioni limita responsabilità che per legge non si possono limitare. Nei limiti consentiti dalla legge, non rispondiamo di danni indiretti né di decisioni prese su dati inseriti dal cliente o su funzioni segnate in prova.")),
 ('end', 'Fine del contratto e dati', lg.ul(['Il cliente può disdire con 30 giorni di preavviso, senza penali.', "All'uscita il cliente può esportare i dati in formati aperti, gratis.", 'Possiamo sospendere un account per uso gravemente scorretto o per mancato pagamento dopo avviso; gli account gratuiti inattivi da 12 mesi possono essere chiusi.'])),
 ('law', 'Legge e contatti', lg.pp('Si applica la legge italiana, fatti salvi i diritti che i consumatori hanno secondo la legge del loro paese. Domande: <a href="mailto:info@titechdigital.it">info@titechdigital.it</a>.'))])

if __name__ == '__main__':
    sp.DATE = DATE
    sp.build(IT)
    f = os.path.join(sp.ROOT, 'stokka', 'titechhr', 'index.html')
    h = open(f, encoding='utf-8').read()
    en_link = '<link rel="alternate" hreflang="en" href="%s/en/stokka/titechhr/">\n' % SITE
    if en_link not in h:
        h = h.replace('<link rel="alternate" hreflang="x-default"', en_link + '<link rel="alternate" hreflang="x-default"', 1)
    h = h.replace('class="nav__lang" href="/en/stokka/"', 'class="nav__lang" href="/en/stokka/titechhr/"').replace('class="menu__lang" href="/en/stokka/"', 'class="menu__lang" href="/en/stokka/titechhr/"')
    open(f, 'w', encoding='utf-8', newline='\n').write(h)
    build_en(EN)
    for pg in (PRIV_EN, TERMS_EN, PRIV_IT, TERMS_IT):
        lg.build(pg)
