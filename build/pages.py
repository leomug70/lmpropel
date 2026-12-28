import os
from parts import page, CTA

import os as _os
OUT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))


def write(path, html):
    with open(os.path.join(OUT, path), "w") as f:
        f.write(html)


MARK = '''<div class="mark-box" aria-hidden="true"><span class="orbit"></span><svg class="mark" viewBox="0 0 64 64"><rect class="sq" width="64" height="64" rx="16" fill="#FFFFFF"/><path class="m" d="M26 47 H15 V19 L28 34 L44 15" fill="none" stroke="#2F5BEA" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path class="ar" d="M34 15 H44 V25" fill="none" stroke="#2F5BEA" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="pt" cx="47" cy="46" r="4.5" fill="#FF8A3D"/></svg></div>'''
TRAJ = '''<svg class="traj" viewBox="0 0 1200 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><circle cx="980" cy="300" r="250"/><circle cx="980" cy="300" r="380"/><path d="M560 660 L1260 -40"/></svg>'''

STEPS = '''<ol class="steps">
<li><h3>On échange</h3><p>Un appel ou une visio gratuite pour comprendre votre activité et votre besoin.</p></li>
<li><h3>Devis à prix fixe</h3><p>Vous savez exactement ce que vous payez. Acompte de 30 % à la signature.</p></li>
<li><h3>Première version</h3><p>Sous une semaine environ. J'écris les textes et je mets vos photos en forme.</p></li>
<li><h3>Retouches</h3><p>Trois séries de retouches pour ajuster les textes, les photos et les couleurs.</p></li>
<li><h3>Mise en ligne</h3><p>Le site est publié, puis une heure de formation en visio pour le modifier vous-même.</p></li>
</ol>'''

LAUNCH = '''<section class="sec-s orange">
<div class="wrap launch">
<div class="big">−50 %</div>
<div>
<h2>Offre de lancement</h2>
<p>Moitié prix sur la création de votre site pour mes deux premiers clients, en échange d'un avis et de l'accord pour montrer votre site en exemple.</p>
<p class="deals"><span>Site vitrine : <b>245 €</b> <s>490 €</s>, 245 € économisés</span><span>Site + Automatisation : <b>345 €</b> <s>690 €</s>, 345 € économisés</span><span>Pack Club et association : <b>295 €</b> <s>590 €</s>, 295 € économisés</span></p>
<p class="left">Places restantes : 2 sur 2</p>
</div>
<a class="btn btn-ink" href="/contact?formule=lancement">J'en profite</a>
</div>
</section>
'''

DEMOS = '''<div class="demos">
<a class="demo" href="/DemoBoulangerie.dc.html"><div class="frame"><div class="bar"><i></i><i></i><i></i></div><div class="mini mini-b" style="background-image:url(https://images.unsplash.com/photo-1541709521-b9bae54e4aae?auto=format&fit=crop&w=900&h=560&q=70)"><span>Maison Bernardin</span><b>Le pain du quartier, depuis 1987.</b></div></div><h3>Maison Bernardin</h3><p>Boulangerie : produits du jour, commande la veille et retrait en boutique.</p></a>
<a class="demo" href="/DemoClub.dc.html"><div class="frame"><div class="bar"><i></i><i></i><i></i></div><div class="mini mini-c" style="background-image:url(https://images.unsplash.com/photo-1598880513655-d1c6d4b2dfbf?auto=format&fit=crop&w=900&h=560&q=70)"><span>ES Val de Durgeon</span><b>LE FOOT, ENSEMBLE, DEPUIS 1962.</b></div></div><h3>ES Val de Durgeon</h3><p>Club de foot : résultats, calendrier, équipes et inscription en ligne.</p></a>
<a class="demo" href="/DemoCoiffure.dc.html"><div class="frame"><div class="bar"><i></i><i></i><i></i></div><div class="mini mini-s" style="background-image:url(https://images.unsplash.com/photo-1580618672591-eb180b1a973f?auto=format&fit=crop&w=900&h=560&q=70)"><span>Salon Clémence</span><b>Coiffure mixte, sans rendez-vous le samedi matin.</b></div></div><h3>Salon Clémence</h3><p>Salon de coiffure : tarifs, équipe et réservation d'un créneau en ligne.</p></a>
</div>'''


def rows(items):
    return '<div class="rows">' + "".join(f'<div><h3>{t}</h3><p>{d}</p></div>' for t, d in items) + '</div>'


def ul(items):
    return '<ul class="list">' + "".join(
        f'<li class="no">{t[1:]}</li>' if t.startswith("-") else f'<li>{t}</li>' for t in items) + '</ul>'



PROFILES = [
    ("club", "Un club ou une association", "Donnez envie de vous rejoindre et arrêtez de gérer les inscriptions à la main.",
     ["Équipes, matchs et actualités à jour", "Inscriptions et paiements en ligne", "Partenaires et sponsors mis en avant"],
     "Pack Club et association", "590 €", "Le site avec inscriptions et paiements en ligne, prêt pour la saison.", "club"),
    ("commerce", "Un commerce ou un artisan", "Soyez trouvé sur Google et donnez envie de passer vous voir.",
     ["Horaires, plan d'accès et bouton d'appel", "Vos produits ou prestations en photos", "Réservation ou commande en ligne en option"],
     "Site vitrine", "490 €", "Ajoutez la réservation en ligne pour 150 €.", "vitrine"),
    ("entreprise", "Une entreprise", "Présentez vos services et recevez des demandes déjà triées.",
     ["Vos services et vos références", "Formulaire de demande relié à Google Sheets", "E-mails de confirmation automatiques"],
     "Site + Automatisation", "690 €", "Le générateur de devis à votre nom en option, 150 €.", "automatisation"),
    ("logo", "Juste un logo", "Pas besoin de site : un logo créé pour vous, ou le vôtre animé pour vos réseaux.",
     ["Création de logo, fichiers web et impression", "Animation de 3 à 5 secondes en MP4", "Prête à publier sur vos réseaux"],
     "Animation de logo", "dès 29 €", "Création de logo : 150 €. Identité visuelle avec couleurs, polices et visuels : 290 €.", "logo"),
]


def for_tabs():
    tabs = "".join(
        f'<button type="button" role="tab" id="tab-{k}" aria-controls="pan-{k}" aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{t}</button>'
        for i, (k, t, *_r) in enumerate(PROFILES))
    pans = []
    for i, (k, t, intro, needs, f, price, note, fv) in enumerate(PROFILES):
        more = '/branding' if k == 'logo' else ('/offres#club' if k == 'club' else '/offres')
        pans.append(f'''<div class="for-pan" role="tabpanel" id="pan-{k}" aria-labelledby="tab-{k}"{"" if i == 0 else " hidden"}>
<div class="for-need"><p class="for-intro">{intro}</p><ul>{"".join(f"<li>{n}</li>" for n in needs)}</ul></div>
<div class="for-pick"><p class="for-label">La formule qui vous va</p><h3>{f}</h3><p class="for-price">{price}</p><p class="for-note">{note}</p>
<div class="for-ctas"><a class="btn btn-orange" href="/contact?formule={fv}">Demander un devis</a><a class="link" href="{more}">Voir le détail</a></div></div>
</div>''')
    return f'<div class="for-tabs" role="tablist" aria-label="Votre situation">{tabs}</div>' + "".join(pans)


FOR_TABS = for_tabs()

import json as _json


def faq_ld(items):
    return '<script type="application/ld+json">' + _json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}, ensure_ascii=False) + '</script>'


FAQ_HOME_LD = faq_ld([
    ("Combien coûte un site ?", "490 € pour un site vitrine, 690 € avec une automatisation (réservations, inscriptions, formulaires). Le prix est fixé dans le devis, avant de commencer."),
    ("Dois-je écrire les textes moi-même ?", "Non, la rédaction est incluse. Vous m'expliquez votre activité, j'écris les textes et vous les validez."),
    ("En combien de temps mon site est-il en ligne ?", "Une première version sous une semaine environ, puis la mise en ligne en 1 à 3 semaines selon la formule."),
])

