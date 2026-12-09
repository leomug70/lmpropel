"""Les conseils (articles) de LM Propel."""
import json
import os
from parts import page, CTA

import os as _os
OUT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

ARTICLES = [
    dict(
        slug="site-internet-club-association",
        title="Pourquoi un club ou une association a besoin d'un site internet",
        seo="Site internet pour club ou association – LM Propel",
        short="Une page Facebook ne suffit plus : inscriptions, partenaires, nouveaux bénévoles… ce qu'un site change vraiment pour un club.",
        date="9 décembre 2026", read="4 min",
        body="""
<p>Beaucoup de clubs et d'associations vivent avec une page Facebook et un groupe WhatsApp. Ça marche… jusqu'au jour où un parent cherche « club de foot Vesoul » sur Google, ou où le trésorier passe son dimanche à relancer les cotisations.</p>
<h2>Être trouvé par ceux qui ne vous connaissent pas encore</h2>
<p>Les réseaux sociaux parlent surtout à ceux qui vous suivent déjà. Un site, lui, apparaît dans les recherches Google : c'est là qu'arrivent les familles qui viennent d'emménager, les adultes qui veulent reprendre un sport ou les bénévoles qui cherchent une association près de chez eux.</p>
<h2>Arrêter de gérer les inscriptions à la main</h2>
<p>Feuilles papier, chèques, relances : chaque saison, la rentrée coûte des heures. Avec des inscriptions en ligne, chaque famille remplit un formulaire, paie sa cotisation, et tout arrive rangé dans un tableau. Le bureau gagne du temps, et personne n'est oublié.</p>
<h2>Donner une vraie place à vos partenaires</h2>
<p>Un sponsor local veut de la visibilité. Une page « Partenaires » avec son logo et un lien vers son site, c'est un argument simple quand vous allez chercher de nouveaux soutiens.</p>
<h2>Garder l'information au même endroit</h2>
<p>Horaires d'entraînement, calendrier des matchs, contacts des éducateurs, documents à télécharger : sur un site, l'information est rangée et reste à jour, au lieu de se perdre dans le fil d'un groupe.</p>
<h2>Combien ça coûte ?</h2>
<p>Un site de club n'a pas besoin d'être une usine à gaz. Chez LM Propel, le Pack Club et association, avec inscriptions et paiements en ligne, coûte 590 €, à prix fixe, textes rédigés pour vous. Ensuite, l'abonnement s'occupe de l'hébergement et des mises à jour.</p>
"""),
    dict(
        slug="site-internet-commerce-local",
        title="Commerce local : ce que votre site doit montrer en 5 secondes",
        seo="Site de commerce local : l'essentiel – LM Propel",
        short="Horaires, adresse, bouton d'appel : ce qu'un client cherche vraiment en arrivant sur le site d'un commerce.",
        date="9 décembre 2026", read="3 min",
        body="""
<p>Quand quelqu'un arrive sur le site d'une boulangerie, d'un salon de coiffure ou d'un artisan, il cherche presque toujours la même chose, et il la cherche depuis son téléphone. Voici ce qui doit sauter aux yeux.</p>
<h2>Ce que vous faites, en une phrase</h2>
<p>« Boulangerie artisanale au centre de Vesoul », « Salon de coiffure mixte à Lure » : le visiteur doit comprendre tout de suite qu'il est au bon endroit.</p>
<h2>Vos horaires, à jour</h2>
<p>C'est la première chose regardée. Des horaires faux font perdre un client, et parfois un avis. Ils doivent être visibles sans chercher, et identiques à ceux de votre fiche Google.</p>
<h2>Comment venir et comment vous joindre</h2>
<p>Un plan d'accès, l'adresse et surtout un bouton qui lance l'appel d'un seul geste sur téléphone. Moins il y a d'étapes, plus on vous appelle.</p>
<h2>De vraies photos</h2>
<p>Votre vitrine, vos produits, votre équipe. Des photos de banque d'images se repèrent tout de suite ; les vôtres donnent envie de passer la porte.</p>
<h2>Une action à faire</h2>
<p>Réserver un créneau, commander pour un retrait, demander un devis : choisissez l'action la plus utile pour votre commerce et mettez-la en avant. La réservation en ligne s'ajoute à un site vitrine pour 150 €.</p>
<p>Un site vitrine qui coche tout ça coûte 490 € chez LM Propel, textes rédigés pour vous, en ligne en 1 à 2 semaines.</p>
"""),
    dict(
        slug="prix-site-internet-petite-entreprise",
        title="Combien coûte un site internet pour une petite structure ?",
        seo="Prix d'un site internet pour petite structure – LM Propel",
        short="Agence, plateforme à faire soi-même ou indépendant : ce que vous payez vraiment, au départ et chaque mois.",
        date="9 décembre 2026", read="4 min",
        body="""
<p>« Combien coûte un site ? » est la question qu'on me pose le plus. La réponse dépend surtout de trois choses : qui le fait, ce qu'il doit faire, et ce qui se passe après la mise en ligne.</p>
<h2>Les trois façons de faire</h2>
<p><b>Le faire soi-même</b> avec une plateforme en ligne : peu cher au départ, mais il faut du temps, écrire les textes, choisir les photos, et payer un abonnement chaque mois, souvent plus cher qu'annoncé une fois les options ajoutées.</p>
<p><b>Passer par une agence</b> : un travail complet, mais des devis qui démarrent souvent à plusieurs milliers d'euros, ce qui est rarement adapté à un club ou un petit commerce.</p>
<p><b>Passer par un indépendant</b> : un interlocuteur unique, un prix plus serré, à condition que tout soit clair dès le devis.</p>
<h2>Ce qui fait varier le prix</h2>
<p>Le nombre de pages, les fonctions en ligne (réservation, inscriptions, paiement, petite boutique), la rédaction des textes et les photos. Un bon devis les détaille ligne par ligne.</p>
<h2>N'oubliez pas l'après</h2>
<p>Un site a besoin d'un hébergement, d'un nom de domaine, de sauvegardes et de petites mises à jour. Vérifiez qui s'en occupe, combien ça coûte chaque mois, et surtout à qui appartient le nom de domaine : il doit être à votre nom.</p>
<h2>Les prix chez LM Propel</h2>
<p>Site vitrine 490 €, Site + Automatisation 690 €, textes rédigés compris, à prix fixe. Ensuite, l'abonnement Essentiel (29 € par mois) ou Pro (49 € par mois), sans engagement, avec le nom de domaine à votre nom. Le simulateur de la page Offres vous donne votre prix en 30 secondes.</p>
"""),
]


