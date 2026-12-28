# Fabrication du site LM Propel

Le site est en HTML statique. Les pages sont générées par ces scripts Python (aucune dépendance à installer).

| Fichier | Rôle |
| --- | --- |
| `parts.py` | En-tête, pied de page, `<head>` commun, navigation, données Google |
| `pages.py` | Accueil, Offres, Boutique, Réalisations, À propos, Contact, 404 ; lance ensuite `legal.py` et `conseils.py` |
| `branding.py` | Page Branding (lancée par `pages.py`) |
| `legal.py` | Mentions légales, CGV, confidentialité |
| `conseils.py` | Page Conseils et articles |
| `demos.py` | Les trois sites de démonstration |
| `icons.json` | Logos des outils (Simple Icons) |
| `worker.js` | Worker Cloudflare : sert le site, ouverture à l'heure prévue, formulaires (`/api/envoi`) |
| `test-worker.mjs` | Tests du Worker |
| `serve.py`, `shot.py` | Aperçu local et captures d'écran |

## Régénérer le site

```
python3 build/pages.py     # toutes les pages du site
python3 build/demos.py     # les démos
node build/test-worker.mjs # tests du Worker
```

`site.css` et `site.js` sont modifiés directement à la racine.

## Déployer le Worker

`worker.js` contient deux marqueurs : `__BRANCH__` (branche GitHub servie) et `__PRIVATE__` (`true` pour dev.lmpropel.fr derrière Cloudflare Access, `false` pour lmpropel.fr).
Le dossier `build/` n'est jamais servi aux visiteurs.

## E-mails des formulaires

`/api/envoi` vérifie le formulaire puis envoie l'e-mail à contact@lmpropel.fr avec Cloudflare Email Sending :
expéditeur `site@notif.lmpropel.fr` (sous-domaine d'envoi `notif.lmpropel.fr`, DNS gérés par Cloudflare), réponse directe au visiteur (Reply-To).
Le Worker a besoin de la liaison `send_email` nommée `EMAIL`, **sans** `destination_address` (avec, l'envoi échoue).
En secours, si l'envoi échoue (502), `site.js` transmet la demande à FormSubmit depuis le navigateur.