# ---------------- Accueil ----------------
home = f'''<section class="hero blue">
{TRAJ}
<div class="wrap hero-in">
<div>
<h1><span class="split-line"><span>Le site qui</span></span><span class="split-line"><span>propulse votre</span></span><span class="split-line"><span>activité</span></span></h1>
<p class="lead">Je crée des sites web pour les clubs, les associations, les commerces et les petites entreprises, à Vesoul et partout en France. Prix fixe, textes rédigés pour vous, rien de technique à gérer.</p>
<div class="ctas">
<a class="btn btn-orange" href="/contact">Demander un devis gratuit</a>
<a class="btn btn-ghost" href="/offres">Voir les offres et tarifs</a>
</div>
</div>
{MARK}
</div>
</section>

<section class="orange ticker" aria-label="Pour qui je travaille">
<div class="ticker-in">{"".join(f"<span>{w}</span>" for w in ["Clubs sportifs", "Associations", "Commerces", "Artisans", "Restaurants", "Entreprises"] * 4)}</div>
</section>

<section class="sec">
<div class="wrap">
<div class="head"><h2>Ce que je fais pour vous</h2><p>Un seul interlocuteur pour votre site, vos automatisations et votre image.</p></div>
{rows([
    ("Sites vitrines", "Un site clair, rapide et lisible sur téléphone pour présenter votre activité et recevoir des demandes."),
    ("Automatisations", "Réservations en ligne, formulaires reliés à Google Sheets, e-mails automatiques : moins de tâches répétitives."),
    ("Hébergement et suivi", "Nom de domaine, sécurité, sauvegardes et petites modifications : je m'occupe de faire tourner votre site."),
    ("Logo et branding", "Création ou animation de votre logo, couleurs, polices, visuels pour vos réseaux et carte de visite. <a class=\"link\" href=\"/branding\">Voir les formules</a>"),
])}
</div>
</section>

<section class="sec blue" id="pour-qui">
<div class="wrap">
<div class="head"><h2>Vous êtes</h2><p>Choisissez votre situation : je vous montre ce dont vous avez besoin et la formule qui va avec.</p></div>
{FOR_TABS}
</div>
</section>

<section class="sec">
<div class="wrap">
<div class="head"><h2>Comment se passe un projet</h2><p>De votre premier message à votre site en ligne.</p></div>
{STEPS}
<p class="note">Paiement en deux fois : 30 % à la signature, le solde à la mise en ligne. Ou en trois fois sans frais sur demande. TVA non applicable.</p>
</div>
</section>

<section class="sec" id="derniere-creation">
<div class="wrap feat">
<div class="feat-img demo"><div class="frame"><div class="bar"><i></i><i></i><i></i></div><picture><source type="image/webp" srcset="/img/lmpropel-480.webp 480w, /img/lmpropel.webp 960w" sizes="(max-width: 700px) 92vw, 560px"><img src="/img/lmpropel.jpg" alt="Page d'accueil du site LM Propel" width="960" height="600" loading="lazy" decoding="async"></picture></div></div>
<div class="feat-txt">
<p class="feat-tag">Décembre 2026 · Vesoul</p>
<h2>Dernière création&nbsp;: ce site</h2>
<p class="lead-dark">Ma dernière création, c'est le site que vous êtes en train de visiter. Conçu, rédigé et mis en ligne par moi, comme je le ferai pour le vôtre.</p>
<ul class="list"><li>Adapté au téléphone, thème clair et sombre</li><li>Simulateur de prix et boutique en ligne</li><li>Formulaires protégés contre le spam, sans cookie</li></ul>
<a class="btn btn-blue" href="/offres">Voir les offres</a>
</div>
</div>
</section>

<section class="sec" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Sites de démonstration</h2><p>Trois sites complets pour des entreprises fictives, comme ils seraient en ligne. Testez la commande, l'inscription ou la réservation.</p></div>
{DEMOS}
</div>
</section>

<section class="sec" style="padding-top:0">
<div class="wrap duo">
<a class="duo-card" href="/offres#simulateur"><span class="duo-kicker">30 secondes</span><h2>Estimez le prix de votre site</h2><p>Choisissez la formule et les options : le simulateur calcule le prix et l'acompte, offre de lancement comprise.</p><span class="link">Ouvrir le simulateur</span></a>
<a class="duo-card orange" href="/contact?formule=audit"><span class="duo-kicker">Gratuit</span><h2>Vous avez déjà un site ?</h2><p>Je regarde votre site actuel et je vous dis, en quelques points clairs, ce qui freine vos visiteurs et ce que je changerais.</p><span class="link">Demander mon audit gratuit</span></a>
</div>
</section>

<section class="sec" id="questions" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Les questions qu'on me pose le plus</h2><p><a class="link" href="/offres#faq">Toutes les questions</a></p></div>
<div class="faq">
<details><summary>Combien coûte un site ?</summary><p>490 € pour un site vitrine, 690 € avec une automatisation (réservations, inscriptions, formulaires). Le prix est fixé dans le devis, avant de commencer.</p></details>
<details><summary>Dois-je écrire les textes moi-même ?</summary><p>Non, la rédaction est incluse. Vous m'expliquez votre activité, j'écris les textes et vous les validez.</p></details>
<details><summary>En combien de temps mon site est-il en ligne ?</summary><p>Une première version sous une semaine environ, puis la mise en ligne en 1 à 3 semaines selon la formule.</p></details>
</div>
</div>
</section>

{LAUNCH}'''
write("index.html", page("index.html", "Création de site internet à Vesoul (Haute-Saône) – LM Propel",
      "Création de site internet à Vesoul pour clubs, associations, commerces et entreprises. Site vitrine dès 490 €, prix fixe, textes rédigés.", None, home, extra=FAQ_HOME_LD))

# ---------------- Offres ----------------
OPTIONS = [
    ("Page supplémentaire", "50 €", "Une page de plus au-delà des cinq incluses."),
    ("Automatisation supplémentaire", "dès 150 €", "Une tâche répétitive de plus qui se fait toute seule."),
    ("Inscriptions et paiements en ligne", "150 €", "Pour les clubs et associations : adhésions et paiements sur le site."),
    ("Réservation ou prise de rendez-vous", "150 €", "Vos clients réservent un créneau directement en ligne."),
    ("Petite boutique ou click & collect", "dès 300 €", "Vendez quelques produits ou proposez le retrait en magasin."),
    ("Espace admin", "50 €", "Modifiez vous-même les textes et les photos de votre site."),
    ("Référencement local Google", "100 €", "Fiche Google, Search Console et pages optimisées pour votre ville."),
    ("QR code et flyer", "40 €", "Un flyer prêt à imprimer avec un QR code vers votre site."),
    ("Photos prises sur place", "80 €", "Des photos de votre lieu, de votre équipe ou de vos produits."),
    ("Heure de formation en plus", "35 €", "Une séance en visio supplémentaire pour aller plus loin."),
    ("Modification hors abonnement", "35 € / h", "Pour une retouche ponctuelle si vous n'avez pas d'abonnement."),
]
SIMOPTS = [("Inscriptions et paiements", 150), ("Réservation en ligne", 150), ("Espace admin", 50), ("Référencement local", 100), ("QR code et flyer", 40), ("Photos sur place", 80)]
FAQ = [
    ("Quelle formule choisir ?", "Si vous voulez surtout être trouvé et contacté, le Site vitrine suffit. Si vous perdez du temps avec les réservations, les inscriptions ou les demandes par téléphone, prenez le Site + Automatisation. Dans le doute, écrivez-moi : je vous conseille gratuitement."),
    ("Combien de temps faut-il pour avoir mon site ?", "Une première version sous une semaine environ, puis la mise en ligne en 1 à 3 semaines selon la formule et la rapidité des échanges."),
    ("Dois-je écrire les textes moi-même ?", "Non, la rédaction est incluse. Vous m'expliquez votre activité, j'écris les textes et vous les validez. Il vous suffit de fournir vos photos ; si vous n'en avez pas, je peux venir en prendre (option à 80 €)."),
    ("L'abonnement est-il obligatoire ?", "Non. Sans abonnement, le site vous est livré et l'hébergement est à votre charge ; les modifications sont alors facturées 35 € de l'heure. Avec l'Essentiel ou le Pro, je m'occupe de tout."),
    ("Quelle différence entre Essentiel et Pro ?", "L'Essentiel fait tourner votre site en sécurité (hébergement, sauvegardes, surveillance) avec une réponse sous 72 h ouvrées. Le Pro ajoute une heure de modifications par mois, un bilan avec vos visites, un point trimestriel et une réponse sous 24 h ouvrées."),
    ("Que se passe-t-il si j'arrête l'abonnement ?", "Vous arrêtez quand vous voulez. Le nom de domaine est à votre nom et vous récupérez les fichiers de votre site."),
    ("Pouvez-vous créer ou animer mon logo sans refaire de site ?", "Oui. La création de logo coûte 150 €, et 290 € avec vos couleurs, vos polices, une mini-charte et les visuels de vos réseaux. L'animation se commande seule : 29 € l'animation, 89 € les quatre, 179 € les dix, livrées en MP4."),
    ("Comment se passe le paiement ?", "Un acompte de 30 % à la signature du devis, le solde à la mise en ligne, par virement. TVA non applicable."),
    ("Travaillez-vous à distance ?", "Oui. Je suis basé à Vesoul et je travaille partout en France par téléphone, visio et e-mail."),
]

