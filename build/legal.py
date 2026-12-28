import os
from parts import page
import os as _os
OUT = _os.path.dirname(_os.path.dirname(_os.path.abspath(__file__)))

def write(path, html):
    with open(os.path.join(OUT, path), "w") as f:
        f.write(html)


# ---------------- Pages légales ----------------
def legal(path, title, h1, upd, body, desc):
    html = f'''<section class="page-head blue">
<div class="wrap"><h1>{h1}</h1></div>
</section>
<section class="sec-s"><div class="wrap legal">
<p class="upd">Dernière mise à jour : {upd}</p>
{body}
</div></section>'''
    write(path, page(path, title + " – LM Propel", desc, None, html))

legal("mentions-legales.html", "Mentions légales", "Mentions légales", "9 décembre 2026", '''
<h2>Éditeur du site</h2>
<p><strong>LM Propel</strong>, nom commercial de Léo Mugnier, entrepreneur individuel (micro-entreprise).</p>
<p>Adresse : 31 Rue de la Banque, 70000 Vesoul</p>
<p>Immatriculé au RCS de Vesoul sous le numéro 932 111 206. SIRET : 932 111 206 00029.</p>
<p>TVA non applicable, article 293 B du Code général des impôts.</p>
<p>E-mail : <a href="mailto:contact@lmpropel.fr">contact@lmpropel.fr</a>. Téléphone : <a href="tel:+33631980368">06 31 98 03 68</a></p>
<h2>Directeur de la publication</h2>
<p>Léo Mugnier.</p>
<h2>Hébergeur</h2>
<p>Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis. Site : <a href="https://www.cloudflare.com">cloudflare.com</a></p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, le logo LM Propel et les visuels de ce site sont la propriété de Léo Mugnier, sauf mention contraire. Toute reproduction sans autorisation est interdite.</p>
<p>Polices de caractères : Inter et Space Grotesk, sous licence libre (SIL Open Font License), fournies par Google Fonts.</p>
<h2>Données personnelles</h2>
<p>Le traitement de vos informations est expliqué dans la <a href="/confidentialite">politique de confidentialité</a>.</p>''',
      "Mentions légales du site LM Propel : éditeur, hébergeur et propriété intellectuelle.")

