"""Adds the FAQ block (visible section + FAQPage structured data) from tools/faq_extra.py to pages that have none.
Idempotent: a page that already has a FAQPage is left alone. Run after the page builders: python tools/apply_faq.py"""
import html, json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import faq_extra  # noqa: E402

HEAD = {'it': 'Domande frequenti', 'en': 'Frequently asked questions'}
INSERT_BEFORE = ('<section class="sect" id="correlati"', '<section class="sect" id="related"', '<section class="sect" aria-labelledby="cta-title"')


def section(pairs, lang):
	items = ''.join(
		'        <details class="faq__item"><summary class="m-text-7">%s<span class="faq__mark" aria-hidden="true"></span></summary><p class="m-text faq__answer">%s</p></details>\n'
		% (html.escape(q, quote=False), html.escape(a, quote=False)) for q, a in pairs)
	return ('    <section class="sect" id="faq" aria-labelledby="faq-title">\n      <div class="sect__top">\n        <h2 class="m-text-4" id="faq-title">%s</h2>\n      </div>\n'
		'      <div class="faq">\n%s      </div>\n    </section>\n\n') % (HEAD[lang], items)


def visible_pairs(text):
	"""Question and answer pairs of a FAQ block that is already on the page."""
	i = text.find('id="faq-title"')
	sec = None
	if i >= 0:
		start = text.rfind('<section', 0, i)
		sec = re.match(r'.*?</section>', text[start:], re.S)
	out = []
	for d in re.finditer(r'<details[^>]*>\s*<summary[^>]*>(.*?)</summary>\s*<p[^>]*>(.*?)</p>', sec.group(0) if sec else '', re.S):
		clean = lambda x: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', x))).strip()
		out.append((clean(d.group(1)), clean(d.group(2))))
	return out


def ensure_jsonld(path, lang, software=False):
	"""Pages that have no structured data at all get a basic graph: organisation, breadcrumb, webpage (and the product)."""
	text = open(path, encoding='utf-8').read()
	if 'ld+json' in text:
		return
	home = open(os.path.join(ROOT, 'index.html' if lang == 'it' else 'en/index.html'), encoding='utf-8').read()
	org = None
	for m in re.finditer(r'<script type="application/ld\+json">\s*(\{.*?\})\s*</script>', home, re.S):
		org = next((n for n in json.loads(m.group(1)).get('@graph', []) if n.get('@type') == 'Organization'), None)
		if org:
			break
	canon = re.search(r'rel="canonical" href="([^"]+)"', text).group(1)
	title = html.unescape(re.search(r'<title>(.*?)</title>', text, re.S).group(1)).strip()
	desc = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', text).group(1))
	crumbs = []
	nav = re.search(r'<ol class="crumbs">(.*?)</ol>', text, re.S)
	base = 'https://www.titechdigital.it'
	for li in re.finditer(r'<li[^>]*>(.*?)</li>', nav.group(1) if nav else '', re.S):
		a = re.search(r'<a href="([^"]+)"[^>]*>(.*?)</a>', li.group(1), re.S)
		label = re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', li.group(1)))).strip()
		crumbs.append((label, base + a.group(1) if a else canon))
	graph = [org] if org else []
	graph += [
		{'@type': 'BreadcrumbList', '@id': canon + '#breadcrumb', 'itemListElement': [
			{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]},
		{'@type': 'WebPage', '@id': canon + '#webpage', 'url': canon, 'name': title, 'description': desc,
			'inLanguage': 'it-IT' if lang == 'it' else 'en', 'breadcrumb': {'@id': canon + '#breadcrumb'}, 'publisher': {'@id': base + '/#organization'}}]
	if software:
		graph.append({'@type': 'SoftwareApplication', '@id': base + '/stokka/#software', 'name': 'Stokka WMS', 'applicationCategory': 'BusinessApplication',
			'operatingSystem': 'Web', 'url': base + '/stokka/', 'author': {'@id': base + '/#organization'}})
		graph[-2]['about'] = {'@id': base + '/stokka/#software'}
	block = '<script type="application/ld+json">\n' + json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=2) + '\n</script>\n'
	text = text.replace('</head>', block + '</head>', 1)
	open(path, 'w', encoding='utf-8').write(text)


NO_JSONLD = {'stokka': ('it', True), 'stokka/sicurezza': ('it', False), 'en/stokka': ('en', True), 'en/stokka/security': ('en', False)}


def apply(folder, pairs, lang):
	path = os.path.join(ROOT, folder, 'index.html') if folder else os.path.join(ROOT, 'index.html')
	if folder in NO_JSONLD:
		ensure_jsonld(path, *NO_JSONLD[folder])
	text = open(path, encoding='utf-8').read()
	if '"FAQPage"' in text:
		return 'skip'
	existing = 'id="faq"' in text or 'id="faq-title"' in text
	if existing:
		pairs = visible_pairs(text)  # the page already shows a FAQ: only the structured data is missing, and it must match what is visible
		if not pairs:
			return 'faq-unreadable'
	elif not any(m in text for m in INSERT_BEFORE) and '  </div>\n</main>' not in text:
		return 'no-anchor'
	m = re.search(r'(<script type="application/ld\+json">\s*)(\{.*?\})(\s*</script>)', text, re.S)
	if not m:
		return 'no-jsonld'
	data = json.loads(m.group(2))
	graph = data.get('@graph')
	if not isinstance(graph, list):
		return 'no-graph'
	canon = re.search(r'rel="canonical" href="([^"]+)"', text).group(1)
	web = next((n for n in graph if n.get('@type') == 'WebPage'), None)
	node = {'@type': 'FAQPage', '@id': canon + '#faq', 'inLanguage': 'it-IT' if lang == 'it' else 'en',
		'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in pairs]}
	if web and web.get('@id'):
		node['isPartOf'] = {'@id': web['@id']}
	graph.append(node)
	new_ld = m.group(1) + json.dumps(data, ensure_ascii=False, indent=2) + m.group(3)
	text = text[:m.start()] + new_ld + text[m.end():]
	if not existing:
		anchor = next((x for x in INSERT_BEFORE if x in text), None)
		pos = text.index(anchor) if anchor else text.rindex('  </div>\n</main>')
		text = text[:pos] + section(pairs, lang) + text[pos:]
	open(path, 'w', encoding='utf-8').write(text)
	return 'schema-only' if existing else 'added'


def main():
	results = {}
	for folder, (lang, software) in NO_JSONLD.items():
		if folder not in faq_extra.IT and folder not in faq_extra.EN:
			ensure_jsonld(os.path.join(ROOT, folder, 'index.html'), lang, software)
	for table, lang in ((faq_extra.IT, 'it'), (faq_extra.EN, 'en')):
		for folder, pairs in table.items():
			results[folder or '(home)'] = apply(folder, pairs, lang)
	bad = {k: v for k, v in results.items() if v not in ('added', 'skip', 'schema-only')}
	print('added', sum(v == 'added' for v in results.values()), '| schema only', sum(v == 'schema-only' for v in results.values()), '| already had one', sum(v == 'skip' for v in results.values()), '| problems', bad)


if __name__ == '__main__':
	main()
