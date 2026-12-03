# -*- coding: utf-8 -*-
"""A "trusted hosting partners" band with the Vercel, Cloudflare and Supabase marks (Simple Icons paths, drawn in one colour).
Marks belong to their owners. insert(page, lang, before=...) puts the band in the page once (it replaces an older copy)."""
import re
MARK = '<!-- infra-strip -->'
PATHS = {'Vercel': 'm12 1.608 12 20.784H0Z', 'Cloudflare': 'M16.5088 16.8447c.1475-.5068.0908-.9707-.1553-1.3154-.2246-.3164-.6045-.499-1.0615-.5205l-8.6592-.1123a.1559.1559 0 0 1-.1333-.0713c-.0283-.042-.0351-.0986-.021-.1553.0278-.084.1123-.1484.2036-.1562l8.7359-.1123c1.0351-.0489 2.1601-.8868 2.5537-1.9136l.499-1.3013c.0215-.0561.0293-.1128.0147-.168-.5625-2.5463-2.835-4.4453-5.5499-4.4453-2.5039 0-4.6284 1.6177-5.3876 3.8614-.4927-.3658-1.1187-.5625-1.794-.499-1.2026.119-2.1665 1.083-2.2861 2.2856-.0283.31-.0069.6128.0635.894C1.5683 13.171 0 14.7754 0 16.752c0 .1748.0142.3515.0352.5273.0141.083.0844.1475.1689.1475h15.9814c.0909 0 .1758-.0645.2032-.1553l.12-.4268zm2.7568-5.5634c-.0771 0-.1611 0-.2383.0112-.0566 0-.1054.0415-.127.0976l-.3378 1.1744c-.1475.5068-.0918.9707.1543 1.3164.2256.3164.6055.498 1.0625.5195l1.8437.1133c.0557 0 .1055.0263.1329.0703.0283.043.0351.1074.0214.1562-.0283.084-.1132.1485-.204.1553l-1.921.1123c-1.041.0488-2.1582.8867-2.5527 1.914l-.1406.3585c-.0283.0713.0215.1416.0986.1416h6.5977c.0771 0 .1474-.0489.169-.126.1122-.4082.1757-.837.1757-1.2803 0-2.6025-2.125-4.727-4.7344-4.727', 'Supabase': 'M11.9 1.036c-.015-.986-1.26-1.41-1.874-.637L.764 12.05C-.33 13.427.65 15.455 2.409 15.455h9.579l.113 7.51c.014.985 1.259 1.408 1.873.636l9.262-11.653c1.093-1.375.113-3.403-1.645-3.403h-9.642z'}
TEXT = {
    'it': ('Partner di hosting affidabili', 'I nostri siti e i nostri servizi girano su infrastrutture di cui ci si può fidare.', 'Marchi dei rispettivi proprietari.'),
    'en': ('Trusted hosting partners', 'Our sites and services run on infrastructure you can rely on.', 'Trademarks of their respective owners.'),
    'sq': ('Partnerë hosting të besueshëm', 'Faqet dhe shërbimet tona punojnë mbi infrastruktura të besueshme.', 'Markat u përkasin pronarëve të tyre.'),
}
CSS = (".infra{max-width:1100px;margin:32px auto;padding:26px var(--space-1,24px);border:1px solid color-mix(in srgb,currentColor 20%,transparent);border-radius:22px;background:color-mix(in srgb,currentColor 5%,transparent);text-align:center;color:inherit}"
       ".infra__t{margin:0;font-size:15px;font-weight:700;letter-spacing:.12em;text-transform:uppercase}"
       ".infra__s{margin:8px 0 0;font-size:15px;opacity:.78}"
       ".infra__l{list-style:none;margin:20px 0 0;padding:0;display:flex;flex-wrap:wrap;justify-content:center;align-items:center;gap:18px 44px}"
       ".infra__l li{display:flex;align-items:center;gap:10px;font-weight:700;font-size:22px;letter-spacing:-.01em}"
       ".infra__l svg{width:28px;height:28px;flex:none}"
       ".infra__n{margin:16px 0 0;font-size:12px;opacity:.5}"
       "@media (max-width:520px){.infra{margin:24px 16px;padding:22px 16px}.infra__l{gap:14px 28px}.infra__l li{font-size:19px}}")
OLD = re.compile(re.escape(MARK) + r'<section class="infra".*?</section>\n', re.S)

def html(lang='it'):
    t, s, n = TEXT.get(lang, TEXT['en'])
    items = ''.join('<li><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="%s"/></svg><span>%s</span></li>' % (p, name) for name, p in PATHS.items())
    return (MARK + '<section class="infra" aria-labelledby="infra-title"><style>' + CSS + '</style><h2 class="infra__t" id="infra-title">' + t + '</h2><p class="infra__s">' + s + '</p>'
            '<ul class="infra__l">' + items + '</ul><p class="infra__n">' + n + '</p></section>\n')

def insert(page, lang, before=('<section id="statement"', '<aside class="takeaways"', '</main>')):
    """Puts the band before the first of the `before` markers found (the first screen of a home page, the start of a page's content)."""
    page = OLD.sub('', page)
    for m in before:
        i = page.find(m)
        if i != -1:
            return page[:i] + html(lang) + page[i:]
    return page