offres = f'''<section class="page-head blue">
{TRAJ}
<div class="wrap">
<h1>Un prix fixe, connu avant de commencer</h1>
<p class="lead">Trois formules de site, des options si besoin, et un abonnement sans engagement pour que votre site tourne tout seul.</p>
<nav aria-label="Sur cette page"><a href="#formules">Formules</a><a href="#comparer">Comparer</a><a href="#abonnements">Abonnements</a><a href="#options">Options</a><a href="#simulateur">Simulateur</a><a href="#faq">Questions</a></nav>
</div>
</section>

<section class="sec" id="formules">
<div class="wrap">
<h2 class="sr">Les formules</h2>
<div class="plans">
<div class="plan">
<p class="who">Commerces, artisans, entreprises</p>
<h3>Site vitrine</h3>
<p>Un site clair et rapide pour qu'on vous trouve et qu'on vous contacte.</p>
<p class="price">490 €</p>
<p class="save">245 € avec l'offre de lancement, soit 245 € d'économie</p>
<p class="delay">En ligne en 1 à 2 semaines</p>
{ul(["Jusqu'à 5 pages", "Textes rédigés pour vous", "Horaires, actualités, galerie, réseaux sociaux", "Plan d'accès, bouton d'appel et formulaire", "Adapté au téléphone", "Une heure de formation en visio"])}
<a class="btn btn-blue" href="/contact?formule=vitrine">Demander un devis</a>
</div>
<div class="plan blue">
<p class="who">Pour gagner du temps</p>
<h3>Site + Automatisation</h3>
<p>Votre site prend les rendez-vous et les demandes à votre place.</p>
<p class="price">690 €</p>
<p class="save">345 € avec l'offre de lancement, soit 345 € d'économie</p>
<p class="delay">En ligne en 2 à 3 semaines</p>
{ul(["Tout le Site vitrine", "Une automatisation au choix", "Réservation, inscription ou formulaire relié à Google Sheets", "E-mails de confirmation automatiques", "Une heure de formation en visio"])}
<a class="btn btn-orange" href="/contact?formule=automatisation">Demander un devis</a>
</div>
<div class="plan plan-club">
<p class="plan-ribbon">Spécial clubs et associations</p>
<p class="who">Pour la saison, tout compris</p>
<h3>Pack Club et association</h3>
<p>Le site du club avec les inscriptions et les cotisations en ligne, sans paperasse. <a href="#club">Voir le détail</a></p>
<p class="price">590 €</p>
<p class="save">295 € avec l'offre de lancement, soit 295 € d'économie</p>
<p class="delay">En ligne en 2 à 3 semaines</p>
{ul(["Équipes, calendrier des matchs et actualités", "Inscriptions et cotisations payées en ligne", "Les inscrits rangés dans Google Sheets", "Partenaires et sponsors mis en avant", "Une heure de formation en visio"])}
<a class="btn btn-blue" href="/contact?formule=club">Demander un devis</a>
</div>
</div>
<a class="to-shop" href="/boutique">
<span class="to-shop-txt"><b>Un logo ou un générateur de devis ?</b><span>Ils se commandent à part, avec ou sans site, dans la boutique.</span></span>
<span class="to-shop-items"><span>Animation de logo <em>dès 29 €</em></span><span>Création de logo <em>150 €</em></span><span>Générateur de devis <em>150 €</em></span></span>
<span class="to-shop-go">Voir la boutique</span>
</a>
<a class="to-shop" href="/branding">
<span class="to-shop-txt"><b>Une image à créer en même temps ?</b><span>Logo, couleurs, polices et visuels pour vos réseaux.</span></span>
<span class="to-shop-items"><span>Identité <em>290 €</em></span><span>Identité complète <em>450 €</em></span><span>Pack Site + Identité <em>720 €</em></span></span>
<span class="to-shop-go">Voir le branding</span>
</a>
</div>
</section>

<section class="sec" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Inclus dans chaque site</h2><p>Pas de ligne cachée sur la facture : tout ça est déjà dans le prix.</p></div>
{rows([
    ("Rédaction des textes", "Vous m'expliquez votre activité, j'écris les textes du site."),
    ("Mise en ligne", "Je publie le site pour vous, rien à installer."),
    ("Adapté au téléphone", "Lisible et rapide sur mobile, tablette et ordinateur."),
    ("Mentions légales", "Les pages obligatoires sont rédigées et en place."),
    ("Trois séries de retouches", "On ajuste ensemble jusqu'à ce que ça vous plaise."),
    ("Une heure de formation en visio", "Prise en main de votre site, puis questions et réponses."),
])}
</div>
</section>

<section class="sec" id="comparer" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Comparez les offres</h2><p>Les trois formules côte à côte. Le prix est fixe et annoncé dans le devis, avant tout engagement.</p></div>
<label class="vs-launch"><input type="checkbox" id="vs-launch"><span>Voir les prix avec l'offre de lancement (−50 % sur la création)</span></label>
<div class="table-wrap vs-wrap"><table class="vs">
<thead><tr><th scope="col"><span class="sr">Critère</span></th><th scope="col">Site vitrine</th><th scope="col" class="hi"><span class="vs-tag">Le plus complet</span>Site + Automatisation</th><th scope="col"><span class="l">Pack Club et association</span><span class="s">Pack Club</span></th></tr>
<tr class="vs-prices"><th scope="row">Prix de la création</th><td><span class="vs-price" data-full="490 €" data-launch="245 €">490 €</span></td><td class="hi"><span class="vs-price" data-full="690 €" data-launch="345 €">690 €</span></td><td><span class="vs-price" data-full="590 €" data-launch="295 €">590 €</span></td></tr></thead>
<tbody>
<tr class="vs-who"><th scope="row">Pour qui</th><td>Commerces, artisans, entreprises</td><td class="hi">Ceux qui veulent gagner du temps</td><td>Clubs et associations</td></tr>
<tr><th scope="row">Textes rédigés pour vous</th><td><span class="ck" aria-label="Oui"></span></td><td class="hi"><span class="ck" aria-label="Oui"></span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Plan d'accès, bouton d'appel, formulaire</th><td><span class="ck" aria-label="Oui"></span></td><td class="hi"><span class="ck" aria-label="Oui"></span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Adapté au téléphone</th><td><span class="ck" aria-label="Oui"></span></td><td class="hi"><span class="ck" aria-label="Oui"></span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Réservation ou rendez-vous en ligne</th><td>En option, 150 €</td><td class="hi"><span class="ck" aria-label="Oui"></span> au choix</td><td>En option, 150 €</td></tr>
<tr><th scope="row">Inscriptions et paiements en ligne</th><td>En option, 150 €</td><td class="hi"><span class="ck" aria-label="Oui"></span> au choix</td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Demandes rangées dans Google Sheets</th><td><span class="x" aria-label="Non">—</span></td><td class="hi"><span class="ck" aria-label="Oui"></span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">E-mails de confirmation automatiques</th><td><span class="x" aria-label="Non">—</span></td><td class="hi"><span class="ck" aria-label="Oui"></span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Équipes, calendrier, partenaires</th><td><span class="x" aria-label="Non">—</span></td><td class="hi"><span class="x" aria-label="Non">—</span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Une heure de formation en visio</th><td><span class="ck" aria-label="Oui"></span></td><td class="hi"><span class="ck" aria-label="Oui"></span></td><td><span class="ck" aria-label="Oui"></span></td></tr>
<tr><th scope="row">Mise en ligne</th><td>1 à 2 semaines</td><td class="hi">2 à 3 semaines</td><td>2 à 3 semaines</td></tr>
<tr><th scope="row">Hébergement et suivi ensuite</th><td>Dès 29 € par mois</td><td class="hi">Dès 29 € par mois</td><td>Dès 29 € par mois</td></tr>
</tbody>
<tfoot><tr><th scope="row"><span class="sr">Commander</span></th><td><a class="btn btn-ghost" href="/contact?formule=vitrine"><span class="l">Demander un devis</span><span class="s">Devis</span></a></td><td class="hi"><a class="btn btn-orange" href="/contact?formule=automatisation"><span class="l">Demander un devis</span><span class="s">Devis</span></a></td><td><a class="btn btn-ghost" href="/contact?formule=club"><span class="l">Demander un devis</span><span class="s">Devis</span></a></td></tr></tfoot>
</table></div>
</div>
</section>

<section class="sec blue" id="abonnements">
<div class="wrap">
<div class="head"><h2>Après la mise en ligne</h2><p>Je m'occupe de tout ce qui fait tourner votre site. Sans engagement : vous arrêtez quand vous voulez, et votre site reste à vous.</p></div>
<div class="period" role="group" aria-label="Période de paiement"><button type="button" data-period="m" aria-pressed="true">Au mois</button><button type="button" data-period="y" aria-pressed="false">À l'année, deux mois offerts</button></div>
<div class="subs">
<div>
<p class="who">Votre site tourne, je surveille</p>
<h3>Essentiel</h3>
<p class="price"><span data-m="29 €" data-y="290 €">29 €</span><small data-m="par mois" data-y="par an">par mois</small></p>
<p class="save" data-m="À l'année : 290 € au lieu de 348 €, 58 € d'économie" data-y="Au lieu de 348 € (12 × 29 €) : vous économisez 58 €">À l'année : 290 € au lieu de 348 €, 58 € d'économie</p>
{ul(["Hébergement et HTTPS", "Nom de domaine à votre nom", "Mises à jour de sécurité et sauvegardes", "Surveillance et corrections", "Bilan mensuel par e-mail", "Réponse sous 72 h (jours ouvrés)", "-Une heure de modifications par mois", "-Point de 30 minutes chaque trimestre"])}
</div>
<div>
<p class="who">Votre site évolue avec vous</p>
<h3>Pro</h3>
<p class="price"><span data-m="49 €" data-y="490 €">49 €</span><small data-m="par mois" data-y="par an">par mois</small></p>
<p class="save" data-m="À l'année : 490 € au lieu de 588 €, 98 € d'économie" data-y="Au lieu de 588 € (12 × 49 €) : vous économisez 98 €">À l'année : 490 € au lieu de 588 €, 98 € d'économie</p>
{ul(["Tout l'Essentiel", "Une heure de modifications par mois (photos, horaires, actualités), reportée si elle n'est pas utilisée", "Bilan mensuel avec vos visites", "Point de 30 minutes chaque trimestre", "Réponse sous 24 h (jours ouvrés)"])}
</div>
</div>
<p class="subs-note">Le premier mois d'abonnement est compris dans le devis. Sans abonnement, c'est possible : le site vous est livré, l'hébergement est à votre charge et chaque modification est facturée 35 € de l'heure.</p>
</div>
</section>

<section class="sec" id="prix">
<div class="wrap">
<div class="head"><h2>Ce qui fait varier le prix</h2><p>Le prix de départ couvre la plupart des projets. Voici ce qui peut l'augmenter, toujours annoncé dans le devis avant de commencer.</p></div>
<div class="rows">
<div><h3>Le nombre de pages</h3><p>Cinq pages sont comprises. Chaque page en plus coûte 50 €.</p></div>
<div><h3>Les fonctions en ligne</h3><p>Réservation, inscriptions, paiements ou petite boutique : de 150 € à 300 € selon le besoin.</p></div>
<div><h3>Les photos</h3><p>Si vous n'en avez pas, je viens les prendre sur place pour 80 €.</p></div>
<div><h3>Le suivi après la mise en ligne</h3><p>Sans abonnement, chaque modification coûte 35 € de l'heure. Avec l'Essentiel ou le Pro, c'est compris.</p></div>
</div>
</div>
</section>

<section class="sec blue" id="club">
<div class="wrap creation">
<div>
<h2>Pack Club et association</h2>
<p class="lead-white">Tout ce qu'il faut à un club ou une association pour la saison : le site, les inscriptions et les cotisations en ligne.</p>
<ul class="list">
<li>Équipes, calendrier des matchs et actualités</li>
<li>Inscriptions et paiement des cotisations en ligne</li>
<li>Les inscrits rangés automatiquement dans un tableau Google Sheets</li>
<li>Vos partenaires et sponsors mis en avant</li>
</ul>
</div>
<div class="creation-price orange">
<p class="price">590 €</p>
<p>295 € avec l'offre de lancement</p>
<a class="btn btn-ink" href="/contact?formule=club">Demander un devis</a>
</div>
</div>
</section>

<section class="sec" id="avantages">
<div class="wrap duo">
<div class="duo-card static"><span class="duo-kicker">Parrainage</span><h2>Recommandez-moi</h2><p>Vous m'envoyez un client et il signe ? Vous avez chacun un mois d'abonnement offert. Sans limite de parrainages.</p></div>
<div class="duo-card static orange"><span class="duo-kicker">Paiement</span><h2>Payez en trois fois</h2><p>Sans frais, sur demande : 30 % à la signature, 35 % à la première version, 35 % à la mise en ligne.</p></div>
</div>
</section>

<section class="sec" id="options">
<div class="wrap">
<div class="head"><h2>Options à la carte</h2><p>À ajouter à n'importe quelle formule.</p></div>
<div class="opts">
{"".join(f'<div class="opt"><div><h3>{n}</h3><p>{d}</p></div><b>{p}</b></div>' for n, p, d in OPTIONS)}
</div>
</div>
</section>

<section class="sec" id="simulateur" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Votre prix en 30 secondes</h2><p>Une estimation indicative : le prix final est fixé dans le devis, avant tout engagement.</p></div>
<form class="sim" id="sim" onsubmit="return false">
<div>
<fieldset><legend>Votre formule</legend><div class="choices">
<label class="choice"><input type="radio" name="base" value="490" data-name="Site vitrine" checked><span>Site vitrine, 490 €</span></label>
<label class="choice"><input type="radio" name="base" value="690" data-name="Site + Automatisation"><span>Site + Automatisation, 690 €</span></label>
</div></fieldset>
<fieldset><legend>Pages en plus, 50 € l'une</legend>
<div class="stepper"><button type="button" data-step="-1" aria-label="Une page de moins">−</button><output id="pages" aria-live="polite">0</output><button type="button" data-step="1" aria-label="Une page de plus">+</button></div>
</fieldset>
<fieldset><legend>Options</legend><div class="choices">
{"".join(f'<label class="choice"><input type="checkbox" name="opt" value="{p}" data-name="{n}"><span>{n}, {p} €</span></label>' for n, p in SIMOPTS)}
</div></fieldset>
<fieldset><legend>Hébergement et suivi</legend><div class="choices">
<label class="choice"><input type="radio" name="sub" value="0" data-name="Sans abonnement"><span>Sans abonnement</span></label>
<label class="choice"><input type="radio" name="sub" value="29" data-name="Essentiel" checked><span>Essentiel, 29 € par mois</span></label>
<label class="choice"><input type="radio" name="sub" value="49" data-name="Pro"><span>Pro, 49 € par mois</span></label>
</div></fieldset>
<fieldset><legend>Offre de lancement</legend><div class="choices">
<label class="choice"><input type="checkbox" id="launch"><span>−50 % sur la création, deux premiers clients</span></label>
</div></fieldset>
</div>
<div class="total blue" aria-live="polite">
<h3>Votre estimation</h3>
<p class="sum" id="sum">519 €</p>
<p class="was" id="was"></p>
<p class="saved" id="saved"></p>
<dl id="lines"></dl>
<a class="btn btn-orange" id="sim-cta" href="/contact">Demander ce devis</a>
<small>Le premier mois d'abonnement est compris dans le total, puis il est facturé chaque mois.</small>
</div>
</form>
</div>
</section>

<section class="sec" id="faq" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Questions fréquentes</h2></div>
<div class="faq">
{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}
</div>
</div>
</section>

{CTA}'''
write("offres.html", page("offres.html", "Tarifs création de site internet à Vesoul – LM Propel",
      "Site vitrine 490 €, Site + Automatisation 690 €, abonnements sans engagement dès 29 € par mois. Simulateur de prix et options.", "offres", offres, extra=faq_ld(FAQ)))

