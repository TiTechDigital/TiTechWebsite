// Tells the contact form whether the captcha is on, and with which public key. Both variables must be set on Vercel, otherwise the answer is "off".
export default function handler(req, res) {
  const site = (process.env.TURNSTILE_SITE_KEY || "").trim();
  const secret = (process.env.TURNSTILE_SECRET_KEY || "").trim();
  res.setHeader("Cache-Control", "no-store");
  return res.status(200).json({ siteKey: site && secret ? site : "" });
}
