/* Small, closable card that tells visitors they can register their domain with TiTech Domains.
   - Not a full-screen interstitial: a card in the bottom-left corner (a bottom card on phones), the page stays usable.
   - Appears once the visitor has been on the page a while or has scrolled, never on the domain, contact and legal pages.
   - Closing it (X, Esc, or using it) hides it for 30 days. It is shown at most once per visit.
   - Italian and English, from <html lang>. No prices, no promises: it only points to the service. */
(() => {
  'use strict';

  const lang = (document.documentElement.lang || 'it').slice(0, 2) === 'en' ? 'en' : 'it';
  const path = location.pathname.replace(/\/+$/, '') || '/';
  const SKIP = /^\/(en\/)?(domini|domains|contatti|contact|privacy|cookie|cookies|grazie|thank-you)(\/|$)/;
  if (SKIP.test(path + '/')) return;

  const KEY = 'td-domain-promo';
  const DAYS = 30;
  try {
    const until = Number(localStorage.getItem(KEY) || 0);
    if (until > Date.now()) return;
    if (sessionStorage.getItem(KEY)) return;
  } catch (e) { /* private mode: still show once per page view */ }

  const T = lang === 'en' ? {
    eyebrow: 'New · TiTech Domains',
    title: 'Your domain, in your name.',
    text: 'Search for a free name and register it in a few minutes: .it, .com, .eu, .al and more. You pay online and you are the holder.',
    placeholder: 'e.g. yourcompany',
    button: 'Search',
    more: 'Learn about the service',
    close: 'Close',
    label: 'Search for a domain',
    shop: 'https://domains.titechdigital.it/en',
    page: '/en/domains/',
  } : {
    eyebrow: 'Novità · TiTech Domains',
    title: 'Il tuo dominio, a tuo nome.',
    text: 'Cerca un nome libero e registralo in pochi minuti: .it, .com, .eu, .al e altri. Paghi online e il titolare sei tu.',
    placeholder: 'es. nomeazienda',
    button: 'Cerca',
    more: 'Scopri il servizio',
    close: 'Chiudi',
    label: 'Cerca un dominio',
    shop: 'https://domains.titechdigital.it/it',
    page: '/domini/',
  };

  const css = `
.tdp{position:fixed;left:16px;bottom:16px;z-index:2147483000;width:min(380px,calc(100vw - 32px));box-sizing:border-box;padding:20px 20px 18px;border-radius:20px;background:#101923;color:#fff;box-shadow:0 18px 48px rgba(8,14,24,.38),0 0 0 1px rgba(255,255,255,.08);font-family:inherit;transform:translateY(24px);opacity:0;transition:transform .45s cubic-bezier(.2,.8,.2,1),opacity .35s ease}
.tdp.is-in{transform:none;opacity:1}
.tdp *{box-sizing:border-box}
.tdp__eyebrow{display:inline-flex;align-items:center;gap:8px;margin:0 0 10px;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#9fb4ff}
.tdp__eyebrow::before{content:"";width:8px;height:8px;border-radius:50%;background:#3358dc;box-shadow:0 0 0 4px rgba(51,88,220,.28)}
.tdp__title{margin:0 28px 8px 0;font-size:22px;line-height:1.15;font-weight:800;letter-spacing:-.02em}
.tdp__text{margin:0 0 14px;font-size:14px;line-height:1.5;color:#c3cbd6}
.tdp__form{display:flex;gap:8px}
.tdp__input{flex:1;min-width:0;height:46px;padding:0 14px;border-radius:12px;border:1px solid rgba(255,255,255,.18);background:rgba(255,255,255,.07);color:#fff;font:inherit;font-size:16px}
.tdp__input::placeholder{color:#8e9aab}
.tdp__input:focus{outline:2px solid #6f8cff;outline-offset:1px}
.tdp__btn{flex:none;height:46px;padding:0 18px;border:0;border-radius:12px;background:#3358dc;color:#fff;font:inherit;font-size:15px;font-weight:700;cursor:pointer}
.tdp__btn:hover{background:#4268ee}
.tdp__more{display:inline-block;margin-top:12px;font-size:13px;color:#9fb4ff;text-decoration:underline;text-underline-offset:3px}
.tdp__x{position:absolute;top:10px;right:10px;width:40px;height:40px;border:0;border-radius:50%;background:transparent;color:#c3cbd6;cursor:pointer;display:flex;align-items:center;justify-content:center}
.tdp__x:hover{background:rgba(255,255,255,.1);color:#fff}
@media (max-width:640px){.tdp{left:12px;right:12px;width:auto;bottom:96px;padding:18px 16px 16px}.tdp__title{font-size:20px}}
@media (prefers-reduced-motion:reduce){.tdp{transition:opacity .2s ease;transform:none}}
`;

  let card = null;
  let shown = false;

  const track = (action) => {
    try { if (window.titechTrack) window.titechTrack('domain_promo', { action, page: path }); } catch (e) { /* analytics is optional */ }
  };
  const remember = () => {
    try { localStorage.setItem(KEY, String(Date.now() + DAYS * 86400000)); } catch (e) { /* ignore */ }
  };
  const hide = (why) => {
    if (!card) return;
    remember(); track(why);
    card.classList.remove('is-in');
    const c = card; card = null;
    setTimeout(() => c.remove(), 450);
    document.removeEventListener('keydown', onKey);
  };
  const onKey = (e) => { if (e.key === 'Escape') hide('dismiss'); };

  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text) n.textContent = text; return n; };

  const show = () => {
    if (shown) return; shown = true;
    try { sessionStorage.setItem(KEY, '1'); } catch (e) { /* ignore */ }
    const style = document.createElement('style'); style.textContent = css; document.head.appendChild(style);

    card = el('aside', 'tdp');
    card.setAttribute('role', 'complementary');
    card.setAttribute('aria-label', T.eyebrow);
    card.appendChild(el('p', 'tdp__eyebrow', T.eyebrow));
    card.appendChild(el('p', 'tdp__title', T.title));
    card.appendChild(el('p', 'tdp__text', T.text));

    const form = el('form', 'tdp__form'); form.setAttribute('role', 'search');
    const input = el('input', 'tdp__input'); input.type = 'text'; input.name = 'q'; input.placeholder = T.placeholder; input.setAttribute('aria-label', T.label);
    input.autocomplete = 'off'; input.autocapitalize = 'none'; input.spellcheck = false; input.maxLength = 60;
    const btn = el('button', 'tdp__btn', T.button); btn.type = 'submit';
    form.append(input, btn);
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const q = input.value.trim().toLowerCase().replace(/^https?:\/\//, '').replace(/^www\./, '').replace(/[^a-z0-9.-]/g, '');
      remember(); track('search');
      const url = T.shop + '?utm_source=titechdigital&utm_medium=popup&utm_campaign=domini' + (q ? '&q=' + encodeURIComponent(q) : '');
      window.location.href = url;
    });
    card.appendChild(form);

    const more = el('a', 'tdp__more', T.more); more.href = T.page;
    more.addEventListener('click', () => { remember(); track('more'); });
    card.appendChild(more);

    const x = el('button', 'tdp__x'); x.type = 'button'; x.setAttribute('aria-label', T.close);
    x.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
    x.addEventListener('click', () => hide('dismiss'));
    card.appendChild(x);

    document.body.appendChild(card);
    requestAnimationFrame(() => requestAnimationFrame(() => card && card.classList.add('is-in')));
    document.addEventListener('keydown', onKey);
    track('view');
  };

  // Not at once: after 14 seconds on the page, or after the visitor has scrolled a third of it (but never in the first 6 seconds).
  const started = Date.now();
  const arm = () => {
    window.setTimeout(show, 14000);
    const onScroll = () => {
      const h = document.documentElement.scrollHeight - innerHeight;
      if (h > 0 && scrollY / h > 0.33 && Date.now() - started > 6000) { window.removeEventListener('scroll', onScroll); show(); }
    };
    window.addEventListener('scroll', onScroll, { passive: true });
  };
  if (document.readyState === 'complete') arm(); else window.addEventListener('load', arm);
})();
