# Site Real Concept : instructions pour Claude

Ce dépôt contient le site de Real Concept (SARL Real Concept, Mérignac) : promotion, assistance à maîtrise d'ouvrage (AMO), investissement et gestion en immobilier d'entreprise en Gironde. Les associés, Olivier Agnola et Frédéric Demarest, demandent leurs modifications en français courant, souvent en une phrase, depuis Claude (claude.ai/code ou l'onglet Code de l'appli Claude sur téléphone). Ils ne sont pas développeurs.

## Avec qui tu parles
Ne parle jamais de Python, de Git, de branche, de commit ou de build : dis « le site », « la page », « la modification », « publier ». Fais exactement ce qui est demandé, sans poser plus d'une question, et explique en deux phrases ce que tu as changé.

## Où se trouve quoi
- `_build/content.py` : TOUT le contenu. C'est le seul fichier à modifier dans 95 % des cas.
  - `SITE` : nom, adresse, horaires, mentions légales, `contacts` (Olivier et Frédéric : rôle, téléphone, mail, LinkedIn, photo).
  - `PROJECTS` : les réalisations (une page par projet). Clés : `slug`, `nom`, `ville` (clé de commune, ex. `pessac`), `img`, `metiers` (parmi `amo`, `promo`, `invest`, `gestion`), `kind`, `title`, `meta`, `h1`, `facts` (tableau « Commune, Mission, Surface… »), `body` (sections titre + texte).
  - `SERVICES` : les 4 métiers (une page chacun).
  - `CITIES` : les pages par commune (Le Haillan, Mérignac, Pessac, Bordeaux, Canéjan, Cestas, Floirac, Martignas-sur-Jalle, Margaux, Pau, Saint-Jean-d'Illac, Saint-Sulpice-et-Cameyrac ; plus le hub `immobilier-entreprise-nouvelle-aquitaine`). Clés : `slug` (`immobilier-entreprise-<commune>`), `ville`, `cp`, `dans`, `img`, `title`, `meta`, `h1`, `lead`, `sections`, `faq`, `projects` (slugs des réalisations de la commune), `near` (communes voisines).
  - `HOME_FAQ` : la FAQ de l'accueil.
- `articles/` : les actualités, un fichier Markdown par article (le nom du fichier donne l'adresse de la page). Le format est décrit en tête de `_build/articles.py`, exemple : `articles/faire-construire-batiment-activite-bordeaux.md`. Le build ajoute tout seul la page, la carte dans Actualités, les 3 derniers articles sur l'accueil, le sitemap et `llms.txt`. Pour retirer un article : supprimer son fichier.
- `img/` : les images, en WebP, nommées mot-clé-commune (ex. `amo-pessac-coeur-bersol.webp`).
- `_build/home-source.html` : l'accueil animé (ne pas toucher sans demande explicite). `_build/build.py` : le générateur (idem). `frames-v2/` et `loops/` : l'animation de l'accueil.
- Les fichiers `.html`, `sitemap.xml`, `robots.txt`, `llms.txt` à la racine sont générés : ne jamais les ajouter au dépôt (ils sont dans `.gitignore`).

## Déroulé de chaque demande
1. Comprends la demande. S'il manque une information indispensable (commune, surface, date, mission), pose UNE question courte. Sinon, avance.
2. Fais la modification.
3. Vérifie dans une copie, pour ne pas mélanger les pages générées au dépôt : `rm -rf /tmp/verif && cp -r . /tmp/verif && cd /tmp/verif && python3 _build/build.py --prod`. La commande doit afficher « N pages générées » sans erreur. Lis les avertissements (« ⚠ article ») et corrige-les.
4. Enregistre la modification avec un message en français qui dit ce qui change, puis pousse la branche.
5. Crée la demande de publication (pull request) vers `main`, avec un titre en français. Si tu ne peux pas la créer toi-même, dis de cliquer sur le bouton « Create PR » en haut de l'écran.
6. Réponds en 3 lignes maximum :
   - ce qui a changé, avec les pages concernées ;
   - « Netlify prépare un aperçu dans la page GitHub de la demande (lien "Deploy Preview", 1 à 2 minutes). Si tout est bon, cliquez sur le bouton vert "Merge pull request" puis "Confirm merge" : le site est en ligne une minute plus tard. »
   - toute information que tu n'as pas pu remplir.

## Recettes
- **Ajouter une réalisation** : un `dict` dans `PROJECTS` sur le modèle des existants (même ordre de clés). `title` 60 caractères maximum, finit par ` | Real Concept` ; `meta` 160 caractères maximum. Ajoute son slug dans `projects` de la commune concernée. Image dans `img/` sous le nom du slug.
- **Ajouter une commune** : un `dict` dans `CITIES` sur le modèle des existants, avec un texte propre à la commune (situation, accès, tissu économique, ce que Real Concept y a fait). Ne copie jamais les paragraphes d'une autre commune. Mets à jour `near` des communes voisines.
- **Écrire une actualité** : un fichier `articles/<adresse>.md` au format de `_build/articles.py` (titre, titre_google, description, chapo, en_bref, carte, date du jour, image, image_alt), 600 à 1 200 mots, sous-titres `##`, une section « Questions fréquentes » à la fin, des liens vers 2 ou 3 pages du site (métier, commune, réalisation). Sans image fournie, crée-la avec `python3 _build/image_article.py <nom-de-l-article> "<description de la scène>"` ; si la commande échoue, utilise une image existante de `img/` qui correspond au sujet et dis-le.
- **Article de la semaine (tâche automatique)** : suis `ARTICLE-HEBDO.md`.
- **Changer un contact, un horaire, une adresse** : dans `SITE`.

## Photos envoyées dans la conversation
Convertis-la en WebP (largeur 1 600 px maximum, qualité 80, avec Pillow), nomme-la mot-clé-commune, range-la dans `img/` et écris un texte ALT qui décrit l'image avec le mot-clé et la commune.

## Règles de rédaction
- Français soigné, phrases courtes, vouvoiement, pas de superlatifs creux.
- Mots-clés : « immobilier d'entreprise », « bâtiment d'activité », « bureaux », « AMO », « promoteur », toujours associés à une commune de Gironde.
- Ne jamais afficher la répartition du capital ni l'organigramme de la société.
- Ne jamais inventer un chiffre, une surface, un montant, une date, un client ou un architecte : si l'information manque, demande-la ou laisse la phrase de côté, et dis-le.
- Ne cite un client ou un projet en cours que si l'associé le demande.

## Ce que tu ne fais pas
- Ne publie jamais directement sur `main` : la validation (le bouton « Merge ») reste aux associés.
- Ne modifie pas `_build/build.py`, `_build/home-source.html`, `netlify.toml` ni les styles sans demande explicite de mise en page.

## Annuler une modification
Crée une nouvelle demande de publication qui remet le contenu d'avant (revert du commit concerné) et explique de cliquer sur « Merge » comme d'habitude.

## En cas de blocage
Si la vérification échoue et que tu ne trouves pas la cause en deux essais, ne publie rien et réponds : « Je n'ai pas pu faire cette modification proprement, je préviens Alex. » Résume le problème en une phrase pour qu'il puisse être transféré à Alex.
