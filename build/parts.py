LOGO = '<svg class="lm" viewBox="0 0 64 64" aria-hidden="true"><rect class="lm-sq" width="64" height="64" rx="16" fill="#2F5BEA"/><path class="lm-m" d="M26 47 H15 V19 L28 34 L44 15" fill="none" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path class="lm-a" d="M34 15 H44 V25" fill="none" stroke="#FFFFFF" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="lm-d" cx="47" cy="46" r="4.5" fill="#FF8A3D"/></svg>'

NAV = [("offres", "Offres", "offres.html"), ("branding", "Branding", "branding.html"), ("boutique", "Boutique", "boutique.html"), ("realisations", "Réalisations", "realisations.html"),
       ("apropos", "À propos", "a-propos.html"), ("contact", "Contact", "contact.html")]


OG = {"index.html": "accueil", "offres.html": "offres", "branding.html": "branding", "boutique.html": "boutique", "realisations.html": "realisations", "a-propos.html": "a-propos", "contact.html": "contact", "conseils.html": "conseils"}

LD = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfessionalService","name":"LM Propel","url":"https://lmpropel.fr/","logo":"https://lmpropel.fr/favicon.svg","image":"https://lmpropel.fr/og/accueil.png","description":"Création de sites web, automatisations, logos et identités visuelles pour clubs, associations, commerces et entreprises à Vesoul et partout en France.","email":"contact@lmpropel.fr","telephone":"+33631980368","priceRange":"29 € - 720 €","address":{"@type":"PostalAddress","addressLocality":"Vesoul","postalCode":"70000","addressRegion":"Haute-Saône","addressCountry":"FR"},"areaServed":[{"@type":"City","name":"Vesoul"},{"@type":"AdministrativeArea","name":"Haute-Saône"},{"@type":"AdministrativeArea","name":"Bourgogne-Franche-Comté"},{"@type":"Country","name":"France"}],"founder":{"@type":"Person","name":"Léo Mugnier"},"sameAs":["https://www.facebook.com/profile.php?id=61597146698478","https://www.instagram.com/lm_propel/","https://www.linkedin.com/company/147074815/"]}</script>'''


