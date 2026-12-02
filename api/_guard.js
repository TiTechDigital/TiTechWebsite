// Protection for the contact form endpoint (files starting with "_" in /api are not served as functions).
// - escapeHtml: nothing the visitor types can become markup or a link inside our emails.
// - sameSite: the request must come from one of our own pages (blocks plain scripts and other sites).
// - turnstile: Cloudflare Turnstile check; ON when TURNSTILE_SECRET_KEY is set, and then it fails closed.
// - limiter: a small per-instance counter (best effort: serverless instances are many, so it is a brake, not a wall).

export const escapeHtml = (v) => String(v ?? '').replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

/** One line of plain text: no line breaks (so no header tricks), trimmed, capped. */
export const oneLine = (v, max) => String(v ?? '').replace(/[\r\n\t]+/g, ' ').replace(/\s{2,}/g, ' ').trim().slice(0, max);
export const multiLine = (v, max) => String(v ?? '').replace(/\r/g, '').trim().slice(0, max);

const OWN = ['titechdigital.it', 'www.titechdigital.it', 'titech.al', 'www.titech.al'];
export function sameSite(req) {
  const origin = req.headers.origin || req.headers.referer || '';
  try {
    const host = new URL(origin).hostname;
    return OWN.includes(host) || host.endsWith('.vercel.app') || host === 'localhost';
  } catch { return false; }
}

export const clientIp = (req) => String(req.headers['x-forwarded-for'] || '').split(',')[0].trim() || req.socket?.remoteAddress || 'unknown';

export async function verifyTurnstile(token, ip, action = 'contact') {
  const secret = (process.env.TURNSTILE_SECRET_KEY || '').trim();
  if (!secret) return { ok: true, reason: 'off' };
  if (typeof token !== 'string' || token.length < 10 || token.length > 4096) return { ok: false, reason: 'missing_token' };
  try {
    const body = new URLSearchParams({ secret, response: token });
    if (ip && ip !== 'unknown') body.set('remoteip', ip);
    const res = await fetch('https://challenges.cloudflare.com/turnstile/v0/siteverify', { method: 'POST', body, signal: AbortSignal.timeout(6000) });
    if (!res.ok) return { ok: false, reason: 'unavailable' };
    const j = await res.json();
    if (!j.success) return { ok: false, reason: (j['error-codes'] || ['failed']).join(',') };
    if (j.action && j.action !== action) return { ok: false, reason: 'wrong_action' };
    return { ok: true };
  } catch { return { ok: false, reason: 'unavailable' }; }
}

const hits = new Map();
/** true = allowed. At most `max` hits per `windowMs` for the key. */
export function limiter(key, max, windowMs) {
  const now = Date.now();
  const list = (hits.get(key) || []).filter((t) => now - t < windowMs);
  if (list.length >= max) { hits.set(key, list); return false; }
  list.push(now); hits.set(key, list);
  if (hits.size > 5000) for (const [k, v] of hits) if (!v.some((t) => now - t < windowMs)) hits.delete(k);
  return true;
}