# ---------------- Réalisations ----------------
real = f'''<section class="page-head blue">
{TRAJ}
<div class="wrap">
<h1>Mes réalisations</h1>
<p class="lead">Ma dernière création, puis trois sites de démonstration complets pour voir ce que je peux faire pour vous.</p>
</div>
</section>

<section class="sec" id="derniere-creation">
<div class="wrap feat">
<div class="feat-img demo"><div class="frame"><div class="bar"><i></i><i></i><i></i></div><picture><source type="image/webp" srcset="/img/lmpropel-480.webp 480w, /img/lmpropel.webp 960w" sizes="(max-width: 700px) 92vw, 560px"><img src="/img/lmpropel.jpg" alt="Page d'accueil du site LM Propel" width="960" height="600" decoding="async"></picture></div></div>
<div class="feat-txt">
<p class="feat-tag">Décembre 2026 · Vesoul</p>
<h2>Ce site, fait main</h2>
<p class="lead-dark">Ma dernière création, c'est le site que vous êtes en train de visiter. Conçu, rédigé et mis en ligne par moi, comme je le ferai pour le vôtre.</p>
<ul class="list"><li>Adapté au téléphone, thème clair et sombre</li><li>Simulateur de prix et boutique en ligne</li><li>Formulaires protégés contre le spam, sans cookie</li></ul>
<a class="btn btn-blue" href="/offres">Voir les offres</a>
</div>
</div>
</section>


<section class="sec">
<div class="wrap">
<div class="head"><h2>Voyez ce que je ferais pour vous</h2><p>Trois sites complets pour des entreprises fictives. Cliquez, testez la commande, l'inscription ou la réservation.</p></div>
{DEMOS}
</div>
</section>

{LAUNCH}'''
write("realisations.html", page("realisations.html", "Réalisations et sites de démonstration – LM Propel, Vesoul",
      "Sites et outils réalisés par LM Propel, et trois sites de démonstration à tester : boulangerie, club de foot, salon de coiffure.", "realisations", real))

