"""Tells Bing and the other IndexNow search engines which pages are new or changed.

  python tools/indexnow.py --all              every URL in the sitemap(s)
  python tools/indexnow.py --since <git-ref>  the pages whose file changed since that commit
  add --dry-run to print what would be sent without sending it.

The key is public by design: it is the name of the text file at the root of each site (/<key>.txt).
"""
import json, os, re, subprocess, sys, urllib.request

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
KEY = open(os.path.join(ROOT, 'tools', 'indexnow.key')).read().strip() if os.path.exists(os.path.join(ROOT, 'tools', 'indexnow.key')) else 'none'
# (host, folder inside the repository that is the site root, sitemap)
SITES = [('www.titechdigital.it', ''), ('erp.titechdigital.it', 'erp-site')]
ENDPOINT = 'https://api.indexnow.org/IndexNow'


def urls_from_sitemap(host, folder):
	path = os.path.join(ROOT, folder, 'sitemap.xml')
	text = open(path, encoding='utf-8').read()
	return sorted(set(re.findall(r'<loc>(https://%s/[^<]*)</loc>' % re.escape(host), text)))


def url_for_file(host, folder, rel):
	"""blog/x/index.html -> https://host/blog/x/ ; returns None for files that are not pages."""
	prefix = folder + '/' if folder else ''
	if folder and not rel.startswith(prefix):
		return None
	inner = rel[len(prefix):]
	if inner.startswith(('_scheduled/', 'node_modules/', 'admin/')) or not inner.endswith('index.html'):
		return None
	return 'https://%s/%s' % (host, inner[: -len('index.html')])


def changed_files(since):
	for ref in (since, 'HEAD~1'):
		if not ref or set(ref) == {'0'}:
			continue
		out = subprocess.run(['git', 'diff', '--name-only', ref, 'HEAD'], cwd=ROOT, capture_output=True, text=True)
		if out.returncode == 0:
			return out.stdout.split()
	return []


def submit(host, urls, dry):
	urls = sorted(set(urls))[:10000]
	if not urls:
		print(host, ': nothing to send')
		return
	body = {'host': host, 'key': KEY, 'keyLocation': 'https://%s/%s.txt' % (host, KEY), 'urlList': urls}
	print(host, ':', len(urls), 'URL(s)', '(dry run)' if dry else '')
	if dry:
		print(json.dumps(body)[:300])
		return
	req = urllib.request.Request(ENDPOINT, data=json.dumps(body).encode(), headers={'Content-Type': 'application/json; charset=utf-8'})
	try:
		with urllib.request.urlopen(req, timeout=30) as r:
			print('  answer', r.status)
	except Exception as exc:  # a failed ping must never fail the build
		print('  not sent:', type(exc).__name__, getattr(exc, 'code', ''))


def main():
	dry = '--dry-run' in sys.argv
	if '--all' in sys.argv:
		for host, folder in SITES:
			submit(host, urls_from_sitemap(host, folder), dry)
		return
	since = sys.argv[sys.argv.index('--since') + 1] if '--since' in sys.argv else 'HEAD~1'
	files = changed_files(since)
	for host, folder in SITES:
		urls = [u for u in (url_for_file(host, folder, f) for f in files) if u]
		submit(host, urls, dry)


if __name__ == '__main__':
	main()
