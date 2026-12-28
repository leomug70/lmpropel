# Page Branding (logo, identité visuelle). Lancée par pages.py.
import json as _json
from parts import page, CTA, LOGO

FORMULES = [("Logo", 150), ("Identité", 290), ("Identité complète", 450), ("Identité, logo déjà existant", 140), ("Pack Site + Identité", 720)]


def cmd(nom, prix):
    from urllib.parse import quote
    return "/contact?formule=branding&produit=" + quote(f"{nom} ({prix} €)")


OUI = '<span class="ck" aria-label="Oui"></span>'
NON = '<span class="x" aria-label="Non">—</span>'
LIGNES = [
    ("Logo créé pour vous", 1, 1, 1),
    ("Deux séries de retouches", 1, 1, 1),
    ("Fichiers web et impression", 1, 1, 1),
    ("Versions couleur, noir, blanc et icône", 0, 1, 1),
    ("Couleurs et polices choisies", 0, 1, 1),
    ("Mini-charte en PDF, 4 à 6 pages", 0, 1, 1),
    ("Photo de profil et bannière pour vos réseaux", 0, 1, 1),
    ("Carte de visite prête à imprimer", 0, 0, 1),
    ("Signature e-mail et papier à en-tête", 0, 0, 1),
    ("4 modèles de publications", 0, 0, 1),
]
FAQ = [
    ("J'ai déjà un logo, faut-il le refaire\u00a0?", "Non. Pour 140 €, je pars de votre logo actuel et je prépare ses différentes versions, vos couleurs, vos polices, la mini-charte et les visuels de vos réseaux. Il me faut votre logo dans la meilleure qualité disponible."),
    ("Combien de retouches sont comprises ?", "Deux séries de retouches. Au-delà, elles sont facturées 35 € de l'heure, toujours après votre accord."),
    ("L'impression est-elle comprise ?", "Non. Vous recevez des fichiers prêts à imprimer et vous choisissez votre imprimeur."),
    ("À qui appartient le logo ?", "À vous : les droits sur le logo retenu et sur les éléments livrés vous sont cédés par écrit une fois le devis entièrement payé."),
    ("L'offre de lancement s'applique-t-elle ?", "Non, le −50 % porte uniquement sur la création de sites. Il ne se cumule pas avec le Pack Site + Identité, qui a déjà son propre tarif."),
    ("Pouvez-vous animer mon logo ?", "Oui, en option avec chaque formule : 29 € l'animation, livrée en MP4."),
]


