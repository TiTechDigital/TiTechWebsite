# -*- coding: utf-8 -*-
"""Gives the sector and city articles a crawl path from pages Google already indexes.

Search Console showed 51 articles never crawled: each was linked only from /blog/ and from a sibling in a ring, never from a hub.
This script adds (idempotently, marker comments) a block of links to:
  - the four city pages (/novara/, /milano/, /como/, /vercelli/): "websites by sector in <city>" in their local grid;
  - the three sector hubs and /servizi/siti-web/: a "guides by profession" section of tiles.
Run: python tools/add_hub_links.py
"""
import html
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MARK = '<!-- hub-links -->'

CITIES = {'novara': 'Novara', 'milano': 'Milano', 'como': 'Como', 'vercelli': 'Vercelli'}
# city article family -> label
FAMILIES = [('dentista', 'Dentisti'), ('agenzie-immobiliari', 'Agenzie immobiliari'), ('studio-dentistico', None), ('idraulico-elettricista', 'Idraulici ed elettricisti'),
            ('parrucchiere-estetista', 'Parrucchieri ed estetiste'), ('fisioterapista', 'Fisioterapisti'), ('veterinario', 'Veterinari'),
            ('autofficina-carrozzeria', 'Autofficine e carrozzerie'), ('architetto-geometra', 'Architetti e geometri'), ('palestra', 'Palestre'),
            ('fotografo-wedding-planner', 'Fotografi e wedding planner'), ('azienda-artigiana', 'Aziende artigiane')]
HUBS = {
    'settori/professionisti': ['studio-dentistico', 'studio-legale-commercialista', 'notaio-geometra-architetto-ingegnere', 'fisioterapista-osteopata-psicologo', 'veterinario', 'agenzie-immobiliari'],
    'settori/ristorazione': ['per-ristoranti', 'hotel-ristoranti-lago-di-como', 'aziende-agroalimentari'],
    'settori/artigianato': ['aziende-artigiane-manifatturiere', 'aziende-agroalimentari', 'idraulico-elettricista-impresa-edile', 'autofficina-carrozzeria-gommista', 'estetista-parrucchiere-centro-benessere', 'palestra', 'agenzia-viaggi-fotografo-wedding-planner'],
    'servizi/siti-web': ['per-ristoranti', 'per-professionisti', 'per-piccole-imprese', 'studio-dentistico', 'studio-legale-commercialista', 'agenzie-immobiliari', 'estetista-parrucchiere-centro-benessere',
                         'idraulico-elettricista-impresa-edile', 'fisioterapista-osteopata-psicologo', 'veterinario', 'autofficina-carrozzeria-gommista', 'palestra', 'aziende-artigiane-manifatturiere'],
}

# English twins: same section (parity with the Italian pages), linking the English articles that exist
EN_HUBS = {
    'en/industries/professional-services': ['website-for-professionals'],
    'en/industries/restaurants': ['website-for-restaurants'],
    'en/industries/craft-manufacturing': ['website-for-small-businesses'],
    'en/services/website-design': ['website-for-restaurants', 'website-for-professionals', 'website-for-small-businesses', 'website-or-social-media'],
}


def read(p):
    return open(os.path.join(ROOT, p), encoding='utf-8').read()


def write(p, s):
    open(os.path.join(ROOT, p), 'w', encoding='utf-8', newline='\n').write(s)


def meta(slug):
    """(title, description) of an article, from its own head."""
    s = read('blog/sito-web-%s/index.html' % slug)
    t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S)
    d = re.search(r'<meta name="description" content="([^"]*)"', s)
    title = re.sub(r'<[^>]+>', '', t.group(1)).strip() if t else slug
    title = re.sub(r'\s+', ' ', html.unescape(title)).rstrip('.')
    return title, html.unescape(d.group(1)) if d else ''


def exists(slug):
    return os.path.exists(os.path.join(ROOT, 'blog/sito-web-%s/index.html' % slug))


def city_block(city):
    items = []
    for fam, label in FAMILIES:
        slug = '%s-%s' % (fam, city)
        if label and exists(slug):
            items.append('<li><a href="/blog/sito-web-%s/">%s a %s</a></li>' % (slug, label, CITIES[city]))
    if not items:
        return ''
    return ('    %s\n    <article class="local__item">\n      <h3>Siti web per settore a %s</h3>\n'
            '      <p>Guide scritte per chi lavora a %s: cosa deve contenere il sito di ciascun mestiere, come farsi trovare su Google in zona e quanto tempo richiede metterlo online.</p>\n'
            '      <ul class="local__links">%s</ul>\n    </article>\n' % (MARK, CITIES[city], CITIES[city], ''.join(items)))