# ---------------- À propos ----------------
about = f'''<section class="page-head blue">
{TRAJ}
<div class="wrap">
<h1>Bonjour, moi c'est Léo</h1>
<p class="lead">J'ai créé LM Propel pour que les clubs, les associations et les petites entreprises aient un site sérieux sans y laisser un budget d'agence.</p>
</div>
</section>

<section class="sec">
<div class="wrap about">
<dl class="facts-list">
<div><dt>Nom</dt><dd>Léo Mugnier</dd></div>
<div><dt>Entreprise</dt><dd>LM Propel, entrepreneur individuel</dd></div>
<div><dt>Basé à</dt><dd>Vesoul, Haute-Saône</dd></div>
<div><dt>Zone</dt><dd>Toute la France, à distance</dd></div>
<div><dt>Réponse</dt><dd>Sous 24 h</dd></div>
</dl>
<div class="prose">
<p>Je viens du sport amateur : je sais ce que c'est de gérer une équipe avec des bouts de papier et des groupes de messages. C'est là que j'ai commencé à créer des outils qui font gagner du temps.</p>
<p>Aujourd'hui, je crée des sites et des automatisations pour les structures qui n'ont ni le temps ni l'envie de s'occuper de technique. Vous me parlez de votre activité, j'écris les textes, je construis le site et je le mets en ligne.</p>
<p>Vous avez un seul interlocuteur, du premier appel au suivi, et je vérifie tout moi-même avant la mise en ligne.</p>
</div>
</div>
</section>

<section class="sec" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Les outils que j'utilise</h2><p>Des outils solides et connus, pour que votre site reste simple à faire évoluer.</p></div>
<ul class="tools">
<li title="Cloudflare : Hébergement rapide et sécurisé"><svg class="tool-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="#F38020" d="M16.5088 16.8447c.1475-.5068.0908-.9707-.1553-1.3154-.2246-.3164-.6045-.499-1.0615-.5205l-8.6592-.1123a.1559.1559 0 0 1-.1333-.0713c-.0283-.042-.0351-.0986-.021-.1553.0278-.084.1123-.1484.2036-.1562l8.7359-.1123c1.0351-.0489 2.1601-.8868 2.5537-1.9136l.499-1.3013c.0215-.0561.0293-.1128.0147-.168-.5625-2.5463-2.835-4.4453-5.5499-4.4453-2.5039 0-4.6284 1.6177-5.3876 3.8614-.4927-.3658-1.1187-.5625-1.794-.499-1.2026.119-2.1665 1.083-2.2861 2.2856-.0283.31-.0069.6128.0635.894C1.5683 13.171 0 14.7754 0 16.752c0 .1748.0142.3515.0352.5273.0141.083.0844.1475.1689.1475h15.9814c.0909 0 .1758-.0645.2032-.1553l.12-.4268zm2.7568-5.5634c-.0771 0-.1611 0-.2383.0112-.0566 0-.1054.0415-.127.0976l-.3378 1.1744c-.1475.5068-.0918.9707.1543 1.3164.2256.3164.6055.498 1.0625.5195l1.8437.1133c.0557 0 .1055.0263.1329.0703.0283.043.0351.1074.0214.1562-.0283.084-.1132.1485-.204.1553l-1.921.1123c-1.041.0488-2.1582.8867-2.5527 1.914l-.1406.3585c-.0283.0713.0215.1416.0986.1416h6.5977c.0771 0 .1474-.0489.169-.126.1122-.4082.1757-.837.1757-1.2803 0-2.6025-2.125-4.727-4.7344-4.727"/></svg><b>Cloudflare</b><span>, Hébergement rapide et sécurisé</span></li>
<li title="Google Sheets : Vos inscriptions et demandes rangées"><svg class="tool-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="#34A853" d="M11.318 12.545H7.91v-1.909h3.41v1.91zM14.728 0v6h6l-6-6zm1.363 10.636h-3.41v1.91h3.41v-1.91zm0 3.273h-3.41v1.91h3.41v-1.91zM20.727 6.5v15.864c0 .904-.732 1.636-1.636 1.636H4.909a1.636 1.636 0 0 1-1.636-1.636V1.636C3.273.732 4.005 0 4.909 0h9.318v6.5h6.5zm-3.273 2.773H6.545v7.909h10.91v-7.91zm-6.136 4.636H7.91v1.91h3.41v-1.91z"/></svg><b>Google Sheets</b><span>, Vos inscriptions et demandes rangées</span></li>
<li title="Google Drive : Vos devis et documents classés"><svg class="tool-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M12.01 1.485c-2.082 0-3.754.02-3.743.047.01.02 1.708 3.001 3.774 6.62l3.76 6.574h3.76c2.081 0 3.753-.02 3.742-.047-.005-.02-1.708-3.001-3.775-6.62l-3.76-6.574zm-4.76 1.73a789.828 789.861 0 0 0-3.63 6.319L0 15.868l1.89 3.298 1.885 3.297 3.62-6.335 3.618-6.33-1.88-3.287C8.1 4.704 7.255 3.22 7.25 3.214zm2.259 12.653-.203.348c-.114.198-.96 1.672-1.88 3.287a423.93 423.948 0 0 1-1.698 2.97c-.01.026 3.24.042 7.222.042h7.244l1.796-3.157c.992-1.734 1.85-3.23 1.906-3.323l.104-.167h-7.249z"/></svg><b>Google Drive</b><span>, Vos devis et documents classés</span></li>
<li title="GitHub : Chaque version de votre site sauvegardée"><svg class="tool-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/></svg><b>GitHub</b><span>, Chaque version de votre site sauvegardée</span></li>
<li title="Google Business : Votre fiche sur Google Maps"><svg class="tool-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="#4285F4" d="M19.527 4.799c1.212 2.608.937 5.678-.405 8.173-1.101 2.047-2.744 3.74-4.098 5.614-.619.858-1.244 1.75-1.669 2.727-.141.325-.263.658-.383.992-.121.333-.224.673-.34 1.008-.109.314-.236.684-.627.687h-.007c-.466-.001-.579-.53-.695-.887-.284-.874-.581-1.713-1.019-2.525-.51-.944-1.145-1.817-1.79-2.671L19.527 4.799zM8.545 7.705l-3.959 4.707c.724 1.54 1.821 2.863 2.871 4.18.247.31.494.622.737.936l4.984-5.925-.029.01c-1.741.601-3.691-.291-4.392-1.987a3.377 3.377 0 0 1-.209-.716c-.063-.437-.077-.761-.004-1.198l.001-.007zM5.492 3.149l-.003.004c-1.947 2.466-2.281 5.88-1.117 8.77l4.785-5.689-.058-.05-3.607-3.035zM14.661.436l-3.838 4.563a.295.295 0 0 1 .027-.01c1.6-.551 3.403.15 4.22 1.626.176.319.323.683.377 1.045.068.446.085.773.012 1.22l-.003.016 3.836-4.561A8.382 8.382 0 0 0 14.67.439l-.009-.003zM9.466 5.868L14.162.285l-.047-.012A8.31 8.31 0 0 0 11.986 0a8.439 8.439 0 0 0-6.169 2.766l-.016.018 3.665 3.084z"/></svg><b>Google Business</b><span>, Votre fiche sur Google Maps</span></li>
<li title="HTML et CSS : Des sites légers, sans extension à mettre à jour"><svg class="tool-ic" viewBox="0 0 24 24" aria-hidden="true"><path fill="#E34F26" d="M1.5 0h21l-1.91 21.563L11.977 24l-8.564-2.438L1.5 0zm7.031 9.75l-.232-2.718 10.059.003.23-2.622L5.412 4.41l.698 8.01h9.126l-.326 3.426-2.91.804-2.955-.81-.188-2.11H6.248l.33 4.171L12 19.351l5.379-1.443.744-8.157H8.531z"/></svg><b>HTML et CSS</b><span>, Des sites légers, sans extension à mettre à jour</span></li>
</ul>
</div>
</section>

<section class="sec" id="zone" style="padding-top:0">
<div class="wrap zone">
<div><h2>Où je travaille</h2><p class="lead-dark">Basé à Vesoul, je me déplace en Haute-Saône et autour pour un premier rendez-vous ou des photos. Le reste se fait par téléphone, visio et e-mail, partout en France.</p></div>
<ul class="towns"><li>Vesoul</li><li>Lure</li><li>Luxeuil-les-Bains</li><li>Gray</li><li>Héricourt</li><li>Besançon</li><li>Belfort</li><li>Montbéliard</li><li>Toute la France à distance</li></ul>
</div>
</section>

<section class="sec blue">
<div class="wrap">
<div class="head"><h2>Mes engagements</h2></div>
{rows([
    ("Prix fixe", "Un devis clair avant de commencer. Aucun frais caché."),
    ("Textes rédigés", "Pas besoin d'écrire : je rédige les textes de votre site."),
    ("Un seul contact", "Vous parlez directement à la personne qui crée votre site."),
    ("Votre site vous appartient", "Le nom de domaine est à votre nom, même si on arrête."),
])}
</div>
</section>

<section class="sec">
<div class="wrap">
<div class="head"><h2>Comment se passe un projet</h2></div>
{STEPS}
</div>
</section>

{CTA}'''
write("a-propos.html", page("a-propos.html", "Léo Mugnier, créateur de sites web à Vesoul – LM Propel",
      "Léo Mugnier, créateur de LM Propel à Vesoul (Haute-Saône) : sites web et automatisations pour clubs, associations et petites entreprises.", "apropos", about))

