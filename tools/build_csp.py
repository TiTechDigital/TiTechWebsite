"""Builds the Content-Security-Policy header from the pages and writes it into vercel.json.

Inline scripts are allowed by their SHA-256 hash (no 'unsafe-inline' for scripts), so this must run again whenever an
inline script changes or a new one is added. `python tools/build_csp.py` rewrites vercel.json; `--check` only verifies it.
"""
import base64, glob, hashlib, json, os, re, sys

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
SKIP = ('/node_modules/', '/.git/')


def hashes():
	found = set()
	for f in glob.glob(ROOT + '/**/*.html', recursive=True):
		if any(x in f.replace(os.sep, '/') for x in SKIP):
			continue
		text = open(f, encoding='utf-8', errors='ignore').read()
		for m in re.finditer(r'<script\b([^>]*)>(.*?)</script>', text, re.S | re.I):
			attrs, body = m.group(1), m.group(2)
			if 'src=' in attrs or 'application/ld+json' in attrs or not body.strip():
				continue
			found.add('sha256-' + base64.b64encode(hashlib.sha256(body.encode('utf-8')).digest()).decode())
	return sorted(found)


def policy():
	scripts = ["'self'"] + ["'%s'" % h for h in hashes()] + [
		'https://cdn.jsdelivr.net', 'https://www.googletagmanager.com', 'https://titechwebsite-chatbot-2jso.onrender.com']
	parts = [
		"default-src 'self'",
		'script-src ' + ' '.join(scripts),
		"style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
		"font-src 'self' https://fonts.gstatic.com data:",
		"img-src 'self' data: https://images.unsplash.com https://www.google-analytics.com https://www.googletagmanager.com https://*.google-analytics.com",
		"connect-src 'self' https://titechwebsite-chatbot-2jso.onrender.com https://*.google-analytics.com https://*.analytics.google.com https://www.googletagmanager.com",
		"media-src 'self'",
		"frame-src 'none'",
		"object-src 'none'",
		"base-uri 'self'",
		"form-action 'self'",
		"frame-ancestors 'none'",
		'upgrade-insecure-requests',
	]
	return '; '.join(parts)


def main():
	path = os.path.join(ROOT, 'vercel.json')
	raw = open(path, encoding='utf-8').read()
	data = json.loads(raw)
	value = policy()
	for rule in data['headers']:
		if rule['source'] == '/(.*)':
			rule['headers'] = [h for h in rule['headers'] if h['key'] != 'Content-Security-Policy']
			rule['headers'].append({'key': 'Content-Security-Policy', 'value': value})
			break
	else:
		raise SystemExit('no catch-all header rule in vercel.json')
	out = json.dumps(data, indent=2, ensure_ascii=False) + '\n'
	if '--check' in sys.argv:
		if out != raw:
			raise SystemExit('vercel.json is out of date: run python tools/build_csp.py')
		print('CSP up to date (%d script hashes)' % len(hashes()))
		return
	open(path, 'w', encoding='utf-8').write(out)
	print('CSP written: %d script hashes, %d characters' % (len(hashes()), len(value)))


if __name__ == '__main__':
	main()