def en_section(slugs):
    tiles = []
    for slug in slugs:
        t = read('en/blog/%s/index.html' % slug)
        h = re.search(r'<h1[^>]*>(.*?)</h1>', t, re.S); d = re.search(r'<meta name="description" content="([^"]*)"', t)
        title = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h.group(1)))).strip().rstrip('.')
        desc = html.unescape(d.group(1)) if d else ''
        desc = desc if len(desc) <= 150 else desc[:147].rsplit(' ', 1)[0] + '…'
        tiles.append('        <article class="tile">\n          <h3><a href="/en/blog/%s/">%s</a></h3>\n          <p>%s</p>\n        </article>' % (slug, html.escape(title, quote=False), html.escape(desc, quote=False)))
    return ('    %s\n    <section class="sect" aria-labelledby="guide-title">\n      <div class="sect__top">\n        <h2 class="m-text-4" id="guide-title">Guides by sector</h2>\n'
            '        <p class="m-text">What to put online, what to avoid and how to be found.</p>\n      </div>\n      <div class="tiles">\n%s\n      </div>\n    </section>\n\n' % (MARK, '\n'.join(tiles)))


def hub_section(slugs, heading='Guide per professione', lead='Una guida per ogni mestiere: cosa mettere online, cosa evitare e come farsi trovare.'):
    tiles = []
    for slug in slugs:
        if not exists(slug):
            continue
        title, desc = meta(slug)
        desc = desc if len(desc) <= 150 else desc[:147].rsplit(' ', 1)[0] + '…'
        tiles.append('        <article class="tile">\n          <h3><a href="/blog/sito-web-%s/">%s</a></h3>\n          <p>%s</p>\n        </article>' % (slug, html.escape(title, quote=False), html.escape(desc, quote=False)))
    return ('    %s\n    <section class="sect" aria-labelledby="guide-title">\n      <div class="sect__top">\n        <h2 class="m-text-4" id="guide-title">%s</h2>\n'
            '        <p class="m-text">%s</p>\n      </div>\n      <div class="tiles">\n%s\n      </div>\n    </section>\n\n' % (MARK, heading, lead, '\n'.join(tiles)))


def main():
    for city in CITIES:
        p = '%s/index.html' % city
        s = read(p)
        if MARK in s:
            continue
        block = city_block(city)
        if not block:
            continue
        if '<div class="local__grid">' in s:  # Novara: its own local grid
            i = s.index('<div class="local__grid">')
            end = s.index('\n  </div>', s.rindex('</article>', i, s.index('</section>', i)))
            s = s[:end] + '\n' + block.rstrip('\n') + s[end:]
        else:  # the other city pages: a section of tiles before "related"
            slugs = ['%s-%s' % (fam, city) for fam, label in FAMILIES if label and exists('%s-%s' % (fam, city))]
            i = s.index('    <section class="sect" aria-labelledby="correlati-title">')
            s = s[:i] + hub_section(slugs, 'Siti web per settore a %s' % CITIES[city], 'Guide scritte per chi lavora a %s: cosa mettere online, come farsi trovare in zona e quanto tempo serve.' % CITIES[city]) + s[i:]
        write(p, s)
        print('city', city)
    for hub, slugs in HUBS.items():
        p = '%s/index.html' % hub
        s = read(p)
        if MARK in s:
            continue
        i = s.index('    <section class="sect" aria-labelledby="correlati-title">')
        s = s[:i] + hub_section(slugs) + s[i:]
        write(p, s)
        print('hub', hub)
    for hub, slugs in EN_HUBS.items():
        p = '%s/index.html' % hub
        s = read(p)
        if MARK in s:
            continue
        i = s.index('<section class="sect" aria-labelledby="correlati-title">')
        i = s.rindex('\n', 0, i) + 1  # start of that line (the English pages are not indented)
        s = s[:i] + en_section(slugs) + s[i:]
        write(p, s)
        print('en hub', hub)


if __name__ == '__main__':
    main()
