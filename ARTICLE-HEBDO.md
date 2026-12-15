# Article de la semaine : consignes de la tâche automatique

Chaque semaine, une tâche programmée ouvre ce dépôt et écrit UNE actualité pour le site Real Concept. Personne ne relit avant la demande de publication : sois rigoureux.

## 1. Choisir le sujet
1. Liste les articles existants (`articles/*.md`, champ `date` et titre) pour ne jamais traiter deux fois le même sujet ni la même commune deux semaines de suite.
2. Prends le premier sujet libre de la liste ci-dessous, ou un sujet d'actualité du marché bordelais de l'immobilier d'entreprise que tu peux vérifier par une recherche web (sources publiques datées de moins de 3 mois : presse locale, collectivités, Bordeaux Métropole, CCI). Un sujet d'actualité passe avant la liste s'il concerne une commune ou un métier de Real Concept.
3. Ne parle d'un projet de Real Concept qu'avec les informations déjà présentes dans `_build/content.py`. N'annonce aucune nouvelle opération, aucun client et aucun chiffre qui n'y figure pas.

Sujets de réserve (un par semaine, dans l'ordre) :
- Louer ou acheter son bâtiment d'activité en Gironde : les critères pour choisir
- Le rôle d'un AMO pour une PME qui construit ses locaux
- Les zones d'activité de Mérignac et de l'aéroport : ce qu'il faut savoir
- Construire des bureaux avec laboratoires : les points techniques à anticiper
- Pessac, Bersol et la technopole : un secteur pour les entreprises innovantes
- Le photovoltaïque en toiture des bâtiments d'activité : obligations et intérêt
- Investir dans l'immobilier d'entreprise en Gironde : bureaux ou locaux d'activité ?
- Rénover un bâtiment d'activité existant plutôt que construire
- La rive droite (Floirac, Saint-Sulpice-et-Cameyrac) : un foncier pour les artisans et PME
- Les petites cellules d'activité de 100 à 300 m² : pour qui, à quel prix d'usage
- Le Haillan et l'aéroparc : l'immobilier de la filière aéronautique
- Le permis de construire d'un bâtiment d'activité : étapes et délais
- Property management : ce que fait un gestionnaire pour un propriétaire de bureaux
- Cestas, Canéjan, Martignas : l'ouest et le sud de la métropole pour les entreprises

## 2. Écrire
- Fichier `articles/<adresse>.md`, adresse en minuscules avec tirets, contenant le mot-clé et la commune.
- Format et règles de `CLAUDE.md` (« Écrire une actualité ») : 700 à 1 100 mots, `date` = date du jour, `titre_google` 60 caractères maximum finissant par ` | Real Concept`, `description` 150 à 160 caractères, sous-titres `##`, une section « Questions fréquentes » (3 questions), 2 ou 3 liens vers des pages du site (métier, commune, réalisation), un lien vers la page contact en conclusion.
- Sources : si tu cites un fait public, mets un lien vers la source. Aucun chiffre sans source.

## 3. Image
`python3 _build/image_article.py <adresse> "<scène à représenter, en une ou deux phrases>"`, puis `image: <adresse>.webp` et un `image_alt` avec le mot-clé et la commune. Si la commande échoue, prends l'image existante de `img/` la plus proche du sujet et signale-le dans la demande de publication.

## 4. Vérifier et publier
1. `rm -rf /tmp/verif && cp -r . /tmp/verif && cd /tmp/verif && python3 _build/build.py --prod` : aucune erreur, aucun avertissement « ⚠ article ».
2. Branche `article/<adresse>`, un commit « Article : <titre> », puis une demande de publication (pull request) vers `main`, titre « Article de la semaine : <titre> ». Dans la description : le sujet, les sources, l'image utilisée, et la phrase « Vérifiez l'aperçu Netlify (lien Deploy Preview), puis cliquez sur Merge pull request pour publier. »
3. Ne fusionne jamais toi-même tant que ce fichier ne dit pas le contraire.
