"""Shared shell for the Stokka landing pages under /stokka/ (Italian only).

Reuses head, header and footer of /stokka/ so the pages look and behave like the
rest of the site. Content is passed in as HTML blocks built with the helpers below.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.titechdigital.it'
DATE = '2026-12-10'

_src = open(os.path.join(ROOT, 'stokka', 'index.html'), encoding='utf-8').read()
_head = _src[:_src.index('</head>')]
_nav = _src[_src.index('<body>'):_src.index('<main id="main">')]
_footer = _src[_src.index('<footer id="footer"'):]


def esc(t):
    return html.escape(t, quote=True)


def strip_tags(t):
    return re.sub(r'<[^>]+>', '', t)


def tiles(items):
    return '<div class="tiles">\n' + '\n'.join(
        '  <article class="tile"><h3>%s</h3><p>%s</p></article>' % (esc(t), d) for t, d in items) + '\n</div>'


def checks(items):
    return '<ul class="checks">\n' + '\n'.join('  <li><strong>%s</strong><span>%s</span></li>' % (esc(t), d) for t, d in items) + '\n</ul>'


def steps(items):
    return '<div class="steps">\n' + '\n'.join(
        '  <div class="step">\n    <h3 class="m-text-7">%s</h3>\n    <p class="m-text">%s</p>\n  </div>' % (esc(t), d) for t, d in items) + '\n</div>'


def facts(items):
    return '<ul class="facts">\n' + '\n'.join(
        '  <li><span class="facts__num">%s</span><span class="facts__label">%s</span></li>' % (n, esc(l)) for n, l in items) + '\n</ul>'


def table(caption, head, rows):
    out = ['<div class="table-wrap">', '  <table class="table">', '    <caption>%s</caption>' % esc(caption), '    <thead>',
           '      <tr>' + ''.join('<th scope="col">%s</th>' % esc(h) for h in head) + '</tr>', '    </thead>', '    <tbody>']
    for r in rows:
        out.append('      <tr><th scope="row">%s</th>' % esc(r[0]) + ''.join('<td>%s</td>' % c for c in r[1:]) + '</tr>')
    out += ['    </tbody>', '  </table>', '</div>']
    return '\n'.join(out)


def prose(*paras):
    return '<div class="prose">\n' + '\n'.join('  <p>%s</p>' % p for p in paras) + '\n</div>'


def cards(items):
    return '<div class="cards">\n' + '\n'.join(
        '  <article class="card card--link"><h3 class="card__title"><a href="%s">%s</a></h3><p class="card__text">%s</p></article>' % (u, esc(t), esc(d))
        for u, t, d in items) + '\n</div>'


def section(sid, title, *blocks, lead=None):
    top = '<div class="sect__top"><h2 class="m-text-4" id="%s-title">%s</h2>%s</div>' % (sid, esc(title), ('<p class="m-text">%s</p>' % lead) if lead else '')
    return '<section class="sect" id="%s" aria-labelledby="%s-title">\n%s\n%s\n</section>' % (sid, sid, top, '\n'.join(blocks))


def build(page):
    url = '%s/stokka/%s/' % (SITE, page['slug'])
    title = page['title']
    desc = page['description']
    head = re.sub(r'<title>.*?</title>', '<title>%s</title>' % esc(title), _head)
    head = re.sub(r'(<meta name="description" content=")[^"]*(")', r'\g<1>%s\g<2>' % esc(desc), head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*(")', r'\g<1>%s\g<2>' % esc(title), head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*(")', r'\g<1>%s\g<2>' % esc(desc), head)
    head = head.replace('https://www.titechdigital.it/stokka/"', url + '"')
    head = re.sub(r'\s*<link rel="alternate" hreflang="[^"]*"[^>]*>', '', head)
    head = head.replace('<link rel="icon" href="/favicon.ico"',
                        '<link rel="alternate" hreflang="it-IT" href="%s">\n<link rel="alternate" hreflang="x-default" href="%s">\n<link rel="icon" href="/favicon.ico"' % (url, url), 1)
    graph = [
        {'@type': 'Organization', '@id': SITE + '/#organization', 'name': 'TiTech Digital', 'url': SITE + '/',
         'logo': SITE + '/assets/img/logo-512x512.png', 'email': 'info@titechdigital.it', 'telephone': '+39 350 9205365',
         'address': {'@type': 'PostalAddress', 'addressLocality': 'Novara', 'addressCountry': 'IT'}},
        {'@type': 'BreadcrumbList', '@id': url + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Stokka WMS', 'item': SITE + '/stokka/'},
            {'@type': 'ListItem', 'position': 3, 'name': page['h1'], 'item': url}]},
        {'@type': 'WebPage', '@id': url + '#webpage', 'url': url, 'name': title, 'inLanguage': 'it-IT', 'description': desc,
         'datePublished': DATE, 'dateModified': DATE, 'breadcrumb': {'@id': url + '#breadcrumb'},
         'publisher': {'@id': SITE + '/#organization'}},
    ]
    if page.get('software'):
        graph.append({'@type': 'SoftwareApplication', '@id': SITE + '/stokka/#software', 'name': 'Stokka WMS', 'applicationCategory': 'BusinessApplication',
                      'operatingSystem': 'Web', 'url': SITE + '/stokka/', 'author': {'@id': SITE + '/#organization'}})
        graph[2]['about'] = {'@id': SITE + '/stokka/#software'}
    if page.get('faq'):
        graph.append({'@type': 'FAQPage', '@id': url + '#faq', 'isPartOf': {'@id': url + '#webpage'}, 'inLanguage': 'it-IT',
                      'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}} for q, a in page['faq']]})
    ld = '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2) + '\n</script>\n</head>\n'
    body = '\n\n'.join(page['sections'])
    if page.get('faq'):
        body += '\n\n' + section('faq', 'Domande frequenti', '<div class="faq">\n' + '\n'.join(
            '  <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>' % (esc(q), a)
            for q, a in page['faq']) + '\n</div>')
    if page.get('related'):
        body += '\n\n' + section('correlati', 'Continua a leggere', cards(page['related']))
    main = '''<main id="main">
  <div class="shell page stokka-page">
    <nav aria-label="Percorso"><ol class="crumbs"><li><a href="/">Home</a></li><li><a href="/stokka/">Stokka WMS</a></li><li aria-current="page">%(h1)s</li></ol></nav>

    <div class="head">
      <p class="m-eyebrow">%(eyebrow)s</p>
      <h1 class="m-text-3 head__title">%(h1)s<span class="m-dot" aria-hidden="true"></span></h1>
      <p class="m-text-5 head__lead">%(lead)s</p>
      <div class="head__actions">
        <a class="m-btn" href="/contatti/"><span>Parliamo del tuo magazzino</span></a>
        <a class="m-link" href="/stokka/"><span class="m-link__label">Che cos'è Stokka</span></a>
      </div>
    </div>

%(body)s

    <section class="sect" aria-labelledby="cta-title">
      <div class="cta">
        <h2 class="m-text-4 cta__title" id="cta-title">Mostraci il tuo magazzino<span class="m-dot" aria-hidden="true"></span></h2>
        <p class="m-text">Dicci quanti articoli e ubicazioni hai e che gestionale usi. Ti rispondiamo con una prima valutazione, senza impegno.</p>
        <div class="cta__actions">
          <a class="m-btn-2" href="/contatti/"><span>Scrivi a TiTech</span></a>
          <a class="m-link" href="/stokka/wms-novara/" style="color:inherit"><span class="m-link__label">WMS a Novara</span></a>
        </div>
      </div>
    </section>
  </div>
</main>
''' % {'h1': esc(page['h1']), 'eyebrow': esc(page['eyebrow']), 'lead': esc(page['lead']), 'body': body}
    out = os.path.join(ROOT, 'stokka', page['slug'])
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, 'index.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(head + ld + _nav + main + _footer)
    words = len(re.sub(r'<[^>]+>', ' ', main).split())
    print('wrote stokka/%s/index.html (%d words)' % (page['slug'], words))