# ---------------- Contact ----------------
contact = f'''<section class="page-head blue">
{TRAJ}
<div class="wrap">
<h1>Parlons de votre projet</h1>
<p class="lead">Premier échange gratuit, par téléphone ou en visio, partout en France. Je réponds sous 24 h.</p>
</div>
</section>

<section class="sec">
<div class="wrap contact">
<div class="ways">
<a class="way" href="mailto:contact@lmpropel.fr"><small>E-mail</small><strong>contact@lmpropel.fr</strong></a>
<a class="way" href="tel:+33631980368"><small>Téléphone</small><strong>06 31 98 03 68</strong></a>
<div class="way"><small>Zone</small><strong>Vesoul, et toute la France à distance</strong></div>
</div>
<div>
<form id="devis" novalidate>
<h2 style="font-size:28px;margin-bottom:6px">Demande de devis</h2>
<p style="color:var(--muted);font-size:15px;margin-bottom:24px">Les champs marqués d'un astérisque sont obligatoires.</p>
<div class="row">
<div class="field"><label for="nom">Nom *</label><input id="nom" name="nom" autocomplete="name" required aria-describedby="nom-err"><p class="err" id="nom-err">Indiquez votre nom.</p></div>
<div class="field"><label for="email">E-mail *</label><input id="email" name="email" type="email" autocomplete="email" required aria-describedby="email-err"><p class="err" id="email-err">Indiquez une adresse e-mail valide, par exemple nom@domaine.fr.</p></div>
</div>
<div class="row">
<div class="field"><label for="tel">Téléphone</label><input id="tel" name="tel" type="tel" autocomplete="tel"></div>
<div class="field"><label for="type">Vous êtes</label><select id="type" name="type"><option>Un club ou une association</option><option>Un commerce ou un artisan</option><option>Une entreprise</option><option>Un indépendant ou une profession libérale</option></select></div>
</div>
<div class="field"><label for="formule">Ce qui vous intéresse</label><select id="formule" name="formule">
<option value="">Je ne sais pas encore</option><option value="vitrine">Site vitrine</option><option value="automatisation">Site + Automatisation</option><option value="logo">Logo (création ou animation)</option><option value="branding">Branding (identité visuelle)</option><option value="lancement">L'offre de lancement à −50 %</option><option value="club">Le Pack Club et association</option><option value="audit">Un audit gratuit de mon site</option><option value="devis">Le générateur de devis</option></select></div>
<div class="field"><label for="msg">Votre projet en quelques mots *</label><textarea id="msg" name="msg" required aria-describedby="msg-err"></textarea><p class="err" id="msg-err">Décrivez votre projet en quelques mots.</p></div>
<div class="field field-check"><label class="check"><input id="pro" name="pro" type="checkbox" required aria-describedby="pro-err"><span>Je fais cette demande pour une entreprise, un commerce, un club ou une association *</span></label><p class="err" id="pro-err">LM Propel travaille uniquement avec les professionnels et les associations.</p></div>
<div class="hp" aria-hidden="true"><label for="site-web">Ne pas remplir ce champ</label><input id="site-web" name="site" tabindex="-1" autocomplete="off"></div>
<p class="form-err" id="form-err" role="alert"></p>
<button class="btn btn-orange" type="submit">Envoyer ma demande</button>
<p class="form-note">Votre demande m'est envoyée directement, je réponds sous 24 h. Vos informations servent uniquement à vous répondre (<a href="/confidentialite">confidentialité</a>).</p>
</form>
<div class="done blue" id="done" tabindex="-1">
<h3>Votre messagerie s'est ouverte</h3>
<p>Votre demande est rédigée : cliquez sur « Envoyer » dans votre messagerie. Si rien ne s'est ouvert, écrivez directement à <a href="mailto:contact@lmpropel.fr">contact@lmpropel.fr</a> ou appelez le <a href="tel:+33631980368">06 31 98 03 68</a>.</p>
<p style="margin-top:16px"><button class="btn btn-ghost" type="button" id="edit">Modifier ma demande</button></p>
</div>
</div>
</div>
</section>'''
write("contact.html", page("contact.html", "Contact et devis gratuit, Vesoul – LM Propel",
      "Demandez un devis gratuit pour votre site web : contact@lmpropel.fr ou 06 31 98 03 68. Réponse sous 24 h.", "contact", contact))


