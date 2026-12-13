"""English twins of the five 'gestionale' guides on erp.titechdigital.it (see build_erp_queries.py).
Template: erp-site/en/blog/what-is-an-erp-guide-for-smes/index.html. Same facts, no prices, no client names.
Run: python tools/build_erp_queries_en.py   (also patches the Italian twins: hreflang en + language switch)"""
import html, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_erp_queries as b  # noqa: E402

ROOT = b.ROOT
TPL = os.path.join(ROOT, 'en', 'blog', 'what-is-an-erp-guide-for-smes', 'index.html')
OLD_EN = 'what-is-an-erp-guide-for-smes'
BASE = b.BASE
DATE_EN = '13 December 2026'
REL = {
 'erp': ('/en/blog/what-is-an-erp-guide-for-smes/', 'What is an ERP and who needs one: a guide for small and medium businesses', 'What an ERP does, when a small business needs one and how to choose.'),
 'costo': ('/en/blog/how-much-does-an-erp-cost/', 'How much does an ERP cost: what affects the price', 'Users, modules, integrations, data to migrate, support.'),
 'excel': ('/en/blog/from-excel-to-erp-importing-data/', 'From Excel to an ERP: how to import items, customers, suppliers and stock', 'Prepare the data and run a dry run.'),
 'conn': ('/en/blog/connecting-erp-and-wms-stokka-connection/', 'Connecting ERP and WMS: how Stokka Connection works', 'What passes between ERP and warehouse.'),
 'semplice': ('/en/blog/erp-small-business-simple-mode/', 'ERP for small businesses: simple mode and answers in plain words', 'Everyday actions on one screen.'),
 'cloud': ('/en/blog/cloud-erp-backup-access-security/', 'Cloud ERP: backup, access and security, what to ask your provider', 'What to ask whoever hosts your data.'),
 'prod': ('/en/blog/erp-manufacturing-bill-of-materials-work-orders/', 'ERP for manufacturing companies: bill of materials and work orders', 'Bills of materials and work orders.'),
}
li, P = b.li, b.P
FN = '<a href="/en/features/">Features</a>'
E = [
 {'it': 'gestionale-o-erp-differenza', 'slug': 'management-software-or-erp-difference',
  'title': 'Management software or ERP: what is the difference and what your company needs',
  'desc': 'Management software or ERP? What changes between a program for a single area and one system for accounting, sales, purchasing and warehouse, and how to tell what a small business needs.',
  'kw': 'management software or ERP, difference between management software and ERP, business management software, small business ERP', 'min': 6,
  'lead': 'In everyday Italian "gestionale" and "ERP" are used as synonyms. There is a practical difference between the two, and it matters when the company grows.',
  'take': [('"Gestionale" is the common name.', 'It can be an invoicing program or a complete system.'), ('An ERP has a single database.', 'Sales, purchasing, warehouse and accounting use the same data.'), ('It depends on your flows.', 'Not on the name on the box.'), ('You can grow step by step.', 'Start from one flow and add the rest.')],
  'sec': [('diff', 'The difference in practice', 'One database or several.', P('Management software ("gestionale") is, in a broad sense, a program that helps run the company. Many cover one area only: invoicing, warehouse, attendance. An <strong>ERP</strong> is management software that covers several areas with the same data.', 'You see the consequence at work: with separate programs every item of data is retyped or imported; with an ERP the sales order becomes a delivery note and then an invoice, with nothing retyped.')),
          ('quando', 'When simple management software is enough', 'You do not always need an ERP.', li(['You invoice and collect, and the warehouse is minimal.', 'One person follows everything and the data sits in one place.', 'You have no manufacturing, lots or multiple sites.'])),
          ('erp', 'When to move to an ERP', 'Signs that separate programs are not enough.', li(['Stock does not match between warehouse and accounting.', 'The same data is retyped in several spreadsheets.', 'To know what to pay or collect you have to ask someone.', 'You have manufacturing, lots or serial numbers to trace.', 'You want to connect a warehouse with barcodes and handheld devices.'])),
          ('tite', 'The TiTechERP case', 'How we set it up.', P('TiTechERP is our own system: it covers accounting, sales, purchasing, warehouse and manufacturing in one system, with the Italian parts (chart of accounts, e-invoicing). Some features are still in testing: the status of each is written on the ' + FN + ' page.', 'For those who want simplicity there is the <a href="/en/blog/erp-small-business-simple-mode/">simple mode</a>, with everyday actions on one screen.'))],
  'faq': [('Are management software and ERP the same thing?', 'In everyday use, yes. Strictly, an ERP covers several business areas with a single database, while management software may cover just one.'), ('Does a small business need an ERP?', 'Not always. It helps when separate programs and spreadsheets waste time or create errors; size matters less than flows.'), ('Can I start small and add later?', 'Yes: you start from one flow (for example sales and warehouse) and add the rest step by step.')],
  'rel': ['erp', 'semplice', 'costo']},
 {'it': 'gestionale-open-source-pro-e-contro', 'slug': 'open-source-management-software-pros-and-cons',
  'title': 'Open source management software for companies: pros, cons and what to ask',
  'desc': 'What open source management software really means, how it differs from closed software and which questions to ask about support, updates and data before choosing.',
  'kw': 'open source management software, open source ERP, open source business software, Italian open source ERP', 'min': 6,
  'lead': 'Open source does not mean "free and without support". It means the code can be read and modified under a licence: here is what that implies for a company.',
  'take': [('The code is open.', 'It can be inspected and, under the licence, adapted.'), ('It does not mean free.', 'The cost is in start-up, adaptations and support.'), ('Who follows you matters.', 'Updates and support weigh more than the licence.'), ('Your data must stay yours.', 'Always ask how it is exported.')],
  'sec': [('cosa', 'What open source means', 'In a few words.', P('Open source software publishes its code under a licence that says what you may do: use it, study it, modify it, sometimes redistribute it. For management software it means less dependence on a single supplier and more transparency about how it works.')),
          ('pro', 'The advantages', 'Why people choose it.', li(['No total lock-in on one supplier: the code exists outside whoever offers it to you.', 'It can be adapted to your flows.', 'A community that uses and improves it.', 'Easier to connect to other systems.'])),
          ('contro', 'The limits', 'What to assess.', li(['Adaptations need skills: the licence is not enough.', 'Updates must be managed with method.', 'The Italian parts (e-invoicing, withholding tax, F24) must be checked case by case.', 'Support is not included just because the code is open: it depends on who offers it.'])),
          ('domande', 'What to ask before choosing', 'Five questions.', li(['Which platform is it based on and under which licence?', 'Who follows updates and support?', 'How do I export my data if I change my mind?', 'Which Italian parts are ready and which are in testing?', 'Where is the data hosted and who makes the backups?'])),
          ('tite', 'Our case', 'TiTechERP.', P('To be clear: <strong>TiTechERP is a paid service, it is not free and we do not distribute it as open source software</strong>. It is based on an established open source platform, with Italian localisation, and we develop it and follow it ourselves in Novara. We offer it with a monthly fee and a 14-day free trial. The status of every feature is public on the ' + FN + ' page.'))],
  'faq': [('Does open source mean free?', 'No. The software may have no licence fee, but start-up, adaptations, hosting and support have a cost.'), ('Is open source management software secure?', 'It depends on how it is hosted and managed: access, backups and updates matter more than the licence.'), ('Can I leave and take my data with me?', 'Ask before you start: a good system lets you export your data in open formats.')],
  'rel': ['cloud', 'costo', 'erp']},
 {'it': 'gestionale-con-magazzino-integrato', 'slug': 'management-software-with-integrated-warehouse',
  'title': 'Management software with an integrated warehouse: how it works and when it pays off',
  'desc': 'Management software with a built-in warehouse or linked to a WMS? Differences, advantages and limits, and how items, orders and stock pass between ERP and warehouse.',
  'kw': 'management software with warehouse, ERP with warehouse module, ERP and WMS, inventory management software', 'min': 7,
  'lead': 'Almost every management system has a warehouse module. The useful question is another: is an accounting stock figure enough, or do you need to know where the goods are?',
  'take': [('Accounting warehouse.', 'It knows how many pieces you have, not where they are.'), ('Operational warehouse (WMS).', 'It manages locations, picking and shipping.'), ('They can coexist.', 'The ERP holds items and invoices, the WMS the goods.'), ('The link must be defined.', 'Who owns what, and how data passes.')],
  'sec': [('mod', "The ERP's warehouse module", 'What it does well.', P('The warehouse of an ERP records receipts and issues and keeps stock per item (sometimes per warehouse). For many small businesses it is enough.')),
          ('wms', 'When you need a WMS', 'The signs.', li(['Several locations and shelves, and time is lost searching.', 'Picking with handhelds and barcodes.', 'Lots, expiry dates, returns.', 'Several clients in the same warehouse.', 'Frequent stock counts.'])),
          ('coll', 'How they connect', 'A concrete example.', P('With <a href="/en/stokka-connection/">Stokka Connection</a> the ERP holds items, prices and invoices; Stokka WMS holds stock, locations and shipments. Items, stock, sales orders, draft delivery notes and returns pass between them. If you only need the warehouse, Stokka also works on its own and connects to other ERPs through APIs and webhooks.')),
          ('limiti', 'What to remember', 'Choices to make at the start.', li(['Decide who owns items, stock and lots.', 'Start from one flow (for example receiving) and then extend.', 'Run a trial with your own data before going live.']))],
  'faq': [('Is the ERP warehouse module enough?', 'If you only need stock per item, yes. If you want locations, guided picking and handhelds, a linked WMS is better.'), ('Does TiTechERP have a warehouse?', 'Yes, the warehouse module is ready; for the operational side it connects to Stokka WMS through Stokka Connection.'), ('Can I use Stokka with another ERP?', 'Yes. Stokka has APIs and webhooks and connects to other systems; feasibility is assessed case by case.')],
  'rel': ['conn', 'excel', 'prod']},
 {'it': 'gestionale-per-pmi-novara', 'slug': 'management-software-for-smes-novara',
  'title': 'Management software for small businesses in Novara: what to ask your supplier',
  'desc': 'Looking for management software for your business in Novara or eastern Piedmont? What to assess, why who follows you matters, and how ours, developed in Novara, works.',
  'kw': 'management software Novara, ERP Novara, business software Novara, ERP for small business Italy', 'min': 5,
  'lead': 'For a small business, management software is also a matter of proximity: who answers, how fast, whether they can come to your premises. Here is what to look at, with our case in Novara.',
  'take': [('Who follows you matters.', 'Start-up and support weigh as much as the software.'), ('Proximity is not a detail.', 'A visit to your premises changes the start.'), ('You need a trial.', 'Try it with your data, not with a generic demo.'), ('Start from one flow.', 'Add the rest later.')],
  'sec': [('chiedere', 'What to ask a supplier', 'Six questions.', li(['Who develops and who gives support: the same person or a reseller?', 'Which Italian parts are ready (chart of accounts, e-invoicing, withholding tax)?', 'How do I bring in Excel data and can I do a dry run?', 'Does it connect to the warehouse and other programs?', 'Where is the data and who makes the backups?', 'How do I leave and export my data?'])),
          ('noi', 'How we work in Novara', 'Our case.', P('We develop TiTechERP and follow it ourselves, in Novara: whoever writes the code is whoever answers. We offer it with a monthly fee and a 14-day free trial. We can work remotely or at your premises, depending on your needs; travel, if needed, is listed in the quote.', 'We do not show you client names to convince you: ask for a demo and judge it yourself.')),
          ('stato', 'What is ready today', 'Plainly.', P('Accounting, sales, purchasing, warehouse and manufacturing are the core of the system; e-invoicing and the bank connection are still in testing, and the more delicate tax parts must be confirmed with your accountant. You will find the status of each feature on the ' + FN + ' page.')),
          ('avvio', 'How to start', 'Four steps.', li(['A conversation about your flows.', 'A 14-day trial with your data.', 'A gradual start, one flow at a time.', 'Direct support.']))],
  'faq': [('Are you based in Novara?', 'Yes, TiTech Digital is based in Novara and follows clients directly, remotely or at their premises.'), ('Can I try it before deciding?', 'Yes, with a 14-day free trial.'), ('Do you work outside Novara?', 'Yes, we also work remotely; if we need to come to your premises, travel is listed in the quote.')],
  'rel': ['semplice', 'costo', 'excel']},
 {'it': 'come-scegliere-un-gestionale-per-pmi-checklist', 'slug': 'how-to-choose-management-software-for-smes-checklist',
  'title': 'How to choose management software for a small business: a 10-question checklist',
  'desc': 'A 10-question checklist for choosing management software: flows, Italian parts, integrations, data, support, costs and trial. To use with any supplier.',
  'kw': 'how to choose management software, choose ERP small business, ERP checklist, best software for small business', 'min': 7,
  'lead': 'There is no "best management software": there is the one that covers your flows with a sustainable cost and support. This checklist helps you compare any proposal, ours included.',
  'take': [('Start from your flows.', 'List what you do every day before looking at features.'), ('Ask for the real status.', 'Ready, in testing or promised?'), ('Try it with your data.', 'A generic demo is not enough.'), ('Look at the total cost.', 'Not just the fee.')],
  'sec': [('flussi', 'Flows and features', 'Questions 1-3.', li(['<strong>1.</strong> What are the five flows you run every day? Does the program cover them without changing how you work?', '<strong>2.</strong> Which features are ready, which in testing and which only announced?', '<strong>3.</strong> Is there a simple mode for people who are not experts?'])),
          ('italia', 'Italian parts and data', 'Questions 4-6.', li(['<strong>4.</strong> Chart of accounts, e-invoicing, withholding tax, F24: what has already been checked with an accountant?', '<strong>5.</strong> How do I bring in items, customers and stock from Excel, and can I do a dry run?', '<strong>6.</strong> How do I export my data if I change supplier?'])),
          ('colleg', 'Links and security', 'Questions 7-8.', li(['<strong>7.</strong> Does it connect to the warehouse, the online store, the bank?', '<strong>8.</strong> Where is the data, who makes the backups and how is access managed?'])),
          ('costi', 'Costs and support', 'Questions 9-10.', li(['<strong>9.</strong> What affects the cost: users, modules, integrations, start-up, support? See <a href="/en/blog/how-much-does-an-erp-cost/">what affects the price</a>.', '<strong>10.</strong> Who follows me after the start, and can I try it before committing?'])),
          ('noi', 'How we answer', 'For TiTechERP.', P('You will find the status of each feature on the ' + FN + ' page. TiTechERP is offered with a monthly fee and a 14-day free trial, and we develop and follow it ourselves in Novara.'))],
  'faq': [('What is the best management software for a small business?', 'It depends on your flows: the one that covers your daily activities, with verified Italian parts and nearby support.'), ('How long does it take to choose?', 'A few weeks: a trial with your own data is worth more than many demos.'), ('Is cloud management software better?', 'Often yes, for access and backups; ask where the data is and how it is exported.')],
  'rel': ['erp', 'cloud', 'excel']},
]


