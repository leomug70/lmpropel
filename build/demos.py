import re
"""Trois sites de démonstration réalistes (entreprises fictives), photos Unsplash."""
import os as _os
OUT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))) + "/"


def img(pid, w=1200, h=None):
    return f"https://images.unsplash.com/photo-{pid}?auto=format&fit=crop&w={w}{'&h=' + str(h) if h else ''}&q=70"


def dims(page):
    def f(m):
        tag=m.group(0)
        if ' width=' in tag: return tag
        w=re.search(r'[?&]w=(\d+)',tag); h=re.search(r'[?&]h=(\d+)',tag)
        w=int(w.group(1)) if w else 1200; h=int(h.group(1)) if h else round(w*2/3)
        return tag[:-1]+f' width="{w}" height="{h}">'
    return re.sub(r'<img [^>]*unsplash[^>]*>',f,page)


def banner(kind):
    return f'''<div class="demo-bar">Site de démonstration réalisé par <a href="/">LM Propel</a> · {kind} fictif, coordonnées d'exemple · <a href="/realisations">← retour</a></div>'''


HEAD = '''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<link rel="icon" href="data:image/svg+xml,{icon}">
<link href="/gcss?{fonts}" rel="stylesheet">
<style>{css}</style>
</head>
<body>
'''