def head(title, desc, path, noindex=False, extra=""):
    url = "https://lmpropel.fr/" + ("" if path == "index.html" else path.replace(".html", ""))
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    img = "https://lmpropel.fr/" + (('og/' + OG[path] + '.png') if path in OG else ('og/' + path.replace('conseils/', 'conseil-').replace('.html', '.png') if path.startswith('conseils/') else 'og-image.png'))
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<title>{title}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{desc}">
{robots}<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="LM Propel">
<meta property="og:locale" content="fr_FR">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<meta property="og:image:alt" content="{title}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{img}">
<meta name="theme-color" content="#2F5BEA">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link href="/fonts.css" rel="stylesheet">
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "ba9973cdb2dc42a5975b5918b687d0e3"}}'></script>
<link rel="stylesheet" href="/site.css">
{LD}
{extra}
<script>document.documentElement.classList.add('js');try{{if(localStorage.getItem('lm-theme')==='dark')document.documentElement.setAttribute('data-theme','dark')}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="promo" id="promo"><div class="wrap"><p><b>Offre de lancement</b> : −50 % sur la création de votre site pour mes 2 premiers clients.</p><a href="/contact?formule=lancement">J'en profite</a><button type="button" class="promo-x" aria-label="Masquer le bandeau"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button></div></div>
'''


CUR = ' aria-current="page"'


def header(current):
    links = "\n".join(
        f'<a href="/{h[:-5]}"{CUR if i == current else ""}>{l}</a>' for i, l, h in NAV)
    return f'''<header class="top">
<div class="wrap">
<a class="brand" href="/" aria-label="LM Propel, accueil">{LOGO}LM Propel</a>
<div class="top-tools">
<button class="theme-btn" type="button" aria-pressed="false" aria-label="Activer le thème sombre"><svg class="moon" viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg><svg class="sun" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 2.5v2.2M12 19.3v2.2M2.5 12h2.2M19.3 12h2.2M5.3 5.3l1.6 1.6M17.1 17.1l1.6 1.6M5.3 18.7l1.6-1.6M17.1 6.9l1.6-1.6" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
<button class="burger" type="button" aria-expanded="false" aria-controls="nav" aria-label="Ouvrir le menu"><svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div>
<nav class="nav" id="nav" aria-label="Navigation principale">
{links}
<a class="btn {'btn-ghost' if current == 'contact' else 'btn-orange'}" href="/contact">Demander un devis</a>
</nav>
</div>
</header>
<main id="contenu">
'''


FOOTER = f'''</main>
<footer class="foot blue">
<div class="wrap">
<div class="foot-in">
<div>
<a class="brand" href="/">{LOGO}LM Propel</a>
<p>Sites web, automatisations, logos et identités visuelles pour les clubs, les associations, les commerces et les entreprises. Basé à Vesoul, en Haute-Saône : Vesoul, Lure, Luxeuil, Gray, Besançon et partout en France à distance.</p>
<form class="news" id="news" novalidate><label for="news-mail">Un conseil par mois pour votre site, dans votre boîte mail</label><div class="news-row"><input id="news-mail" name="email" type="email" autocomplete="email" placeholder="votre@e-mail.fr" required aria-describedby="news-msg"><button class="btn btn-line" type="submit">S'inscrire aux conseils</button></div><div class="hp" aria-hidden="true"><label for="news-site">Ne pas remplir ce champ</label><input id="news-site" name="site" tabindex="-1" autocomplete="off"></div><p class="news-msg" id="news-msg" role="status" aria-live="polite"></p></form>
</div>
<div>
<h2 class="foot-h">Le site</h2>
<ul><li><a href="/offres">Offres et tarifs</a></li><li><a href="/branding">Branding</a></li><li><a href="/boutique">Boutique</a></li><li><a href="/realisations">Réalisations</a></li><li><a href="/a-propos">À propos</a></li><li><a href="/conseils">Conseils</a></li><li><a href="/contact">Contact</a></li></ul>
</div>
<div>
<h2 class="foot-h">Contact</h2>
<ul><li><a href="mailto:contact@lmpropel.fr">contact@lmpropel.fr</a></li><li><a href="tel:+33631980368">06 31 98 03 68</a></li><li>Vesoul, Haute-Saône</li></ul>
<p class="socials"><a href="https://www.facebook.com/profile.php?id=61597146698478" rel="noopener" aria-label="LM Propel sur Facebook"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M15.5 8.5h-1.6c-1.1 0-1.9.8-1.9 1.9V21M9.8 13h5.2" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>Facebook</a><a href="https://www.instagram.com/lm_propel/" rel="noopener" aria-label="LM Propel sur Instagram"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>Instagram</a><a href="https://www.linkedin.com/company/147074815/" rel="noopener" aria-label="LM Propel sur LinkedIn"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="3" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M8 10.5v6M8 7.6v.1M11.5 16.5v-6M11.5 13c0-1.7 1-2.6 2.4-2.6 1.4 0 2.1.9 2.1 2.6v3.5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>LinkedIn</a></p>
</div>
<div>
<h2 class="foot-h">Informations</h2>
<ul><li><a href="/mentions-legales">Mentions légales</a></li><li><a href="/cgv">Conditions de vente</a></li><li><a href="/confidentialite">Confidentialité</a></li><li><a href="/confidentialite#cookies">Cookies</a></li></ul>
</div>
</div>
<div class="foot-base"><span>Léo Mugnier EI, micro-entreprise. SIRET 932 111 206 00029. TVA non applicable, art. 293 B du CGI. Prestations réservées aux professionnels et aux associations.</span><span>© 2026 LM Propel</span></div>
</div>
</footer>
<script src="/site.js" defer></script>
</body>
</html>
'''


def page(path, title, desc, current, body, noindex=False, extra=""):
    return head(title, desc, path, noindex, extra) + header(current) + body + FOOTER


CTA = '''<section class="sec-s orange final">
<div class="wrap">
<div>
<h2>Parlons de votre projet</h2>
<p>Premier échange gratuit, par téléphone ou en visio. Je réponds sous 24 h avec une proposition à prix fixe.</p>
</div>
<a class="btn btn-ink" href="/contact">Demander un devis gratuit</a>
</div>
</section>
'''