# ---------------- Boutique ----------------
def anim_logo(cls):
    return f'<svg class="demo-logo {cls}" viewBox="0 0 64 64" aria-hidden="true"><rect class="lm-sq" width="64" height="64" rx="16" fill="#FFFFFF"/><path class="lm-m" d="M26 47 H15 V19 L28 34 L44 15" fill="none" stroke="#2F5BEA" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><path class="lm-a" d="M34 15 H44 V25" fill="none" stroke="#2F5BEA" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/><circle class="lm-d" cx="47" cy="46" r="4.5" fill="#FF8A3D"/></svg>'


SKETCH = """<svg class="sketch" viewBox="0 0 240 160" aria-hidden="true">
<rect x="18" y="26" width="58" height="58" rx="14" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 6"/>
<circle cx="120" cy="55" r="29" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 6"/>
<path d="M164 84 L193 26 L222 84 Z" fill="none" stroke="#fff" stroke-width="2" stroke-dasharray="5 6" stroke-linejoin="round"/>
<rect class="pick" x="84" y="100" width="72" height="38" rx="10" fill="#fff"/>
<path class="pick" d="M104 119 h32" stroke="#2F5BEA" stroke-width="5" stroke-linecap="round"/>
<circle cx="150" cy="104" r="6" fill="#0F1A3A"/>
</svg>"""

PRODUCTS = [
    dict(id="animation", name="Animation de logo", tag="Le plus demandé", price="dès 29 €",
         short="Votre logo actuel qui prend vie en 3 à 5 secondes.",
         visual=f'<div class="p-visual blue">{anim_logo("a-boost")}</div>',
         big=f'<div class="p-visual blue big">{anim_logo("a-draw")}</div>',
         desc="Je pars de votre logo actuel et je l'anime : il se dessine, rebondit ou s'envole. Une animation courte, faite pour attirer l'œil au début d'une vidéo, dans une story ou sur la page d'accueil de votre site.",
         incl=["Animation de 3 à 5 secondes", "À partir de votre logo actuel (PNG ou SVG)", "Livrée en MP4, prête à publier", "Une retouche si le résultat ne vous plaît pas"],
         opts=[("1 animation", "29 €", "Pour essayer", ""), ("Pack 4 animations", "89 €", "22,25 € l'une, 27 € d'économie (−23 %)", "116 €"), ("Pack 10 animations", "179 €", "17,90 € l'une, 111 € d'économie (−38 %)", "290 €")],
         points=["Livrée en MP4, prête à publier", "Jusqu'à −38 % en pack"],
         steps=["Vous m'envoyez votre logo", "Je vous propose l'animation", "Vous recevez le MP4"], delay="Sous 5 jours ouvrés après réception de votre logo"),
    dict(id="creation", name="Création de logo", tag="", price="150 €",
         short="Un logo créé pour votre activité, du croquis aux fichiers finaux.",
         visual=f'<div class="p-visual orange">{SKETCH}</div>',
         big=f'<div class="p-visual orange big">{SKETCH}</div>',
         desc="Vous partez de zéro ou votre logo actuel ne vous ressemble plus. On échange sur votre activité et vos goûts, je vous propose plusieurs pistes, puis on affine ensemble celle que vous retenez.",
         incl=["Plusieurs propositions pour choisir une direction", "Deux séries de retouches", "Les fichiers pour le web et pour l'impression", "L'animation du logo en option, dès 29 €"],
         opts=[("Création de logo", "150 €", "Prix fixe, deux séries de retouches comprises", "")],
         points=["Plusieurs pistes au choix", "Fichiers web et impression"],
         steps=["On échange sur votre activité", "Je vous propose plusieurs pistes", "Vous recevez les fichiers finaux"], delay="Premières pistes sous 1 semaine, fichiers finaux sous 2 semaines environ"),
    dict(id="devis", name="Générateur de devis", tag="", price="150 €",
         short="Vos devis en PDF à votre nom, en un clic.",
         visual='<div class="p-visual ink"><picture><source type="image/webp" srcset="/img/generateur-devis-480.webp 480w, /img/generateur-devis.webp 960w" sizes="(max-width: 700px) 92vw, 560px"><img src="/img/generateur-devis.jpg" alt="" width="960" height="793" decoding="async"></picture></div>',
         big='<div class="p-visual ink big"><picture><source type="image/webp" srcset="/img/generateur-devis-480.webp 480w, /img/generateur-devis.webp 960w" sizes="(max-width: 700px) 92vw, 560px"><img src="/img/generateur-devis.jpg" alt="Un devis LM Propel fait avec le générateur" width="960" height="793" loading="lazy" decoding="async"></picture></div>',
         desc="Un outil en ligne à votre nom et à vos tarifs : vous cochez les prestations, le devis se calcule tout seul et sort en PDF. C'est l'outil que j'utilise moi-même pour mes devis.",
         incl=["À votre nom, avec votre logo et vos tarifs", "Devis en PDF en un clic", "Numérotation automatique et historique", "Rangement automatique dans votre Google Drive"],
         opts=[("Générateur de devis personnalisé", "150 €", "Prix fixe, payé une seule fois", "")],
         points=["À votre nom et à vos tarifs", "Payé une fois, sans abonnement"],
         steps=["Vous m'envoyez vos tarifs", "Je prépare l'outil à votre nom", "Vous faites vos devis en un clic"], delay="Prêt sous 1 semaine après réception de vos tarifs"),
]