def write(path, html):
    with open(os.path.join(OUT, path), "w") as f:
        f.write(html)


def card(a):
    return f'''<a class="post" href="/conseils/{a['slug']}"><span class="post-meta">{a['date']} · {a['read']} de lecture</span><h3>{a['title']}</h3><p>{a['short']}</p><span class="link">Lire le conseil</span></a>'''


index = f'''<section class="page-head blue">
<div class="wrap">
<h1>Conseils pour votre site</h1>
<p class="lead">Des articles courts et concrets pour les clubs, les associations, les commerces et les petites entreprises.</p>
</div>
</section>
<section class="sec">
<div class="wrap posts">
<h2 class="sr">Tous les conseils</h2>
{"".join(card(a) for a in ARTICLES)}
</div>
</section>
{CTA}'''
write("conseils.html", page("conseils.html", "Conseils pour votre site internet – LM Propel, Vesoul",
      "Conseils concrets pour le site internet d'un club, d'une association, d'un commerce ou d'une petite entreprise.", None, index))

for a in ARTICLES:
    others = "".join(card(o) for o in ARTICLES if o is not a)
    ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["short"], "datePublished": "2026-12-09", "author": {"@type": "Person", "name": "Léo Mugnier"}, "publisher": {"@type": "Organization", "name": "LM Propel"}, "mainEntityOfPage": f"https://lmpropel.fr/conseils/{a['slug']}"}, ensure_ascii=False) + "</script>"
    body = f'''<section class="page-head blue">
<div class="wrap">
<p class="crumb"><a href="/conseils">Conseils</a></p>
<h1>{a['title']}</h1>
<p class="lead">{a['date']} · {a['read']} de lecture · par Léo Mugnier</p>
</div>
</section>
<section class="sec">
<div class="wrap">
<article class="article">{a['body']}</article>
</div>
</section>
<section class="sec" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>À lire aussi</h2></div>
<div class="posts posts-2">{others}</div>
</div>
</section>
{CTA}'''
    write(f"conseils/{a['slug']}.html", page(f"conseils/{a['slug']}.html", a["seo"], a["short"], None, body, extra=ld))
print("conseils ok")
