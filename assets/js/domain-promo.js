/* Small, closable notice that tells visitors they can register their domain with TiTech Domains.
   - Not a full-screen interstitial: a slim card in the bottom-left corner (a slim bar on phones, placed above the WhatsApp/call bar when that bar is showing).
   - Appears once the visitor has been on the page a while or has scrolled, never on the domain, contact and legal pages.
   - Closing it (X, Esc, or using it) hides it for 7 days. It is shown at most once per visit.
   - Italian and English, from <html lang>. No prices, no promises: it only points to the service. */
(() => {
  'use strict';

  const lang = (document.documentElement.lang || 'it').slice(0, 2) === 'en' ? 'en' : 'it';
  const path = location.pathname.replace(/\/+$/, '') || '/';
  const SKIP = /^\/(en\/)?(domini|domains|contatti|contact|privacy|cookie|cookies|grazie|thank-you)(\/|$)/;
  if (SKIP.test(path + '/')) return;

  const KEY = 'td-domain-promo';
  const DAYS = 7;
  // ?promo=1 in the address: forget that the card was closed and show it after a second (to check it on any device).
  const forced = /[?&]promo=1(&|$)/.test(location.search);
  if (forced) { try { localStorage.removeItem(KEY); sessionStorage.removeItem(KEY); } catch (e) { /* ignore */ } }
  try {
    const until = Number(localStorage.getItem(KEY) || 0);
    if (until > Date.now()) return;
    if (sessionStorage.getItem(KEY)) return;
  } catch (e) { /* private mode: still show once per page view */ }

  const T = lang === 'en' ? {
    title: 'Register your domain with us',
    text: 'Find a free name. You are the holder.',
    button: 'Search',
    close: 'Close',
    shop: 'https://domains.titechdigital.it/en',
  } : {
    title: 'Registra il tuo dominio con noi',
    text: 'Cerca un nome libero. Il titolare sei tu.',
    button: 'Cerca',
    close: 'Chiudi',
    shop: 'https://domains.titechdigital.it/it',
  };

  const css = `
.tdp{position:fixed;left:16px;bottom:16px;z-index:2147482900;display:flex;align-items:center;gap:12px;width:min(400px,calc(100vw - 32px));box-sizing:border-box;padding:12px 44px 12px 14px;border-radius:16px;background:#101923;color:#fff;box-shadow:0 10px 30px rgba(8,14,24,.3),0 0 0 1px rgba(255,255,255,.08);font-family:inherit;transform:translateY(16px);opacity:0;transition:transform .4s cubic-bezier(.2,.8,.2,1),opacity .3s ease}
.tdp.is-in{transform:none;opacity:1}
.tdp *{box-sizing:border-box}
.tdp__ico{flex:none;width:38px;height:38px;border-radius:11px;background:#3358dc;display:flex;align-items:center;justify-content:center}
.tdp__body{flex:1;min-width:0}
.tdp__title{margin:0;font-size:14px;line-height:1.25;font-weight:700;text-wrap:balance}
.tdp__text{margin:2px 0 0;font-size:12.5px;line-height:1.3;color:#b4bdca}
.tdp__btn{flex:none;display:inline-flex;align-items:center;height:36px;padding:0 14px;border-radius:10px;background:#3358dc;color:#fff;font-size:14px;font-weight:700;text-decoration:none}
.tdp__btn:hover{background:#4268ee}
.tdp__x{position:absolute;top:50%;right:4px;transform:translateY(-50%);width:36px;height:36px;border:0;border-radius:50%;background:transparent;color:#9aa5b4;cursor:pointer;display:flex;align-items:center;justify-content:center}
.tdp__x:hover{background:rgba(255,255,255,.1);color:#fff}
@media (max-width:640px){.tdp{left:12px;right:84px;width:auto;bottom:14px;min-height:56px;gap:8px;padding:8px 34px 8px 14px}.tdp__ico,.tdp__text{display:none}.tdp__title{font-size:13px;line-height:1.2}.tdp__btn{height:34px;padding:0 12px;font-size:13px}.tdp__x{right:0;width:32px;height:32px}}
@media (max-width:959px){html.mbar-on .tdp{left:12px;right:12px;width:auto;bottom:76px}}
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
    card.setAttribute('aria-label', T.title);

    const ico = el('span', 'tdp__ico');
    ico.innerHTML = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9S14.5 18.4 12 21c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3Z"/></svg>';
    const body = el('div', 'tdp__body');
    body.append(el('p', 'tdp__title', T.title), el('p', 'tdp__text', T.text));
    const go = el('a', 'tdp__btn', T.button);
    go.href = T.shop + '?utm_source=titechdigital&utm_medium=popup&utm_campaign=domini';
    go.addEventListener('click', () => { remember(); track('search'); });
    const x = el('button', 'tdp__x'); x.type = 'button'; x.setAttribute('aria-label', T.close);
    x.innerHTML = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
    x.addEventListener('click', () => hide('dismiss'));
    card.append(ico, body, go, x);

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
  if (forced) window.setTimeout(show, 1000);
  else if (document.readyState === 'complete') arm(); else window.addEventListener('load', arm);
})();