def build(a):
    t = open(TPL, encoding='utf-8').read()
    it_url = '%s/blog/%s/' % (BASE, a['it'])
    url = '%s/en/blog/%s/' % (BASE, a['slug'])
    old = '%s/en/blog/%s/' % (BASE, OLD_EN)
    e = html.escape
    t = re.sub(r'<title>.*?</title>', '<title>%s</title>' % e(a['title']), t, count=1)
    for pat in (r'(<meta name="description" content=")', r'(<meta property="og:description" content=")'):
        t = re.sub(pat + r'[^"]*"', lambda m: m.group(1) + e(a['desc']) + '"', t, count=1)
    t = re.sub(r'(<meta property="og:title" content=")[^"]*"', lambda m: m.group(1) + e(a['title']) + '"', t, count=1)
    t = t.replace('https://erp.titechdigital.it/blog/cose-un-erp-guida-pmi/', it_url).replace(old, url)
    t = t.replace('href="/blog/cose-un-erp-guida-pmi/" hreflang="it"', 'href="/blog/%s/" hreflang="it"' % a['it'])
    t = re.sub(r'(article:published_time" content=")[^"]*"', r'\g<1>%s"' % b.DATE, t)
    t = re.sub(r'(article:modified_time" content=")[^"]*"', r'\g<1>%s"' % b.DATE, t)
    m = re.search(r'<script type="application/ld\+json">\n(.*?)\n</script>', t, re.S)
    d = json.loads(m.group(1))
    for n in d['@graph']:
        ty = n['@type']
        if ty == 'BreadcrumbList': n['itemListElement'][2]['name'] = a['title']; n['itemListElement'][2]['item'] = url
        elif ty == 'BlogPosting': n.update(headline=a['title'], description=a['desc'], keywords=a['kw'], datePublished=b.DATE, dateModified=b.DATE)
        elif ty == 'WebPage': n.update(name=a['title'], description=a['desc'], datePublished=b.DATE, dateModified=b.DATE)
        elif ty == 'FAQPage':
            n['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': re.sub(r'<[^>]+>', '', an)}} for q, an in a['faq']]
    t = t[:m.start(1)] + json.dumps(d, ensure_ascii=False, indent=2) + t[m.end(1):]
    t = re.sub(r'(<li aria-current="page">).*?(</li>)', lambda m: m.group(1) + e(a['title']) + m.group(2), t, count=1)
    t = re.sub(r'(<h1 class="m-text-3 head__title">).*?(<span class="m-dot")', lambda m: m.group(1) + e(a['title']) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<p class="m-text-5 head__lead">).*?(</p>)', lambda m: m.group(1) + e(a['lead']) + m.group(2), t, count=1, flags=re.S)
    t = re.sub(r'(<span class="byline__role">)[^<]*', r'\g<1>Novara · %d min read' % a['min'], t)
    t = re.sub(r'(<time class="byline__date" datetime=")[^"]*(">)[^<]*', r'\g<1>%s\g<2>Updated %s' % (b.DATE, DATE_EN), t)
    tk = ''.join('        <li><strong>%s</strong> %s</li>\n' % (e(x), e(y)) for x, y in a['take'])
    t = re.sub(r'(<aside class="takeaways".*?<ul>\n).*?(      </ul>)', lambda m: m.group(1) + tk + m.group(2), t, count=1, flags=re.S)
    toc = ''.join('        <li><a href="#%s"><span class="toc__num">%02d</span><span>%s</span></a></li>\n' % (s[0], i + 1, e(s[1])) for i, s in enumerate(a['sec']))
    t = re.sub(r'(<nav class="toc" aria-label="On this page">\n      <ol>\n).*?(      </ol>)', lambda m: m.group(1) + toc + m.group(2), t, count=1, flags=re.S)
    secs = ''.join('    <section class="sect" id="%s" aria-labelledby="%s-title">\n      <div class="sect__top"><h2 class="m-text-4" id="%s-title">%s</h2><p class="m-text">%s</p></div>\n      <div class="prose">\n        %s\n      </div>\n    </section>\n' % (s[0], s[0], s[0], e(s[1]), e(s[2]), s[3]) for s in a['sec'])
    i = t.index('    <section class="sect" id="', t.index('<nav class="toc"')); j = t.index('    <section class="sect" id="faq"')
    t = t[:i] + secs + t[j:]
    faq = ''.join('        <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>\n' % (e(q), an) for q, an in a['faq'])
    t = re.sub(r'(<div class="faq">\n).*?(      </div>)', lambda m: m.group(1) + faq + m.group(2), t, count=1, flags=re.S)
    cards = ''.join('        <article class="card card--link"><h3 class="card__title"><a href="%s">%s</a></h3><p class="card__text">%s</p></article>\n' % (REL[k][0], e(REL[k][1]), e(REL[k][2])) for k in a['rel'])
    t = re.sub(r'(<div class="cards">\n).*?(      </div>)', lambda m: m.group(1) + cards + m.group(2), t, count=1, flags=re.S)
    out = os.path.join(ROOT, 'en', 'blog', a['slug']); os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(t)
    # Italian twin: hreflang en + language switch
    ip = os.path.join(ROOT, 'blog', a['it'], 'index.html')
    s = open(ip, encoding='utf-8').read()
    s = s.replace('href="/en/blog/" hreflang="en"', 'href="/en/blog/%s/" hreflang="en"' % a['slug'])
    if 'hreflang="en" href="%s"' % url not in s:
        s = s.replace('<link rel="alternate" hreflang="x-default"', '<link rel="alternate" hreflang="en" href="%s">\n<link rel="alternate" hreflang="x-default"' % url, 1)
    open(ip, 'w', encoding='utf-8').write(s)
    print('wrote erp-site/en/blog/%s/' % a['slug'])


if __name__ == '__main__':
    for a in E: build(a)