def build(write, TRAJ, ul):
    def logo(cls, sq, trait, point):
        return (f'<div class="id-cell {cls}"><svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="{sq}"/>'
                f'<path d="M26 47 H15 V19 L28 34 L44 15 M34 15 H44 V25" fill="none" stroke="{trait}" stroke-width="6.5" stroke-linecap="round" stroke-linejoin="round"/>'
                f'<circle cx="47" cy="46" r="4.5" fill="{point}"/></svg></div>')

    exemple = f'''<div class="id-board">
<figure class="id-logos"><div>{logo("c-w", "#2F5BEA", "#fff", "#FF8A3D")}{logo("c-b", "#fff", "#2F5BEA", "#FF8A3D")}{logo("c-w", "#111", "#fff", "#fff")}{logo("c-k", "#fff", "#111", "#111")}</div><figcaption>Le logo en couleur, sur fond bleu, en noir et en blanc</figcaption></figure>
<figure class="id-colors"><div><span style="background:#2F5BEA;color:#fff">Bleu<b>#2F5BEA</b></span><span style="background:#0F1A3A;color:#fff">Encre<b>#0F1A3A</b></span><span style="background:#FF8A3D;color:#0F1A3A">Orange<b>#FF8A3D</b></span></div><figcaption>Les couleurs, avec leurs codes</figcaption></figure>
<figure class="id-type"><div><p class="id-t1">Space Grotesk</p><p class="id-t2">Inter, pour les textes courants, les devis et les e-mails.</p></div><figcaption>Une police pour les titres, une pour les textes</figcaption></figure>
<figure class="id-card"><div><div class="id-front"><span class="brand">{LOGO}LM Propel</span><p><b>Léo Mugnier</b>Création de sites web<br>06 31 98 03 68<br>contact@lmpropel.fr</p></div></div><figcaption>Une carte de visite</figcaption></figure>
</div>'''

    table = "".join(
        f'<tr><th scope="row">{t}</th><td>{OUI if a else NON}</td><td class="hi">{OUI if b else NON}</td><td>{OUI if c else NON}</td></tr>'
        for t, a, b, c in LIGNES)

    body = f'''<section class="page-head blue">
{TRAJ}
<div class="wrap">
<h1>Votre image,<br>la même partout</h1>
<p class="lead">Logo, couleurs, polices, visuels pour vos réseaux et carte de visite. Trois formules à prix fixe, avec ou sans site internet.</p>
<nav aria-label="Sur cette page"><a href="#formules">Formules</a><a href="#exemple">Exemple</a><a href="#comparer">Comparer</a><a href="#etapes">Étapes</a><a href="#faq">Questions</a></nav>
</div>
</section>

<section class="sec" id="formules">
<div class="wrap">
<h2 class="sr">Les formules</h2>
<div class="plans">
<div class="plan">
<p class="who">Pour démarrer</p>
<h3>Logo</h3>
<p>Un logo créé pour votre activité, avec les fichiers pour le web et l'impression.</p>
<p class="price">150 €</p>
<p class="delay">Environ 2 semaines</p>
{ul(["Plusieurs propositions au choix", "Deux séries de retouches", "Fichiers web et impression"])}
<a class="btn btn-blue" href="{cmd('Logo', 150)}">Demander un devis</a>
</div>
<div class="plan blue">
<p class="who">Pour être reconnu</p>
<h3>Identité</h3>
<p>Votre logo et les règles simples pour l'utiliser partout de la même façon.</p>
<p class="price">290 €</p>
<p class="delay">Environ 3 semaines</p>
{ul(["Tout le Logo", "Versions couleur, noir, blanc et icône", "Vos couleurs et vos polices", "Mini-charte en PDF, 4 à 6 pages", "Photo de profil et bannière pour vos réseaux"])}
<a class="btn btn-orange" href="{cmd('Identité', 290)}">Demander un devis</a>
</div>
<div class="plan">
<p class="who">Pour tout avoir d'un coup</p>
<h3>Identité complète</h3>
<p>L'identité, plus les supports dont vous vous servez au quotidien.</p>
<p class="price">450 €</p>
<p class="delay">Environ 4 semaines</p>
{ul(["Toute l'Identité", "Carte de visite prête à imprimer", "Signature e-mail et papier à en-tête", "4 modèles de publications pour vos réseaux"])}
<a class="btn btn-blue" href="{cmd('Identité complète', 450)}">Demander un devis</a>
</div>
</div>
<p class="note">Animation du logo en option, 29 € l'animation. L'impression n'est pas comprise. TVA non applicable.</p>
</div>
</section>

<section class="sec" style="padding-top:0">
<div class="wrap duo">
<a class="duo-card" href="{cmd('Identité, logo déjà existant', 140)}"><span class="duo-kicker">140 €</span><h2>Vous avez déjà un logo ?</h2><p>Je le garde et je construis l'identité autour : versions, couleurs, polices, mini-charte et visuels pour vos réseaux.</p><span class="link">Demander un devis</span></a>
<a class="duo-card orange" href="{cmd('Pack Site + Identité', 720)}"><span class="duo-kicker">720 € au lieu de 780 €</span><h2>Pack Site + Identité</h2><p>Le Site vitrine et la formule Identité ensemble, pour lancer ou refaire votre image d'un seul coup. 60 € d'économie.</p><span class="link">Demander un devis</span></a>
</div>
</section>

<section class="sec" id="exemple" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Un exemple : mon identité</h2><p>Voici ce que contient une identité, avec celle de LM Propel. La vôtre sera faite pour votre activité.</p></div>
{exemple}
</div>
</section>

<section class="sec" id="comparer" style="padding-top:0">
<div class="wrap">
<div class="head"><h2>Comparez les formules</h2><p>Le prix est fixe et annoncé dans le devis, avant tout engagement.</p></div>
<div class="table-wrap vs-wrap"><table class="vs">
<thead><tr><th scope="col"><span class="sr">Critère</span></th><th scope="col">Logo</th><th scope="col" class="hi">Identité</th><th scope="col"><span class="l">Identité complète</span><span class="s">Complète</span></th></tr>
<tr class="vs-prices"><th scope="row">Prix</th><td>150 €</td><td class="hi">290 €</td><td>450 €</td></tr></thead>
<tbody>{table}</tbody>
</table></div>
</div>
</section>

<section class="sec blue" id="etapes">
<div class="wrap">
<div class="head"><h2>Comment ça se passe</h2><p>Paiement en deux fois : 30 % à la signature, le solde à la livraison des fichiers.</p></div>
<ol class="steps steps-3 on-blue">
<li><h3>On échange</h3><p>Votre activité, vos clients, vos goûts et ce que vous ne voulez pas.</p></li>
<li><h3>Vous choisissez</h3><p>Je vous présente plusieurs pistes de logo, puis on affine celle que vous retenez.</p></li>
<li><h3>Vous recevez vos fichiers</h3><p>Tout est rangé et prêt à utiliser, pour le web et pour l'imprimeur.</p></li>
</ol>
</div>
</section>

<section class="sec" id="faq">
<div class="wrap">
<div class="head"><h2>Questions fréquentes</h2></div>
<div class="faq">
{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQ)}
</div>
</div>
</section>

{CTA}'''
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Service", "name": "Identité visuelle et branding", "provider": {"@type": "ProfessionalService", "name": "LM Propel", "url": "https://lmpropel.fr/"}, "areaServed": "France",
         "offers": [{"@type": "Offer", "name": n, "price": str(p), "priceCurrency": "EUR", "url": "https://lmpropel.fr/branding"} for n, p in FORMULES]},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]}
    write("branding.html", page("branding.html", "Branding, logo et identité visuelle à Vesoul – LM Propel",
          "Logo 150 €, identité visuelle 290 €, identité complète 450 € : couleurs, polices, charte, réseaux et carte de visite. Prix fixe, à Vesoul et partout en France.",
          "branding", body, extra='<script type="application/ld+json">' + _json.dumps(ld, ensure_ascii=False) + '</script>'))