BASE_CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;font-family:var(--f-text);color:var(--ink);background:var(--bg);font-size:17px;line-height:1.6;overflow-x:clip}
img{max-width:100%;display:block}
nav a{display:inline-flex;align-items:center;min-height:44px}a{color:inherit}
.demo-bar{background:#111;color:#ddd;font:13px/1.4 system-ui,sans-serif;text-align:center;padding:8px 12px}.demo-bar a{color:#fff}
.w{max-width:1160px;margin:0 auto;padding:0 clamp(18px,4vw,36px)}
h1,h2,h3{font-family:var(--f-head);margin:0;line-height:1.08}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:0 22px;border-radius:var(--r);font-weight:600;text-decoration:none;border:2px solid transparent;cursor:pointer;font:inherit;font-weight:600;transition:transform .15s,background .2s}
.btn:hover{transform:translateY(-1px)}.btn:active{transform:none}
section{padding:clamp(56px,8vw,96px) 0}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.credit{font-size:13px;opacity:.7}
:focus-visible{outline:3px solid var(--acc);outline-offset:3px}
@media (prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}}
"""

# ------------------------------------------------------------------ Boulangerie
B_CSS = BASE_CSS + """
:root{--bg:#FBF6EE;--ink:#3B2416;--muted:#7A5E4B;--acc:#B5482E;--card:#fff;--line:#EADFCF;--r:999px;--f-head:'Fraunces',Georgia,serif;--f-text:'Inter',system-ui,sans-serif}
header{position:sticky;top:0;z-index:10;background:rgba(251,246,238,.96);backdrop-filter:blur(6px);border-bottom:1px solid var(--line)}
header .w{display:flex;align-items:center;justify-content:space-between;height:68px;gap:16px}
.logo{font-family:var(--f-head);font-size:24px;font-weight:800;text-decoration:none;letter-spacing:-.01em}.logo small{display:block;font:500 12px/1 var(--f-text);letter-spacing:.12em;color:var(--muted);margin-top:3px}
nav{display:flex;gap:22px;align-items:center}nav a{text-decoration:none;font-weight:500}nav a:hover{color:var(--acc)}
.b-prim{background:var(--acc);color:#fff}.b-prim:hover{background:#9E3B24}.b-sec{border-color:var(--ink)}
.hero{padding:0;position:relative;min-height:min(78vh,640px);display:grid;align-items:end;color:#fff}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,15,5,.05) 30%,rgba(30,15,5,.75))}
.hero .w{position:relative;z-index:1;padding-bottom:clamp(32px,6vw,64px);width:100%}
.hero h1{font-size:clamp(40px,6vw,76px);max-width:13ch;font-weight:800}
.hero p{max-width:34em;font-size:19px;margin:14px 0 24px}
.today{display:inline-flex;gap:10px;align-items:center;background:#fff;color:var(--ink);border-radius:999px;padding:8px 16px;font-weight:600;font-size:15px;margin-bottom:18px}
.today i{width:9px;height:9px;border-radius:50%;background:#2E8B57}
.cols{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px}
.prod{background:var(--card);border-radius:18px;overflow:hidden;border:1px solid var(--line)}
.strip{display:grid;grid-template-columns:2fr 1fr;gap:16px;margin-top:28px}.strip img{width:100%;height:100%;object-fit:cover;border-radius:18px;aspect-ratio:2/1}.strip img+img{aspect-ratio:auto}@media (max-width:700px){.strip{grid-template-columns:1fr}.strip img+img{aspect-ratio:4/3}}
.prod div{padding:16px 18px 18px}.prod h3{font-size:20px}.prod p{margin:4px 0 8px;color:var(--muted);font-size:15px}.prod b{color:var(--acc)}
.head{display:flex;justify-content:space-between;align-items:end;gap:20px;margin-bottom:28px;flex-wrap:wrap}.head h2{font-size:clamp(30px,4vw,46px)}
.tabs{display:flex;gap:8px;flex-wrap:wrap}.tabs button{font:inherit;font-size:15px;border:1px solid var(--line);background:#fff;border-radius:999px;padding:8px 16px;cursor:pointer}.tabs button[aria-selected=true]{background:var(--ink);color:#fff;border-color:var(--ink)}
.split{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(28px,5vw,64px);align-items:center}
.split img{border-radius:24px;aspect-ratio:4/5;object-fit:cover;width:100%;height:auto}
.order{background:#fff;border-radius:24px;padding:clamp(22px,3vw,34px);border:1px solid var(--line)}
.line{display:flex;align-items:center;justify-content:space-between;gap:12px;padding:12px 0;border-bottom:1px dashed var(--line)}
.line span small{display:block;color:var(--muted);font-size:14px}
.qty{display:flex;align-items:center;gap:6px}.qty button{width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:var(--bg);font-size:18px;cursor:pointer}.qty output{min-width:22px;text-align:center;font-weight:600}
.order select{width:100%;font:inherit;padding:12px;border-radius:12px;border:1px solid var(--line);margin:14px 0}
.tot{display:flex;justify-content:space-between;font-size:20px;font-weight:700;margin:6px 0 16px}
.ok{background:#EAF5EE;border-radius:14px;padding:14px;margin-top:14px;display:none}.ok.on{display:block}
.info{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
.info > div{background:#fff;border:1px solid var(--line);border-radius:20px;padding:24px}
.info h3{font-size:22px;margin-bottom:10px}
dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 16px}dt{font-weight:600}dd{margin:0;color:var(--muted)}dd.closed{color:var(--acc)}
.revs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.rev{background:#fff;border-radius:20px;padding:22px;border:1px solid var(--line)}.rev b{color:#8A6100;letter-spacing:2px}.rev p{margin:8px 0}.rev small{color:var(--muted)}
footer{background:var(--ink);color:#EFE3D3;padding:40px 0}footer .w{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
.burger{display:none}
@media (max-width:900px){.cols{grid-template-columns:1fr 1fr}.split,.info,.revs{grid-template-columns:1fr}nav .hide{display:none}}
@media (max-width:520px){.cols{grid-template-columns:1fr 1fr;gap:12px}.prod h3{font-size:17px}nav a:not(.btn){display:none}}
"""

BREAD = [
    ("pain", "Baguette de tradition", "Farine Label Rouge, pétrie le matin", "1,30 €", "567752588693-ad10a647c5a3"),
    ("pain", "Pain de campagne au levain", "500 g, croûte épaisse, se garde 4 jours", "3,90 €", "1541709521-b9bae54e4aae"),
    ("viennoiserie", "Croissant au beurre AOP", "Beurre Charentes-Poitou", "1,20 €", "1767379755386-1b213fb63c07"),
    ("viennoiserie", "Pain au chocolat", "Deux barres de chocolat noir", "1,35 €", "1643944471768-2d2eac3afb6d"),
    ("patisserie", "Flan pâtissier", "La part, vanille de Madagascar", "3,20 €", "1620830958756-46335282c574"),
    ("patisserie", "Tarte aux pommes", "6 parts, sur commande la veille", "18,00 €", "1546237769-6f84ec1a512a"),
    ("pain", "Pain aux céréales", "Graines de lin, tournesol, sésame", "2,80 €", "1599819055803-717bba43890f"),
    ("viennoiserie", "Chausson aux pommes", "Compote maison", "1,90 €", "1770650195496-f8b577782ca3"),
]
ORDER = [("Baguette de tradition", 1.30), ("Croissant au beurre", 1.20), ("Pain au chocolat", 1.35), ("Pain de campagne", 3.90), ("Flan pâtissier (part)", 3.20)]

bake = HEAD.format(title="Maison Bernardin · Boulangerie Pâtisserie à Vesoul", desc="Boulangerie artisanale : pains au levain, viennoiseries pur beurre, commande en ligne et retrait en boutique.",
                   icon="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%23B5482E'/%3E%3Ctext x='32' y='43' font-size='30' text-anchor='middle' fill='white' font-family='Georgia'%3EB%3C/text%3E%3C/svg%3E",
                   fonts="family=Fraunces:opsz,wght@9..144,600;9..144,800&family=Inter:wght@400;500;600;700&display=swap", css=B_CSS)
bake += banner("commerce") + f'''
<header><div class="w"><a class="logo" href="#">Maison Bernardin<small>BOULANGERIE · PÂTISSERIE</small></a>
<nav><a href="#produits">Nos produits</a><a class="hide" href="#infos">Horaires</a><a class="btn b-prim" href="#commande">Commander</a></nav></div></header>
<section class="hero"><img src="{img('1541709521-b9bae54e4aae', 1800)}" alt="Étagères de pains et de miches dans la boutique"><div class="w">
<span class="today"><i></i>Ouvert aujourd'hui de 6 h 30 à 19 h 30</span>
<h1>Le pain du quartier, depuis 1987.</h1>
<p>Trois générations de boulangers rue des Écoles. Levain naturel, farines de moulins de la région, et une fournée chaude à 16 h pour le goûter.</p>
<a class="btn b-prim" href="#commande">Commander pour demain</a></div></section>

<section id="produits"><div class="w">
<div class="head"><h2>Au comptoir cette semaine</h2>
<div class="tabs" role="tablist" aria-label="Catégories"><button role="tab" aria-selected="true" data-cat="tout">Tout</button><button role="tab" aria-selected="false" data-cat="pain">Pains</button><button role="tab" aria-selected="false" data-cat="viennoiserie">Viennoiseries</button><button role="tab" aria-selected="false" data-cat="patisserie">Pâtisseries</button></div></div>
<div class="cols" id="grid">
{''.join(f'<article class="prod" data-cat="{c}"><div><h3>{n}</h3><p>{d}</p><b>{pr}</b></div></article>' for c, n, d, pr, p in BREAD)}
</div>
<div class="strip"><img src="{img('1567752588693-ad10a647c5a3', 1200, 600)}" alt="Le comptoir et ses viennoiseries" loading="lazy"><img src="{img('1599819055803-717bba43890f', 800, 600)}" alt="Pain emballé dans un sac en papier" loading="lazy"></div>
</div></section>

<section id="commande" style="background:#F3E9DA"><div class="w split">
<div class="order">
<h2 style="font-size:clamp(28px,3.4vw,40px)">Commandez, on vous le met de côté</h2>
<p style="color:var(--muted)">Commande avant 19 h pour le lendemain. Vous payez au retrait, en boutique.</p>
{''.join(f'<div class="line"><span>{n}<small>{str(p).replace(".", ",")}0 €</small></span><span class="qty"><button type="button" data-d="-1" aria-label="Retirer">−</button><output data-p="{p}">0</output><button type="button" data-d="1" aria-label="Ajouter">+</button></span></div>' for n, p in ORDER)}
<label class="sr" for="slot">Heure de retrait</label>
<select id="slot"><option>Retrait demain entre 7 h et 9 h</option><option>Retrait demain entre 11 h et 13 h</option><option>Retrait demain entre 16 h et 19 h</option></select>
<div class="tot"><span>Total</span><span id="tot">0,00 €</span></div>
<button class="btn b-prim" type="button" id="go" style="width:100%">Valider ma commande</button>
<div class="ok" id="ok" role="status"></div>
</div>
<img src="{img('1767379755386-1b213fb63c07', 900, 1125)}" alt="Croissants et viennoiseries en vitrine" loading="lazy">
</div></section>

<section id="infos"><div class="w">
<div class="head"><h2>Nous trouver</h2></div>
<div class="info">
<div><h3>Horaires</h3><dl><dt>Lundi</dt><dd class="closed">Fermé</dd><dt>Mardi – Vendredi</dt><dd>6 h 30 – 13 h, 15 h 30 – 19 h 30</dd><dt>Samedi</dt><dd>6 h 30 – 19 h 30</dd><dt>Dimanche</dt><dd>7 h – 12 h 30</dd></dl></div>
<div><h3>Adresse</h3><p>8 rue des Écoles<br>70000 Vesoul</p><p style="color:var(--muted);font-size:15px">Stationnement gratuit 20 min devant la boutique.</p></div>
<div><h3>Contact</h3><p><a href="tel:+33300000000">03 00 00 00 00</a><br>Commandes spéciales (gâteaux, pièces montées) : 48 h à l'avance.</p></div>
</div></div></section>

<section style="padding-top:0"><div class="w">
<div class="head"><h2>Ce qu'en disent nos clients</h2><span style="color:var(--muted)">4,8 / 5 sur 212 avis</span></div>
<div class="revs">
<div class="rev"><b>★★★★★</b><p>La meilleure tradition du coin, et le flan est une tuerie. Pratique de pouvoir commander la veille.</p><small>Julien, il y a 2 semaines</small></div>
<div class="rev"><b>★★★★★</b><p>Accueil toujours souriant, même le dimanche matin quand il y a la queue jusqu'au trottoir.</p><small>Martine, il y a 1 mois</small></div>
<div class="rev"><b>★★★★☆</b><p>Pain au levain excellent. Les viennoiseries partent vite : passez tôt le samedi !</p><small>Karim, il y a 3 mois</small></div>
</div></div></section>

<footer><div class="w"><span>© 2026 Maison Bernardin · 8 rue des Écoles, Vesoul</span><span class="credit">Photos : Unsplash · Site réalisé par LM Propel</span></div></footer>
<script>
(function(){{
 var tabs=document.querySelectorAll('[data-cat][role=tab]');tabs.forEach(function(t){{t.onclick=function(){{tabs.forEach(function(x){{x.setAttribute('aria-selected',x===t)}});document.querySelectorAll('.prod').forEach(function(p){{p.hidden=t.dataset.cat!=='tout'&&p.dataset.cat!==t.dataset.cat}})}}}});
 var eur=function(n){{return n.toFixed(2).replace('.',',')+' €'}};
 function sum(){{var s=0;document.querySelectorAll('.qty output').forEach(function(o){{s+=o.value*o.dataset.p}});document.getElementById('tot').textContent=eur(s);return s}}
 document.querySelectorAll('.qty button').forEach(function(b){{b.onclick=function(){{var o=b.parentNode.querySelector('output');o.value=Math.max(0,Math.min(30,+o.value+ +b.dataset.d));sum()}}}});
 document.querySelectorAll('.qty output').forEach(function(o){{o.value=0}});
 document.getElementById('go').onclick=function(){{var s=sum(),ok=document.getElementById('ok');ok.classList.add('on');ok.textContent=s?'Commande mise de côté ('+eur(s)+'). '+document.getElementById('slot').value+'. Un SMS vous le rappellera. (démonstration)':'Ajoutez au moins un produit.'}};
}})();
</script>
</body></html>'''
open(OUT + "DemoBoulangerie.dc.html", "w").write(dims(bake))

# ------------------------------------------------------------------ Club
C_CSS = BASE_CSS + """
:root{--bg:#fff;--ink:#0E1F17;--muted:#56665E;--acc:#F2C230;--green:#0F5132;--line:#E3E9E5;--r:8px;--f-head:'Barlow Condensed','Arial Narrow',sans-serif;--f-text:'Inter',system-ui,sans-serif}
header{background:var(--green);color:#fff;position:sticky;top:0;z-index:10}
header .w{display:flex;align-items:center;justify-content:space-between;height:66px;gap:16px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;font-family:var(--f-head);font-weight:800;font-size:24px;text-transform:uppercase;letter-spacing:.02em}
.crest{width:36px;height:40px}
nav{display:flex;gap:20px;align-items:center}nav a{text-decoration:none;font-weight:500}nav a:hover{color:var(--acc)}
.b-y{background:var(--acc);color:#1B1400}.b-y:hover{background:#FFD447}.b-o{border-color:#fff;color:#fff}
.hero{position:relative;padding:0;color:#fff;min-height:min(80vh,660px);display:grid;align-items:center}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,40,24,.9),rgba(6,40,24,.35) 65%,rgba(6,40,24,.1))}
.hero .w{position:relative;z-index:1;width:100%}
.hero .k{display:inline-block;background:var(--acc);color:#1B1400;font-weight:700;font-size:14px;padding:5px 12px;border-radius:4px;margin-bottom:16px}
.hero h1{font-size:clamp(46px,7vw,92px);text-transform:uppercase;font-weight:800;max-width:11ch;line-height:.95}
.hero p{max-width:30em;font-size:19px;margin:16px 0 26px;color:#E5F1EA}
.ctas{display:flex;gap:12px;flex-wrap:wrap}
.score{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:16px;background:var(--green);color:#fff;border-radius:12px;padding:24px}
.score .t{font-family:var(--f-head);font-size:24px;font-weight:700;text-transform:uppercase}.score .t:last-child{text-align:right}
.score .n{font-family:var(--f-head);font-size:54px;font-weight:800;color:var(--acc)}
.two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:24px}
.card{border:1px solid var(--line);border-radius:12px;padding:22px}
h2{font-size:clamp(34px,4.4vw,54px);text-transform:uppercase;font-weight:800;margin-bottom:22px}
table{width:100%;border-collapse:collapse;font-size:16px}th,td{text-align:left;padding:12px 8px;border-bottom:1px solid var(--line)}th{font-size:13px;text-transform:uppercase;color:var(--muted);letter-spacing:.04em}
.dom{font-weight:700;color:var(--green)}
.teams{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px}
.team{border:1px solid var(--line);border-radius:12px;overflow:hidden}.team div{padding:18px}.team h3{font-size:28px;text-transform:uppercase}.team p{margin:4px 0;color:var(--muted);font-size:15px}
.team img{aspect-ratio:16/9;object-fit:cover;width:100%}
.ins{background:#F4F7F5}
.prices{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin-bottom:28px}
.price{background:#fff;border-radius:12px;padding:18px;border:1px solid var(--line)}.price b{display:block;font-family:var(--f-head);font-size:40px;color:var(--green)}
form{background:#fff;border-radius:12px;padding:clamp(20px,3vw,32px);border:1px solid var(--line);display:grid;grid-template-columns:1fr 1fr;gap:14px}
form label{display:grid;gap:6px;font-weight:600;font-size:15px}form input,form select{font:inherit;padding:12px;border:1px solid #C9D3CD;border-radius:8px}
form .full{grid-column:1/-1}
form input[type=checkbox]{width:22px;height:22px;vertical-align:-5px;margin-right:8px}
form .full span{display:inline-flex;align-items:center;min-height:44px;font-weight:500}
.ok{grid-column:1/-1;background:#EAF5EE;border-radius:8px;padding:14px;display:none}.ok.on{display:block}
.news{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}.news article{border-top:4px solid var(--acc);padding-top:14px}.news small{color:var(--muted)}.news h3{font-size:26px;margin:6px 0}
.spons{display:flex;flex-wrap:wrap;gap:12px}.spons span{border:1px solid var(--line);border-radius:8px;padding:14px 20px;font-weight:600;color:var(--muted)}
footer{background:var(--ink);color:#CFDAD3;padding:40px 0}footer .w{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}
@media (max-width:900px){.two,.teams,.news{grid-template-columns:1fr}.prices{grid-template-columns:1fr 1fr}nav a:not(.btn){display:none}form{grid-template-columns:1fr}}
"""
CREST = '<svg class="crest" viewBox="0 0 36 40" aria-hidden="true"><path d="M18 1 34 6v14c0 10-7 16-16 19C9 36 2 30 2 20V6z" fill="#F2C230"/><path d="M18 5 30 9v11c0 8-5 13-12 15C11 33 6 28 6 20V9z" fill="#0F5132"/><path d="M10 22h16M18 12v20" stroke="#F2C230" stroke-width="3"/></svg>'
club = HEAD.format(title="ES Val de Durgeon · Club de football", desc="Club de football amateur : école de foot dès 5 ans, équipes jeunes et seniors, inscriptions en ligne.",
                   icon="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 36 40'%3E%3Cpath d='M18 1 34 6v14c0 10-7 16-16 19C9 36 2 30 2 20V6z' fill='%230F5132'/%3E%3C/svg%3E",
                   fonts="family=Barlow+Condensed:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap", css=C_CSS)
club += banner("club") + f'''
<header><div class="w"><a class="logo" href="#">{CREST}ES Val de Durgeon</a>
<nav><a href="#matchs">Matchs</a><a href="#equipes">Équipes</a><a href="#actus">Actus</a><a class="btn b-y" href="#inscription">S'inscrire</a></nav></div></header>
<section class="hero"><img src="{img('1598880513655-d1c6d4b2dfbf', 1800)}" alt="Match de jeunes sur le terrain"><div class="w">
<span class="k">Saison 2026 – 2027 · inscriptions ouvertes</span>
<h1>Le foot, ensemble, depuis 1962.</h1>
<p>280 licenciés, 14 équipes de U7 aux vétérans, et un club-house ouvert les soirs d'entraînement. Venez faire un essai, les deux premières séances sont gratuites.</p>
<div class="ctas"><a class="btn b-y" href="#inscription">Inscrire mon enfant</a><a class="btn b-o" href="#matchs">Voir le calendrier</a></div></div></section>

<section id="matchs"><div class="w two">
<div><h2>Dernier résultat</h2>
<div class="score"><span class="t">ES Val de Durgeon</span><span class="n">3 – 1</span><span class="t">AS Rioz</span></div>
<p style="color:var(--muted)">Seniors A · District 1 · samedi 5 décembre. Buts : Mehdi B. (2), Lucas F.</p></div>
<div><h2>Prochains matchs</h2>
<table><thead><tr><th>Date</th><th>Équipe</th><th>Match</th></tr></thead><tbody>
<tr><td>Sam. 12/12 · 14 h</td><td>U13</td><td><span class="dom">Domicile</span> contre FC Gray</td></tr>
<tr><td>Sam. 12/12 · 15 h 30</td><td>U15</td><td>À Lure contre US Lure</td></tr>
<tr><td>Dim. 13/12 · 15 h</td><td>Seniors A</td><td><span class="dom">Domicile</span> contre ASM Luxeuil</td></tr>
<tr><td>Dim. 13/12 · 10 h</td><td>Vétérans</td><td>À Port-sur-Saône</td></tr>
</tbody></table></div>
</div></section>

<section id="equipes" style="padding-top:0"><div class="w">
<h2>Nos équipes</h2>
<div class="teams">
<article class="team"><img src="{img('1622659097509-4d56de14539e', 800, 450)}" alt="Enfants à l'entraînement" loading="lazy"><div><h3>École de foot U7 – U11</h3><p>Mercredi 14 h – 15 h 30 · Samedi plateaux</p><p>Responsable : Sandrine M.</p></div></article>
<article class="team"><img src="{img('1600077063877-22118d6290eb', 800, 450)}" alt="Match de jeunes" loading="lazy"><div><h3>U13 – U18</h3><p>Mardi et jeudi 18 h – 19 h 30</p><p>Responsable : Karim A.</p></div></article>
<article class="team"><img src="{img('1579952363873-27f3bade9f55', 800, 450)}" alt="Ballon sur la pelouse" loading="lazy"><div><h3>Seniors et vétérans</h3><p>Mercredi et vendredi 19 h 30 – 21 h</p><p>Responsable : Thierry B.</p></div></article>
</div></div></section>

<section id="inscription" class="ins"><div class="w">
<h2>Inscription en ligne</h2>
<div class="prices">
<div class="price">U7 – U9<b>110 €</b>Short et chaussettes offerts</div>
<div class="price">U10 – U13<b>130 €</b>Survêtement offert</div>
<div class="price">U14 – U18<b>140 €</b>Survêtement offert</div>
<div class="price">Seniors<b>160 €</b>Assurance comprise</div>
</div>
<form id="f" novalidate>
<label>Nom et prénom du joueur<input name="n" required autocomplete="name"></label>
<label>Date de naissance<input name="d" required placeholder="JJ/MM/AAAA" inputmode="numeric"></label>
<label>Catégorie<select name="c"><option>U7 – U9</option><option>U10 – U13</option><option>U14 – U18</option><option>Seniors</option></select></label>
<label>E-mail des parents<input name="e" type="email" required autocomplete="email"></label>
<label class="full"><span><input type="checkbox" name="pay"> Payer la cotisation en 3 fois</span></label>
<button class="btn b-y full" type="submit">Envoyer l'inscription</button>
<div class="ok" id="ok" role="status"></div>
</form>
<p style="color:var(--muted);font-size:15px;margin-top:12px">Pass'Sport accepté (50 € de réduction). Certificat médical à fournir au premier entraînement.</p>
</div></section>

<section id="actus"><div class="w">
<h2>Actualités</h2>
<div class="news">
<article><small>8 décembre</small><h3>Tournoi de Noël des U9</h3><p>16 équipes attendues au gymnase le 19 décembre. Buvette et vente de crêpes au profit de l'école de foot.</p></article>
<article><small>1er décembre</small><h3>Les U15 qualifiés en coupe</h3><p>Victoire 2 – 0 à Héricourt : prochain tour en janvier, à domicile.</p></article>
<article><small>24 novembre</small><h3>On cherche des éducateurs</h3><p>Le club finance la formation. Contactez le bureau si vous avez un peu de temps le mercredi.</p></article>
</div>
<h2 style="font-size:28px;margin:48px 0 16px">Nos partenaires</h2>
<div class="spons"><span>Garage Marchal</span><span>Boulangerie Bernardin</span><span>Crédit Mutuel Vesoul</span><span>Intermarché</span><span>Pizzeria Da Lino</span></div>
</div></section>

<footer><div class="w"><span>ES Val de Durgeon · Stade municipal, chemin des Prés · 70000 Vesoul</span><span class="credit">Photos : Unsplash · Site réalisé par LM Propel</span></div></footer>
<script>
document.getElementById('f').addEventListener('submit',function(e){{e.preventDefault();var f=e.target,ok=document.getElementById('ok');
if(!f.n.value||!f.e.value||!/@/.test(f.e.value)){{ok.classList.add('on');ok.textContent='Complétez le nom du joueur et un e-mail valide.';return}}
ok.classList.add('on');ok.textContent='Inscription reçue pour '+f.n.value+' ('+f.c.value+'). Le responsable de catégorie vous écrit sous 48 h. (démonstration)';}});
</script>
</body></html>'''
open(OUT + "DemoClub.dc.html", "w").write(dims(club))

# ------------------------------------------------------------------ Coiffure
S_CSS = BASE_CSS + """
:root{--bg:#F8F4F1;--ink:#231F20;--muted:#6E6461;--acc:#9C5D5F;--line:#E8DED9;--r:2px;--f-head:'Playfair Display',Georgia,serif;--f-text:'Inter',system-ui,sans-serif}
header{position:sticky;top:0;z-index:10;background:rgba(248,244,241,.95);border-bottom:1px solid var(--line)}
header .w{display:flex;align-items:center;justify-content:space-between;height:70px}
.logo{font-family:var(--f-head);font-size:26px;text-decoration:none;font-style:italic}
nav{display:flex;gap:24px;align-items:center}nav a{text-decoration:none;font-size:15px;letter-spacing:.02em}
.b-a{background:var(--ink);color:#fff}.b-a:hover{background:var(--acc)}
.hero{padding-top:clamp(32px,5vw,64px)}
.hero .w{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,5vw,64px);align-items:center}
.hero h1{font-size:clamp(40px,5.6vw,72px);font-weight:500}.hero h1 em{color:var(--acc)}
.hero p{font-size:19px;color:var(--muted);margin:18px 0 26px;max-width:30em}
.hero img{aspect-ratio:4/5;object-fit:cover;width:100%;height:auto}
.stars{margin-top:18px;font-size:15px;color:var(--muted)}.stars b{color:#7D6227;letter-spacing:2px}
h2{font-size:clamp(32px,4vw,48px);font-weight:500;margin-bottom:26px}
.menu{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:10px 56px}
.menu h3{font-family:var(--f-text);font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--acc);margin:16px 0 4px}
.row{display:flex;justify-content:space-between;gap:16px;padding:11px 0;border-bottom:1px solid var(--line)}.row small{display:block;color:var(--muted);font-size:14px}.row b{font-weight:600;white-space:nowrap}
.team{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.team figure{margin:0;border-top:2px solid var(--ink);padding-top:16px}.team img{aspect-ratio:1;object-fit:cover;width:100%}.team figcaption{margin-top:10px}.team figcaption b{display:block;font-family:var(--f-head);font-size:22px;font-weight:500}.team figcaption span{color:var(--muted);font-size:15px}
.book{background:#fff;border:1px solid var(--line);padding:clamp(22px,3vw,36px)}
.step{margin-bottom:20px}.step p{font-weight:600;margin:0 0 8px}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips button{font:inherit;font-size:15px;border:1px solid var(--line);background:var(--bg);padding:9px 14px;cursor:pointer}.chips button[aria-pressed=true]{background:var(--ink);color:#fff;border-color:var(--ink)}.chips button:disabled{opacity:.35;text-decoration:line-through;cursor:not-allowed}
.ok{background:#F1E6E6;padding:14px;margin-top:14px;display:none}.ok.on{display:block}
.gal{display:grid;grid-template-columns:2fr 1fr 1fr;gap:12px}.gal img{width:100%;height:100%;object-fit:cover;aspect-ratio:1}.gal img:first-child{aspect-ratio:auto;grid-row:span 2}
.inf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
dl{margin:0;display:grid;grid-template-columns:auto 1fr;gap:6px 16px}dt{font-weight:600}dd{margin:0;color:var(--muted)}
footer{border-top:1px solid var(--line);padding:32px 0}footer .w{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;color:var(--muted);font-size:15px}
@media (max-width:900px){.hero .w,.menu,.team,.inf{grid-template-columns:1fr}.gal{grid-template-columns:1fr 1fr}.gal img:first-child{grid-column:span 2;grid-row:auto;aspect-ratio:16/10}nav a:not(.btn){display:none}}
"""
SERV = [
    ("Femme", [("Shampoing, coupe, brushing", "Cheveux courts à mi-longs", "42 €"), ("Shampoing, coupe, brushing", "Cheveux longs", "49 €"), ("Brushing seul", "", "26 €")]),
    ("Homme et enfant", [("Coupe homme", "Shampoing compris", "22 €"), ("Coupe et barbe", "", "30 €"), ("Enfant – de 12 ans", "", "15 €")]),
    ("Couleur", [("Couleur racines", "Avec brushing", "58 €"), ("Balayage", "Avec soin et brushing", "à partir de 85 €"), ("Gloss / patine", "", "25 €")]),
    ("Soins", [("Soin profond Kérastase", "15 minutes au bac", "12 €"), ("Lissage brésilien", "Sur devis après diagnostic", "dès 150 €")]),
]
salon = HEAD.format(title="Salon Clémence · Coiffure mixte à Vesoul", desc="Salon de coiffure mixte : coupe, couleur, balayage et soins. Réservation en ligne 24 h/24.",
                    icon="%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' fill='%23231F20'/%3E%3Ctext x='32' y='44' font-size='34' text-anchor='middle' fill='white' font-family='Georgia' font-style='italic'%3EC%3C/text%3E%3C/svg%3E",
                    fonts="family=Playfair+Display:ital,wght@0,500;1,500&family=Inter:wght@400;500;600&display=swap", css=S_CSS)
salon += banner("salon") + f'''
<header><div class="w"><a class="logo" href="#">Salon Clémence</a>
<nav><a href="#tarifs">Tarifs</a><a href="#equipe">L'équipe</a><a href="#infos">Infos</a><a class="btn b-a" href="#rdv">Prendre rendez-vous</a></nav></div></header>
<section class="hero"><div class="w">
<div><h1>Coiffure mixte, <em>sans rendez-vous</em> le samedi matin.</h1>
<p>Coupe, couleur et balayage dans un salon lumineux de quatre fauteuils. On prend le temps du diagnostic, et on vous dit franchement ce qui ira à vos cheveux.</p>
<a class="btn b-a" href="#rdv">Réserver en ligne</a>
<p class="stars"><b>★★★★★</b> 4,9 sur Google · 186 avis</p></div>
<img src="{img('1580618672591-eb180b1a973f', 1000, 1250)}" alt="Coiffeuse faisant un brushing à une cliente">
</div></section>

<section id="tarifs"><div class="w">
<h2>Prestations et tarifs</h2>
<div class="menu">
{''.join('<div><h3>' + cat + '</h3>' + ''.join(f'<div class="row"><span>{n}{f"<small>{d}</small>" if d else ""}</span><b>{p}</b></div>' for n, d, p in rows) + '</div>' for cat, rows in SERV)}
</div>
<p style="color:var(--muted);font-size:15px;margin-top:18px">Tarif étudiant : −10 % sur présentation de la carte, du mardi au jeudi.</p>
</div></section>

<section id="rdv" style="background:#EFE6E1"><div class="w">
<h2>Prendre rendez-vous</h2>
<div class="book">
<div class="step"><p>1. Prestation</p><div class="chips" data-g="s"><button type="button" aria-pressed="true">Coupe femme</button><button type="button" aria-pressed="false">Coupe homme</button><button type="button" aria-pressed="false">Couleur</button><button type="button" aria-pressed="false">Balayage</button></div></div>
<div class="step"><p>2. Jour</p><div class="chips" data-g="d"><button type="button" aria-pressed="true">Mar. 15</button><button type="button" aria-pressed="false">Mer. 16</button><button type="button" aria-pressed="false">Jeu. 17</button><button type="button" aria-pressed="false">Ven. 18</button><button type="button" aria-pressed="false">Sam. 19</button></div></div>
<div class="step"><p>3. Heure</p><div class="chips" data-g="h"><button type="button" aria-pressed="false" disabled>9 h 00</button><button type="button" aria-pressed="true">9 h 45</button><button type="button" aria-pressed="false">10 h 30</button><button type="button" aria-pressed="false" disabled>11 h 15</button><button type="button" aria-pressed="false">14 h 00</button><button type="button" aria-pressed="false">15 h 30</button><button type="button" aria-pressed="false">17 h 00</button></div></div>
<button class="btn b-a" type="button" id="go">Confirmer le rendez-vous</button>
<div class="ok" id="ok" role="status"></div>
</div></div></section>

<section id="equipe"><div class="w">
<h2>L'équipe</h2>
<div class="team">
<figure><figcaption><b>Clémence</b><span>Gérante, spécialiste couleur et balayage. 15 ans de métier, formée chez L'Oréal Professionnel.</span></figcaption></figure>
<figure><figcaption><b>Yanis</b><span>Coupes homme, dégradés et barbe. Le samedi matin sans rendez-vous, c'est lui.</span></figcaption></figure>
<figure><figcaption><b>Léa</b><span>Coiffures de mariage et chignons, essai à domicile possible.</span></figcaption></figure>
</div></div></section>

<section style="padding-top:0"><div class="w gal">
<img src="{img('1781450090585-1a511b7066d9', 900)}" alt="Le salon, ses fauteuils et ses miroirs" loading="lazy">
<img src="{img('1761839256791-6a93f89fb8b0', 600, 600)}" alt="Cliente installée au fauteuil" loading="lazy">
<img src="{img('1634449571010-02389ed0f9b0', 600, 600)}" alt="Shampoing au bac" loading="lazy">
<img src="{img('1595475884562-073c30d45670', 600, 600)}" alt="Brosses, ciseaux et pinceau à couleur" loading="lazy">
<img src="{img('1560869713-7d0a29430803', 600, 600)}" alt="Mise en forme au fer à boucler" loading="lazy">
</div></section>

<section id="infos" style="padding-top:0"><div class="w inf">
<div><h2 style="font-size:28px">Horaires</h2><dl><dt>Lundi</dt><dd>Fermé</dd><dt>Mar. – Ven.</dt><dd>9 h – 19 h</dd><dt>Samedi</dt><dd>8 h 30 – 17 h, sans rendez-vous le matin</dd></dl></div>
<div><h2 style="font-size:28px">Adresse</h2><p>21 rue du Centre<br>70000 Vesoul<br><span style="color:var(--muted)">Accessible en fauteuil roulant</span></p></div>
<div><h2 style="font-size:28px">Contact</h2><p><a href="tel:+33300000000">03 00 00 00 00</a><br>Annulation gratuite jusqu'à 24 h avant.</p></div>
</div></section>

<footer><div class="w"><span>© 2026 Salon Clémence · 21 rue du Centre, Vesoul</span><span class="credit">Photos : Unsplash · Site réalisé par LM Propel</span></div></footer>
<script>
document.querySelectorAll('.chips').forEach(function(g){{g.addEventListener('click',function(e){{var b=e.target.closest('button');if(!b||b.disabled)return;g.querySelectorAll('button').forEach(function(x){{x.setAttribute('aria-pressed',x===b)}})}})}});
document.getElementById('go').onclick=function(){{var v=function(k){{return document.querySelector('[data-g='+k+'] [aria-pressed=true]').textContent}};var ok=document.getElementById('ok');ok.classList.add('on');ok.textContent='C\\'est réservé : '+v('s')+', '+v('d')+' à '+v('h')+'. Un SMS de rappel part la veille. (démonstration)'}};
</script>
</body></html>'''
open(OUT + "DemoCoiffure.dc.html", "w").write(dims(salon))
print("demos ok")
