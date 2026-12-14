// LM Propel : sert le site depuis GitHub, polices auto-hébergées, et /api/envoi (formulaires).
const BRANCH = '__BRANCH__';
const PRIVATE = __PRIVATE__;
// Ouverture du site : mercredi 9 décembre 2026 à 20 h, heure de Paris (19 h UTC). Avant, toutes les pages affichent le compte à rebours.
const LAUNCH = Date.parse('2026-12-09T19:00:00Z');
const TEASER_ASSETS = /^\/(favicon\.svg|favicon\.ico|og-image\.png|apple-touch-icon\.png|robots\.txt)$/;
const BASE = 'https://raw.githubusercontent.com/leomug70/lmpropel/' + BRANCH;
const TYPES = { html: 'text/html; charset=utf-8', css: 'text/css; charset=utf-8', js: 'text/javascript; charset=utf-8', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', ico: 'image/x-icon', webmanifest: 'application/manifest+json', json: 'application/json', xml: 'application/xml', txt: 'text/plain; charset=utf-8', woff2: 'font/woff2' };
const UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36';
const FONTS = 'family=Inter:wght@400;500;600&family=Space+Grotesk:wght@500;700&display=swap';
const EMAIL = /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]{2,}$/;
const MAX_PER_HOUR = 10;