def product_card(pr):
    tag = f'<span class="p-tag">{pr["tag"]}</span>' if pr["tag"] else ""
    return f"""<button type="button" class="p-card" data-open="p-{pr['id']}" aria-haspopup="dialog">
{tag}{pr['visual']}
<span class="p-body"><span class="p-name">{pr['name']}</span><span class="p-short">{pr['short']}</span><span class="p-points">{"".join(f"<span>{x}</span>" for x in pr["points"])}</span><span class="p-foot"><span class="p-price">{pr['price']}</span><span class="p-see">Voir le produit</span></span></span>
</button>"""


def product_dialog(pr):
    many = len(pr["opts"]) > 1
    opts = "".join(
        f'<label class="p-opt"><input type="radio" name="opt-{pr["id"]}" value="{n} ({pp})" {"checked" if i == (1 if many else 0) else ""}><span><b>{n}</b><small>{u}</small></span><em>{f"<s>{old}</s>" if old else ""}{pp}</em></label>'
        for i, (n, pp, u, old) in enumerate(pr["opts"]))
    steps = "".join(f"<li>{s}</li>" for s in pr["steps"])
    incl = "".join(f"<li>{s}</li>" for s in pr["incl"])
    return f"""<dialog class="p-dialog" id="p-{pr['id']}" aria-labelledby="p-{pr['id']}-h">
<button type="button" class="p-close" data-close aria-label="Fermer"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg></button>
<div class="p-sheet">
{pr['big']}
<div class="p-info">
<h2 id="p-{pr['id']}-h">{pr['name']}</h2>
<p class="p-desc">{pr['desc']}</p>
<h3>Ce que vous recevez</h3>
<ul class="list">{incl}</ul>
<h3>Comment ça se passe</h3>
<ol class="p-steps">{steps}</ol>
<p class="p-delay"><b>Délai :</b> {pr['delay']}</p>
<fieldset class="p-opts"><legend>{'Choisissez votre formule' if many else 'Prix'}</legend>{opts}</fieldset>
<a class="btn btn-orange p-buy" data-product="{pr['name']}" href="/contact?formule=logo">Commander</a>
<p class="p-note">Le bouton ouvre le formulaire de contact avec votre commande déjà indiquée. Réservé aux professionnels et aux associations. Paiement après validation, TVA non applicable. Vos informations servent uniquement à traiter votre commande (<a href="/confidentialite">confidentialité</a>, <a href="/cgv">conditions de vente</a>).</p>
</div>
</div>
</dialog>"""


shop = f'''<section class="page-head blue shop-head">
{TRAJ}
<div class="wrap shop-hero">
<div>
<h1>La boutique</h1>
<p class="lead">Des produits prêts à commander, avec ou sans site : votre logo animé, un logo créé pour vous, ou votre propre générateur de devis.</p>
<ul class="shop-promise"><li>Prix fixe, affiché ici</li><li>Paiement après validation</li><li>Pas besoin d'avoir un site</li></ul>
<a class="btn btn-orange" href="#produits">Voir les produits</a>
</div>
<div class="shop-stage" aria-hidden="true">{anim_logo("a-pop")}</div>
</div>
</section>

<section class="sec" id="produits">
<div class="wrap">
<div class="head"><h2>Les produits</h2><p>Cliquez sur un produit pour voir ce qu'il contient, comment ça se passe et choisir votre formule.</p></div>
<div class="shop">
{"".join(product_card(pr) for pr in PRODUCTS)}
</div>
<a class="to-shop" href="/branding">
<span class="to-shop-txt"><b>Besoin de plus qu'un logo ?</b><span>Couleurs, polices, mini-charte, réseaux et carte de visite.</span></span>
<span class="to-shop-items"><span>Identité <em>290 €</em></span><span>Identité complète <em>450 €</em></span></span>
<span class="to-shop-go">Voir le branding</span>
</a>
</div>
</section>

<section class="sec blue" id="economies">
<div class="wrap">
<div class="head"><h2>Les packs, en clair</h2><p>Plus vous prenez d'animations, moins chacune coûte. Pratique pour décliner votre logo : fond clair, fond sombre, format vertical pour les stories…</p></div>
<div class="table-wrap save-table"><table>
<thead><tr><th scope="col">Formule</th><th scope="col">Prix</th><th scope="col">Prix par animation</th><th scope="col">Au lieu de</th><th scope="col">Vous économisez</th></tr></thead>
<tbody>
<tr><th scope="row">1 animation</th><td>29 €</td><td>29 €</td><td>–</td><td>–</td></tr>
<tr><th scope="row">Pack 4 animations</th><td>89 €</td><td>22,25 €</td><td><s>116 €</s></td><td><b>27 € (−23 %)</b></td></tr>
<tr><th scope="row">Pack 10 animations</th><td>179 €</td><td>17,90 €</td><td><s>290 €</s></td><td><b>111 € (−38 %)</b></td></tr>
</tbody></table></div>
</div>
</section>

<section class="sec" id="commander">
<div class="wrap">
<div class="head"><h2>Comment commander</h2><p>Pas de paiement en ligne : je valide votre commande avec vous avant toute chose.</p></div>
<ol class="steps steps-3">
<li><h3>Choisissez votre produit</h3><p>Ouvrez la fiche, choisissez la formule et cliquez sur « Commander ».</p></li>
<li><h3>Envoyez votre demande</h3><p>Le formulaire est déjà rempli avec votre commande. Ajoutez votre logo ou vos idées.</p></li>
<li><h3>Je vous réponds sous 24 h</h3><p>On valide ensemble, puis vous payez par virement. TVA non applicable.</p></li>
</ol>
<div class="faq shop-faq">
<details><summary>Faut-il avoir un site LM Propel ?</summary><p>Non. Chaque produit se commande seul. Si vous avez aussi un projet de site, on peut tout regrouper dans un même devis.</p></details>
<details><summary>Et si le résultat ne me plaît pas ?</summary><p>Une retouche est comprise pour une animation, et la création de logo comprend deux séries de retouches.</p></details>
<details><summary>Le générateur de devis est-il un abonnement ?</summary><p>Non, il est payé une seule fois, 150 €. L'outil est à votre nom et à vos tarifs.</p></details>
</div>
</div>
</section>

{"".join(product_dialog(pr) for pr in PRODUCTS)}

{CTA}'''
write("boutique.html", page("boutique.html", "Boutique : logos et générateur de devis – LM Propel",
      "Animation de logo dès 29 €, création de logo 150 € et générateur de devis à votre nom 150 €, à commander en ligne.", "boutique", shop, extra='<script type="application/ld+json">' + _json.dumps({"@context": "https://schema.org", "@graph": [{"@type": "Product", "name": pr["name"], "description": pr["short"], "brand": {"@type": "Brand", "name": "LM Propel"}, "offers": [{"@type": "Offer", "name": o[0], "price": o[1].replace(" €", "").replace(",", "."), "priceCurrency": "EUR", "availability": "https://schema.org/InStock", "url": "https://lmpropel.fr/boutique"} for o in pr["opts"]]} for pr in PRODUCTS]}, ensure_ascii=False) + "</script>"))

# ---------------- Branding ----------------
import branding  # noqa: E402
branding.build(write, TRAJ, ul)

# ---------------- Pages légales ----------------
import legal  # noqa: E402,F401

# ---------------- 404 ----------------
nf = '''<section class="page-head blue" style="min-height:60vh">
<div class="wrap">
<h1>Cette page n'existe pas</h1>
<p class="lead">L'adresse a peut-être changé avec le nouveau site. Repartez de l'accueil ou écrivez-moi.</p>
<div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:32px"><a class="btn btn-orange" href="/">Retour à l'accueil</a><a class="btn btn-ghost" href="/contact">Me contacter</a></div>
</div>
</section>'''
write("404.html", page("404.html", "Page introuvable – LM Propel", "Cette page n'existe pas.", None, nf, noindex=True))
print("ok")

import conseils  # noqa: E402,F401
