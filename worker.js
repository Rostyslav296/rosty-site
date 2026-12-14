// rostyai.com on Cloudflare: the files build.py wrote, www sent to the plain address, and a few headers GitHub Pages couldn't set.
const HEADERS = {
  "Content-Security-Policy": "default-src 'self'; script-src 'self' 'unsafe-inline' https://qr.rostyai.com; style-src 'self' 'unsafe-inline'; img-src 'self' data: https://qr.rostyai.com https://demos.rostyai.com; media-src 'self' https://demos.rostyai.com; "
    + "frame-src https://qr.rostyai.com; connect-src 'self' https://api.web3forms.com https://api.rostyai.com; form-action 'self' https://api.web3forms.com; base-uri 'self'; frame-ancestors 'none'",
  "Permissions-Policy": 'microphone=(self "https://qr.rostyai.com"), camera=(), geolocation=()',
  "Referrer-Policy": "strict-origin-when-cross-origin", "X-Content-Type-Options": "nosniff", "Strict-Transport-Security": "max-age=31536000",
};
export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.hostname.startsWith("www.")) { u.hostname = u.hostname.slice(4); u.protocol = "https:"; return Response.redirect(u.href, 301); }
    if (u.pathname.endsWith("/")) u.pathname += "index.html"; else if (!/\.[a-z0-9]+$/i.test(u.pathname)) u.pathname += ".html";
    let r = await env.ASSETS.fetch(new Request(u, req)), status = r.status;
    if (status === 404) { r = await env.ASSETS.fetch(new Request(new URL("/404.html", u))); status = 404; }
    const out = new Response(r.body, { status, headers: r.headers });
    for (const [k, v] of Object.entries(HEADERS)) out.headers.set(k, v);
    if ((out.headers.get("Content-Type") || "").includes("text/html")) out.headers.set("Cache-Control", "public, max-age=0, must-revalidate, no-transform");      // or Cloudflare adds its statistics script
    return out;
  },
};