legal("confidentialite.html", "Politique de confidentialité", "Politique de confidentialité", "9 décembre 2026", '''
<h2>En bref</h2>
<p>Vos informations servent uniquement à répondre à votre demande. Elles ne sont jamais vendues ni utilisées pour de la publicité.</p>
<h2>Responsable du traitement</h2>
<p>Léo Mugnier, LM Propel, 31 Rue de la Banque, 70000 Vesoul. Contact : <a href="mailto:contact@lmpropel.fr">contact@lmpropel.fr</a></p>
<h2>Données collectées</h2>
<p>Uniquement celles que vous m'envoyez par e-mail, par téléphone ou via le formulaire de demande de devis :</p>
<ul><li>nom ;</li><li>adresse e-mail ;</li><li>téléphone (facultatif) ;</li><li>type de structure et formule qui vous intéresse ;</li><li>description de votre projet.</li></ul>
<p>Les formulaires du site (demande de devis, commande, inscription aux conseils par e-mail) sont vérifiés par le serveur du site, hébergé chez Cloudflare, puis me sont transmis par e-mail via le service FormSubmit, qui ne les conserve pas pour son propre compte. Pour les conseils par e-mail, seule votre adresse e-mail est collectée ; vous pouvez vous désinscrire à tout moment en me l'écrivant.</p>
<p>Pour bloquer les envois automatiques (spam), le serveur compte les envois faits depuis une même adresse IP pendant une heure. Ce compteur est effacé automatiquement au bout d'une heure et n'est relié à aucune autre information.</p>
<h2>Pourquoi et sur quelle base</h2>
<p>Pour répondre à votre demande et, si vous le souhaitez, établir un devis : mesures précontractuelles prises à votre demande. Pour les conseils par e-mail : votre consentement, que vous pouvez retirer à tout moment. Pour la protection contre le spam et la mesure de fréquentation : l'intérêt légitime à faire fonctionner le site en sécurité.</p>
<h2>Durée de conservation</h2>
<p>Demandes de devis : 3 ans à partir de notre dernier échange si aucun contrat n'est signé. Conseils par e-mail : jusqu'à votre désinscription. Compteur anti-spam : 1 heure. Statistiques de fréquentation : agrégées et anonymes. En cas de contrat, les documents sont conservés le temps imposé par la loi (10 ans pour les factures).</p>
<h2>Qui y a accès</h2>
<p>Léo Mugnier uniquement. Les données transitent par les prestataires techniques nécessaires au site et à la messagerie (hébergeur Cloudflare, envoi des formulaires FormSubmit, messagerie OVHcloud), qui ne les utilisent pas pour leur propre compte.</p>
<h2 id="cookies">Cookies et traceurs</h2>
<p>Ce site ne dépose aucun cookie et n'utilise aucun traceur publicitaire. C'est pour cela qu'il n'affiche pas de bandeau de consentement : la CNIL ne l'exige que pour les traceurs qui ne sont pas strictement nécessaires.</p>
<ul><li>Fréquentation : Cloudflare Web Analytics, sans cookie, sans identifiant et sans suivi d'une page à l'autre. Les chiffres sont agrégés (nombre de visites, pages vues).</li><li>Thème clair ou sombre : votre choix est enregistré dans votre navigateur (stockage local), n'est transmis à personne et s'efface en vidant les données du site.</li><li>Bandeau de lancement : sa fermeture est retenue le temps de votre visite seulement.</li><li>Polices de caractères : servies depuis le site lui-même.</li><li>Sites de démonstration : leurs photos proviennent d'Unsplash, qui reçoit votre adresse IP pour les afficher, comme pour toute image hébergée ailleurs.</li></ul>
<p>Si un outil nécessitant votre accord était ajouté un jour, un bandeau avec les boutons « Accepter » et « Refuser » apparaîtrait avant tout dépôt, et un lien en bas de chaque page permettrait de changer d'avis.</p>
<h2>Vos droits</h2>
<p>Vous pouvez demander à tout moment l'accès, la correction ou la suppression de vos données, ou vous opposer à leur utilisation, en écrivant à <a href="mailto:contact@lmpropel.fr">contact@lmpropel.fr</a>. Réponse sous un mois maximum.</p>
<p>Si vous estimez que vos droits ne sont pas respectés, vous pouvez déposer une réclamation auprès de la CNIL (<a href="https://www.cnil.fr">cnil.fr</a>).</p>''',
      "Comment LM Propel utilise les informations que vous envoyez, et vos droits.")

