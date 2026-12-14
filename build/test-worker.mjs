// Tests du Worker LM Propel : node build/test-worker.mjs
// Aucun appel réseau : fetch, cache et horloge sont simulés.
import { readFileSync, writeFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const here = dirname(fileURLToPath(import.meta.url));
const src = readFileSync(join(here, 'worker.js'), 'utf8');
let fails = 0, passes = 0;
function check(name, cond, info) { if (cond) passes++; else { fails++; console.log('ÉCHEC', name, info ?? ''); } }

async function load(priv) {
  const file = join(here, `.worker-test-${priv}.mjs`);
  writeFileSync(file, src.replace('__BRANCH__', 'main').replace('__PRIVATE__', String(priv)));
  return (await import(file + '?' + Date.now())).default;
}

const fetched = [];
const store = new Map();
globalThis.caches = { default: { match: async k => store.has(k.url) ? new Response(store.get(k.url)) : undefined, put: async (k, r) => store.set(k.url, await r.text()) } };
globalThis.fetch = async (u, o) => {
  u = String(u); fetched.push(u);
  if (u.includes('formsubmit')) return new Response('{"success":"true"}');
  const p = new URL(u).pathname;
  if (!p.startsWith('/leomug70/lmpropel/main/')) return new Response('HORS DÉPÔT', { status: 200 });
  const f = p.slice('/leomug70/lmpropel/main'.length);
  const known = { '/index.html': 'ACCUEIL', '/offres.html': 'OFFRES', '/404.html': 'INTROUVABLE', '/teaser.html': 'COMPTE A REBOURS', '/favicon.svg': '<svg/>', '/DemoClub.dc.html': 'DEMO' };
  return known[f] ? new Response(known[f]) : new Response('404', { status: 404 });
};
const realNow = Date.now;
const at = iso => { Date.now = () => Date.parse(iso); };
const sent = [];
const env = { EMAIL: { send: async m => { sent.push(m); return { messageId: 'x' }; } } };
const get = async (w, path, init) => { fetched.length = 0; const r = await w.fetch(new Request('https://lmpropel.fr' + path, init), env); return { status: r.status, body: await r.text(), h: r.headers, fetched: [...fetched] }; };

const prod = await load(false);
const dev = await load(true);

// 1. Traversée de chemin (faille S1)
at('2026-12-10T10:00:00Z');
for (const p of ['/..%2F..%2F..%2Fpirate%2Fdepot%2Fmain%2Fpage.html', '/%2e%2e/%2e%2e/x', '/a/..%2f..%2fb', '/..%5C..%5Cx', '/%00', '/.git/config', '/.gitignore', '/build/pages.py', '/teaser', '/admin', '/cockpit', '/maintenance', '/devis', '/_runtime/react.js', '/%E0%A4%A']) {
  const r = await get(prod, p);
  check('bloqué ' + p, r.status === 404 && r.body === 'INTROUVABLE' && !r.fetched.some(u => !u.includes('/leomug70/lmpropel/main/')), r);
}

// 2. Ouverture à 20 h, heure de Paris
at('2026-12-09T18:59:59Z');
let r = await get(prod, '/');
check('avant 20 h : compte à rebours sur /', r.body === 'COMPTE A REBOURS' && r.h.get('cache-control') === 'no-store', r);
r = await get(prod, '/offres');
check('avant 20 h : compte à rebours sur /offres', r.body === 'COMPTE A REBOURS', r);
r = await get(prod, '/favicon.svg');
check('avant 20 h : favicon servie', r.body === '<svg/>', r);
at('2026-12-09T19:00:00Z');
r = await get(prod, '/');
check('à 20 h pile : le site', r.body === 'ACCUEIL', r);
r = await get(prod, '/offres');
check('à 20 h : /offres', r.body === 'OFFRES' && r.status === 200, r);
r = await get(prod, '/?ouvert=123');
check('rechargement du compte à rebours', r.body === 'ACCUEIL', r);

// 3. Routage après l'ouverture
at('2026-12-10T10:00:00Z');
r = await get(prod, '/offres.html');
check('redirection .html', r.status === 301 || r.status === 302, r.status);
r = await get(prod, '/existe-pas');
check('404', r.status === 404 && r.body === 'INTROUVABLE', r);
r = await get(prod, '/DemoClub.dc.html');
check('démo', r.body === 'DEMO', r);
const www = await prod.fetch(new Request('https://www.lmpropel.fr/offres'));
check('www redirigé', www.status === 301 && www.headers.get('location') === 'https://lmpropel.fr/offres');

// 4. Dev privé
r = await get(dev, '/');
check('dev sans Access : 403', r.status === 403, r.status);
r = await get(dev, '/', { headers: { 'cf-access-jwt-assertion': 'x' } });
check('dev avec Access : site sans attente', r.body === 'ACCUEIL' && r.h.get('x-robots-tag') === 'noindex, nofollow', r);

// 5. Formulaire
const post = b => get(prod, '/api/envoi', { method: 'POST', headers: { 'content-type': 'application/json', 'cf-connecting-ip': '1.1.1.' + Math.random() }, body: JSON.stringify(b) });
r = await post({ kind: 'devis', nom: 'Club', email: 'a@b.fr', message: 'Un site', t: 9000 });
check('devis sans case pro refusé', r.status === 422 && JSON.parse(r.body).errors.pro, r.body);
r = await post({ kind: 'devis', pro: true, nom: 'Club', email: 'pas-un-mail', message: 'Un site', t: 9000 });
check('e-mail invalide refusé', r.status === 422 && JSON.parse(r.body).errors.email, r.body);
r = await post({ kind: 'devis', pro: true, nom: 'Club', email: 'a@b.fr', message: 'Un site', t: 9000 });
check('devis valide envoyé', r.status === 200 && JSON.parse(r.body).ok === true && sent.length === 1 && sent[0].replyTo === 'a@b.fr', r);
r = await post({ kind: 'devis', pro: true, nom: 'Club', email: 'a@b.fr', message: 'Un site', t: 9000, site: 'spam' });
check('champ piège : rien envoyé', r.status === 200 && sent.length === 1, r);
env.EMAIL.send = async () => { const e = new Error('x'); e.code = 'E_DELIVERY_FAILED'; throw e; };
r = await post({ kind: 'devis', pro: true, nom: 'Club', email: 'a@b.fr', message: 'Un site', t: 9000 });
check('échec d\'envoi : 502 (secours côté navigateur)', r.status === 502, r);

Date.now = realNow;
console.log(`${passes} tests réussis, ${fails} en échec`);
process.exit(fails ? 1 : 0);