function json(body, status) {
  return new Response(JSON.stringify(body), { status: status || 200, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
}

async function fontCss(query) {
  const r = await fetch('https://fonts.googleapis.com/css2?' + query, { headers: { 'User-Agent': UA }, cf: { cacheTtl: 86400, cacheEverything: true } });
  const css = (await r.text()).replaceAll('https://fonts.gstatic.com/', '/gfonts/');
  return new Response(css, { status: r.status, headers: { 'content-type': 'text/css; charset=utf-8', 'cache-control': 'public, max-age=86400' } });
}

// Limite d'envois par adresse IP et par heure (compteur dans le cache du point de présence).
async function tooMany(request) {
  const ip = request.headers.get('cf-connecting-ip') || 'x';
  const key = new Request('https://rate.lmpropel.fr/' + encodeURIComponent(ip) + '/' + Math.floor(Date.now() / 3600000));
  const cache = caches.default;
  const hit = await cache.match(key);
  const n = hit ? parseInt(await hit.text(), 10) || 0 : 0;
  if (n >= MAX_PER_HOUR) return true;
  await cache.put(key, new Response(String(n + 1), { headers: { 'cache-control': 'max-age=3600' } }));
  return false;
}

const esc = function (v) { return String(v).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };

// E-mail envoyé par Cloudflare Email Sending (liaison EMAIL, expéditeur sur notif.lmpropel.fr).
async function mail(env, subject, rows, replyTo) {
  const text = rows.map(function (r) { return r[0] + ' : ' + r[1]; }).join('\n');
  const html = '<table style="border-collapse:collapse;font-family:Arial,sans-serif;font-size:14px">' + rows.map(function (r) {
    return '<tr><th style="text-align:left;vertical-align:top;padding:6px 12px;border:1px solid #ddd;background:#f5f7fb">' + esc(r[0]) + '</th><td style="padding:6px 12px;border:1px solid #ddd;white-space:pre-wrap">' + esc(r[1]) + '</td></tr>';
  }).join('') + '</table>';
  const m = { from: { email: 'site@notif.lmpropel.fr', name: 'Site LM Propel' }, to: 'contact@lmpropel.fr', subject: subject, text: text, html: html };
  if (replyTo) m.replyTo = replyTo;
  await env.EMAIL.send(m);
}

async function envoi(request, env) {
  if (request.method !== 'POST') return json({ ok: false, error: 'Méthode non autorisée.' }, 405);
  let d;
  try { d = await request.json(); } catch (e) { return json({ ok: false, error: 'Requête illisible.' }, 400); }
  // Champ piège et envoi trop rapide : on répond « envoyé » sans rien transmettre.
  if (d.site || (typeof d.t === 'number' && d.t < 3000)) return json({ ok: true });
  const s = function (v, max) { return String(v == null ? '' : v).trim().slice(0, max); };
  const errors = {};
  let subject, rows, replyTo = null;
  if (d.kind === 'news') {
    const email = s(d.email, 200);
    if (!EMAIL.test(email)) errors.email = 'Indiquez une adresse e-mail valide, par exemple nom@domaine.fr.';
    subject = 'Nouvelle inscription aux conseils par e-mail';
    rows = [['E-mail', email], ['Page', s(d.page, 200)]];
  } else if (d.kind === 'devis') {
    const nom = s(d.nom, 120), email = s(d.email, 200), msg = s(d.message, 5000);
    if (nom.length < 2) errors.nom = 'Indiquez votre nom.';
    if (!EMAIL.test(email)) errors.email = 'Indiquez une adresse e-mail valide, par exemple nom@domaine.fr.';
    if (msg.length < 5) errors.msg = 'Décrivez votre projet en quelques mots.';
    if (d.pro !== true) errors.pro = 'LM Propel travaille uniquement avec les professionnels et les associations.';
    subject = 'Demande de devis – ' + nom.replace(/[\r\n]/g, ' ') + ' (' + s(d.interet, 80).replace(/[\r\n]/g, ' ') + ')';
    rows = [['Nom', nom], ['E-mail', email], ['Téléphone', s(d.telephone, 40) || 'non indiqué'], ['Vous êtes', s(d.structure, 80)], ['Client', 'Professionnel ou association (confirmé)'], ['Ce qui l\'intéresse', s(d.interet, 80)], ['Projet', msg]];
    replyTo = email;
  } else {
    return json({ ok: false, error: 'Formulaire inconnu.' }, 400);
  }
  if (Object.keys(errors).length) return json({ ok: false, errors: errors }, 422);
  if (await tooMany(request)) return json({ ok: false, error: 'Trop d\'envois depuis votre connexion. Réessayez dans une heure ou écrivez à contact@lmpropel.fr.' }, 429);
  try { await mail(env, subject, rows, replyTo); }
  catch (e) { console.log('envoi e-mail échoué', e && e.code, e && e.message); return json({ ok: false, error: 'L\'envoi n\'a pas abouti.', code: String((e && e.code) || 'inconnu') }, 502); }
  return json({ ok: true });
}

async function notFound() {
  const res = await fetch(BASE + '/404.html', { cf: { cacheTtl: 300, cacheEverything: true } });
  return new Response(res.body, { status: 404, headers: { 'content-type': TYPES.html, 'x-content-type-options': 'nosniff' } });
}

export default {
  async fetch(request, env) {
    if (PRIVATE && !request.headers.get('cf-access-jwt-assertion')) return new Response('Accès réservé.', { status: 403 });
    const url = new URL(request.url);
    if (url.hostname === 'www.lmpropel.fr') return Response.redirect('https://lmpropel.fr' + url.pathname + url.search, 301);
    if (url.pathname === '/api/envoi') return envoi(request, env);
    if (url.pathname === '/fonts.css') return fontCss(FONTS);
    if (url.pathname === '/gcss') return fontCss(url.search.slice(1));
    if (url.pathname.startsWith('/gfonts/')) {
      const r = await fetch('https://fonts.gstatic.com/' + url.pathname.slice(8), { cf: { cacheTtl: 2592000, cacheEverything: true } });
      return new Response(r.body, { status: r.status, headers: { 'content-type': r.headers.get('content-type') || 'font/woff2', 'cache-control': 'public, max-age=31536000, immutable' } });
    }
    // Chemins sûrs uniquement : pas de barre oblique encodée, pas de remontée de dossier, pas de caractère inattendu
    const rawPath = url.pathname;
    if (/%2f|%5c|%00/i.test(rawPath)) return notFound();
    let path;
    try { path = decodeURIComponent(rawPath); } catch (e) { return notFound(); }
    if (path.includes('..') || path.includes('\\') || !/^\/[\w\-./]*$/.test(path) || /\/\./.test(path)) return notFound();
    // Avant l'ouverture : la page de compte à rebours, sans cache
    if (!PRIVATE && Date.now() < LAUNCH && !TEASER_ASSETS.test(path)) {
      const t = await fetch(BASE + '/teaser.html', { cf: { cacheTtl: 60, cacheEverything: true } });
      return new Response(t.body, { status: 200, headers: { 'content-type': TYPES.html, 'cache-control': 'no-store', 'x-robots-tag': 'noindex', 'x-content-type-options': 'nosniff' } });
    }
    // Adresses en .html : redirection vers l'adresse propre
    if (path.endsWith('.html') && !path.includes('.dc.') && path !== '/404.html') return Response.redirect(url.origin + path.slice(0, -5).replace(/\/index$/, '/') + url.search, 301);
    if (path === '/services' || path === '/services/') return Response.redirect(url.origin + '/boutique', 301);
    if (path.endsWith('/')) path += 'index.html';
    let ext = (path.split('/').pop().match(/\.([a-z0-9]+)$/i) || [])[1];
    if (!ext) { path += '.html'; ext = 'html'; }
    if (/^\/(admin|cockpit|croquis|devis|maintenance|signature-email)\.html$/.test(path) || path.startsWith('/_') || path.startsWith('/assets/') || path.startsWith('/build/') || path === '/teaser.html') {
      path = '/__absent__'; ext = 'html';
    }
    let status = 200;
    let res = await fetch(BASE + path, { cf: { cacheTtl: PRIVATE ? 30 : 300, cacheEverything: true } });
    if (res.status === 404) { status = 404; ext = 'html'; res = await fetch(BASE + '/404.html', { cf: { cacheTtl: 300, cacheEverything: true } }); }
    const headers = new Headers({ 'content-type': TYPES[ext.toLowerCase()] || 'application/octet-stream', 'x-content-type-options': 'nosniff', 'referrer-policy': 'strict-origin-when-cross-origin' });
    if (PRIVATE) { headers.set('x-robots-tag', 'noindex, nofollow'); headers.set('cache-control', 'no-store'); }
    else headers.set('cache-control', /^(png|jpg|jpeg|webp|svg|ico|woff2)$/.test(ext) ? 'public, max-age=604800' : 'public, max-age=300');
    return new Response(res.body, { status, headers });
  }
};