legal("cgv.html", "Conditions générales de vente", "Conditions générales de vente", "28 décembre 2026", '''
<h2>1. Objet</h2>
<p>Les présentes conditions s'appliquent à toutes les prestations de LM Propel (Léo Mugnier, entrepreneur individuel, 31 Rue de la Banque, 70000 Vesoul, RCS Vesoul 932 111 206) : création de sites web, automatisations, création et animation de logos, identité visuelle (branding), générateur de devis, hébergement et suivi.</p>
<p>Les prestations et les produits de la boutique sont réservés aux professionnels (entreprises, commerçants, artisans, professions libérales) et aux associations et clubs, pour les besoins de leur activité. LM Propel ne vend pas aux consommateurs, c'est-à-dire aux particuliers qui commandent pour leurs besoins personnels. En passant commande, le client confirme agir dans ce cadre.</p>
<h2>2. Devis et commande</h2>
<p>Chaque prestation fait l'objet d'un devis gratuit, valable 30 jours. La commande est ferme à la signature du devis et au versement de l'acompte. Le devis mentionne le nom de la structure cliente et, s'il existe, son numéro SIRET ou RNA.</p>
<h2>3. Prix</h2>
<p>Les prix sont indiqués en euros. TVA non applicable, article 293 B du CGI. Le prix du devis signé est ferme : aucun supplément sans nouvel accord écrit.</p>
<h2>4. Paiement</h2>
<p>Acompte de 30 % à la signature, solde à la mise en ligne du site ou, sans site, à la livraison des fichiers, par virement. Tout retard de paiement entraîne des pénalités égales à trois fois le taux d'intérêt légal et une indemnité forfaitaire de 40 € pour frais de recouvrement.</p>
<h2>5. Réalisation et délais</h2>
<p>Une première version est présentée sous 1 semaine environ après réception des informations et des photos. La rédaction des textes du site est incluse. Les délais annoncés sont indicatifs et dépendent de la rapidité des échanges. Sont incluses : trois séries de retouches pour un site, deux pour une création de logo ou une identité visuelle, une pour une animation de logo ; les modifications supplémentaires sont facturées 35 € de l'heure, après accord. Chaque site comprend une formation en ligne d'1 h (prise en main du site et questions/réponses), à utiliser dans les 3 mois suivant la mise en ligne. L'impression des supports (cartes de visite, papier à en-tête, flyers) n'est pas comprise.</p>
<h2>6. Contenus fournis par le client</h2>
<p>Le client garantit disposer des droits sur les photos, logos et documents qu'il fournit, et valide les textes rédigés avant la mise en ligne. LM Propel ne peut être tenu responsable du contenu fourni par le client.</p>
<h2>7. Propriété du site et des créations graphiques</h2>
<p>Après paiement complet, le site et ses contenus appartiennent au client. Sauf refus écrit du client, LM Propel peut présenter le site comme référence.</p>
<p>Logo et identité visuelle : après paiement complet, LM Propel cède au client, à titre exclusif, les droits de reproduction, de représentation et d'adaptation sur le logo retenu et sur les éléments livrés, sur tous supports (web, imprimé, vidéo, enseigne, véhicule, textile), pour tous les usages liés à son activité, dans le monde entier et pour toute la durée légale de protection des droits d'auteur. Le prix de cette cession est compris dans le devis. Les pistes non retenues restent la propriété de LM Propel. Les polices restent soumises à la licence de leur éditeur. Sauf refus écrit du client, LM Propel peut présenter ces créations comme références.</p>
<h2>8. Abonnement hébergement et suivi</h2>
<p>Formules Essentiel (29 € par mois ou 290 € par an) et Pro (49 € par mois ou 490 € par an). Le premier mois est compris dans le devis de création. Sans durée minimale : l'abonnement mensuel est résiliable à tout moment avec un préavis d'un mois ; l'abonnement annuel court jusqu'à la fin de l'année payée. Les délais de réponse s'entendent en jours ouvrés. Le nom de domaine est enregistré au nom du client. À la fin de l'abonnement, LM Propel remet au client les fichiers du site et l'aide à transférer son nom de domaine.</p>
<h2>9. Responsabilité</h2>
<p>LM Propel s'engage à mettre en œuvre tous les moyens nécessaires à la bonne réalisation des prestations (obligation de moyens). Sa responsabilité ne peut être engagée en cas de panne de l'hébergeur ou d'un service tiers.</p>
<h2>10. Clientèle professionnelle</h2>
<p>LM Propel travaille uniquement avec des professionnels et des associations. Les règles du Code de la consommation propres aux particuliers (droit de rétractation, médiation de la consommation) ne s'appliquent donc pas aux commandes passées sur ce site. Une demande faite par un particulier pour ses besoins personnels n'est pas acceptée.</p>
<h2>11. Litiges</h2>
<p>Les parties cherchent d'abord une solution amiable. À défaut, le litige est porté devant les tribunaux compétents. Le droit français s'applique.</p>''',
      "Conditions générales de vente des prestations LM Propel.")

