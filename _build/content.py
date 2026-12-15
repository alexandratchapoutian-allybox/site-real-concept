# -*- coding: utf-8 -*-
"""Contenu du site Real Concept.

Structure tirée de la grille « Les 22 étapes » d'Alex (Google Sheet) et de la mécanique
du site HA Invest : une page par métier (600 mots et plus), une page par commune,
une page par réalisation, une page À propos, contact, pages légales, FAQ, NAP en pied de page.

Faits repris du dossier « REAL CONCEPT Activités & références » (octobre 2026).
Tout ce qui est marqué A_VALIDER doit être confirmé par Olivier et Frédéric.
"""

SITE = {
    "name": "Real Concept",
    "url": "https://www.real-concept.eu",          # A_VALIDER : nom de domaine du site
    "legal": "SARL Real Concept",
    "capital": "300 000 €",
    "rcs": "RCS Bordeaux 841 368 327",
    "siret": "841 368 327 00018",
    "siege": "236 route de Canéjan, 33170 Gradignan",  # A_VALIDER : siège social (devis) vs bureaux de Mérignac
    "bureau_l1": "Le Cockpit, bureau 215 · Bordeaux Technowest",
    "bureau_l2": "58 avenue Marcel Dassault",
    "bureau_cp": "33700",
    "bureau_ville": "Mérignac",
    "horaires": "Du lundi au vendredi, 9 h - 18 h",   # A_VALIDER
    "contacts": [
        {"nom": "Frédéric Demarest", "role": "Associé · cogérant", "tel": "06 18 78 81 24", "tel_i": "+33618788124",
         "mail": "frederic.demarest@real-concept.eu", "linkedin": "https://www.linkedin.com/in/fr%C3%A9d%C3%A9ric-demarest/", "img": "frederic-demarest-real-concept"},
        {"nom": "Olivier Agnola", "role": "Associé · cogérant", "tel": "06 76 78 22 88", "tel_i": "+33676782288",
         "mail": "olivier.agnola@real-concept.eu", "linkedin": "https://www.linkedin.com/in/olivier-agnola/", "img": "olivier-agnola-real-concept"},
    ],
}

# ---------------------------------------------------------------- Réalisations
# metier : amo | promo | invest | dev
PROJECTS = [
    {
        "slug": "amo-pessac-coeur-bersol", "nom": "Cœur Bersol", "ville": "pessac",
        "img": "amo-pessac-coeur-bersol", "metiers": ["amo", "invest"],
        "kind": "Site multi-usages : bureaux, activité, laboratoires et services",
        "title": "Cœur Bersol à Pessac, AMO d'un site de 20 000 m² | Real Concept",
        "meta": "Cœur Bersol à Pessac : mission d'AMO complète sur 20 000 m² de bureaux, locaux d'activité et laboratoires, 30 M€ de travaux, livrés de 2018 à 2022.",
        "h1": "Cœur Bersol à Pessac, un site multi-usages de 20 000 m²",
        "facts": [("Commune", "Pessac (33)"), ("Mission", "AMO complète"), ("Surface", "20 000 m²"),
                  ("Travaux", "30 M€ (coût communiqué)"), ("Livraisons", "2018 à 2022"),
                  ("Architecte", "Hobo Architecture"), ("Aussi", "7 000 m² en investissement et property")],
        "body": [
            ("Le projet", "Cœur Bersol réunit sur un même site des bureaux, des locaux d'activité, des laboratoires et des services aux entreprises, au cœur du parc d'activités de Bersol à Pessac, dans le sud-ouest de la métropole bordelaise. Un programme de cette taille demande de faire travailler ensemble des usages qui n'ont ni les mêmes contraintes techniques ni le même calendrier."),
            ("Notre mission d'AMO", "Real Concept a assuré une mission d'assistance à maîtrise d'ouvrage complète sur un périmètre de 20 000 m², pour un coût de travaux communiqué de 30 M€. Nous avons représenté le maître d'ouvrage auprès de l'architecte, Hobo Architecture, des bureaux d'études et des entreprises : programme, budget, calendrier, puis suivi du chantier jusqu'aux réceptions. Les livraisons se sont échelonnées de 2018 à 2022, tranche par tranche, pendant que le site restait occupé."),
            ("Investissement et property", "Une partie historique du site, 7 000 m², est également suivie en investissement et en property. C'est l'un des cas où nos métiers se prolongent : après la livraison, nous restons présents pour la gestion et l'évolution des bâtiments."),
        ],
    },
    {
        "slug": "promotion-immobiliere-pessac-fineheart", "nom": "FineHeart", "ville": "pessac",
        "img": "promotion-immobiliere-pessac-fineheart", "metiers": ["promo"],
        "kind": "Bureaux, salles blanches et laboratoires pour la medtech",
        "title": "FineHeart à Pessac, un bâtiment pour la medtech | Real Concept",
        "meta": "FineHeart à Pessac : co-promotion de 3 500 m² de bureaux, salles blanches et laboratoires pour une entreprise medtech, 6 M€ de travaux, opération livrée.",
        "h1": "FineHeart à Pessac, un site adapté à la medtech",
        "facts": [("Commune", "Pessac (33)"), ("Mission", "Co-promotion, montage juridique locataire / investisseur"),
                  ("Surface", "3 500 m²"), ("Travaux", "6 M€ (coût communiqué)"), ("Architecte", "TVA Architecture"),
                  ("Statut", "Livré")],
        "body": [
            ("Le besoin", "FineHeart est une entreprise de technologie médicale. Son activité demande des bureaux, mais aussi des salles blanches et des laboratoires, avec des exigences de qualité d'air, de propreté et de réseaux techniques qu'un bâtiment de bureaux classique ne sait pas offrir."),
            ("Notre rôle", "Real Concept a porté l'opération en co-promotion et monté le schéma juridique entre l'entreprise locataire et l'investisseur propriétaire. Ce montage permet à l'entreprise de disposer d'un bâtiment conçu pour son activité sans immobiliser ses fonds propres dans les murs, tout en donnant à l'investisseur un actif loué sur la durée."),
            ("Le bâtiment", "Le programme compte 3 500 m² de bureaux, salles blanches et laboratoires, dessinés par TVA Architecture, pour un coût de travaux communiqué de 6 M€. L'opération est livrée."),
        ],
    },
    {
        "slug": "coliving-bordeaux-the-babel-community", "nom": "The Babel Community", "ville": "bordeaux",
        "img": "promotion-coliving-bordeaux-the-babel-community", "metiers": ["promo"],
        "kind": "Coliving, coworking, fitness et restaurant",
        "title": "The Babel Community à Bordeaux, coliving de 230 lits | Real Concept",
        "meta": "The Babel Community à Bordeaux : montage et co-promotion d'un programme de 8 500 m² de coliving (230 lits), coworking, fitness et restaurant, 25 M€ de travaux.",
        "h1": "The Babel Community à Bordeaux, habiter, travailler, se rencontrer",
        "facts": [("Commune", "Bordeaux (33)"), ("Mission", "Montage et co-promotion"), ("Surface", "8 500 m²"),
                  ("Coliving", "230 lits"), ("Travaux", "25 M€ (coût communiqué)"), ("Architecte", "Nadau Architecture")],
        "body": [
            ("Le programme", "The Babel Community associe dans un même bâtiment du coliving, des espaces de coworking, une salle de fitness et un restaurant. Le programme compte 8 500 m² et 230 lits, pour un coût de travaux communiqué de 25 M€."),
            ("Notre rôle", "Real Concept a assuré le montage de l'opération et sa co-promotion, avec Nadau Architecture. Un programme mixte comme celui-ci se joue au montage : trouver le bon équilibre entre les usages, réunir les partenaires et sécuriser le calendrier."),
            ("Pourquoi c'est une référence", "Ce projet montre que nos métiers ne s'arrêtent pas au bâtiment d'activité : nous savons monter des programmes d'usages mixtes, où l'on habite, travaille et se retrouve au même endroit."),
        ],
    },
    {
        "slug": "amo-bordeaux-upsilon-bureaux-logements", "nom": "Upsilon", "ville": "bordeaux",
        "img": "amo-bordeaux-upsilon-bureaux-logements", "metiers": ["amo"],
        "kind": "Bureaux et logements",
        "title": "Upsilon à Bordeaux, AMO bureaux et logements | Real Concept",
        "meta": "Upsilon à Bordeaux : mission d'AMO complète sur 2 800 m² de bureaux et de logements, 6,6 M€ de travaux, livré en 2023 avec Hobo Architecture.",
        "h1": "Upsilon à Bordeaux, bureaux et logements livrés en 2023",
        "facts": [("Commune", "Bordeaux (33)"), ("Mission", "AMO complète"), ("Surface", "2 800 m²"),
                  ("Travaux", "6,6 M€ (coût communiqué)"), ("Livraison", "2023"), ("Architecte", "Hobo Architecture")],
        "body": [
            ("Le projet", "Upsilon réunit des bureaux et des logements sur 2 800 m² à Bordeaux. Mêler ces deux usages dans un même immeuble demande d'anticiper les accès, la sécurité, l'acoustique et la gestion future."),
            ("Notre mission", "Real Concept a assuré une mission d'AMO complète aux côtés du maître d'ouvrage, avec Hobo Architecture : définition du programme, maîtrise du budget de 6,6 M€ de travaux, suivi du calendrier et des entreprises jusqu'à la livraison en 2023."),
        ],
    },
    {
        "slug": "renovation-batiment-activite-martignas-distri-cash", "nom": "Distri Cash", "ville": "martignas-sur-jalle",
        "img": "renovation-batiment-activite-martignas-distri-cash", "metiers": ["promo"],
        "kind": "Rénovation d'un bâtiment d'activité et de bureaux",
        "title": "Distri Cash à Martignas, rénovation d'un bâtiment d'activité | Real Concept",
        "meta": "Distri Cash à Martignas-sur-Jalle : rénovation d'un bâtiment d'activité et de bureaux de 5 000 m², 2 M€ de travaux, Real Concept promoteur, opération livrée.",
        "h1": "Distri Cash à Martignas-sur-Jalle, un bâtiment d'activité rénové",
        "facts": [("Commune", "Martignas-sur-Jalle (33)"), ("Rôle", "Promoteur"), ("Surface", "5 000 m²"),
                  ("Travaux", "2 M€ (coût communiqué)"), ("Architecte", "TVA Architecture"), ("Statut", "Livré")],
        "body": [
            ("Le projet", "Plutôt que de construire neuf, Distri Cash a été l'occasion de rénover un bâtiment d'activité et de bureaux existant de 5 000 m² à Martignas-sur-Jalle, à l'ouest de la métropole bordelaise."),
            ("Notre rôle", "Real Concept a porté l'opération comme promoteur, avec TVA Architecture, pour un coût de travaux communiqué de 2 M€. Rénover un bâtiment d'activité, c'est remettre à niveau l'enveloppe, les bureaux et les équipements pour un coût bien inférieur à une construction neuve, tout en gardant un emplacement déjà connu des clients. L'opération est livrée."),
        ],
    },
    {
        "slug": "amo-floirac-zac-des-quais", "nom": "ZAC des Quais", "ville": "floirac",
        "img": "amo-floirac-zac-des-quais", "metiers": ["amo"],
        "kind": "Bureaux et locaux d'activité",
        "title": "ZAC des Quais à Floirac, AMO de 10 000 m² | Real Concept",
        "meta": "ZAC des Quais à Floirac : mission d'AMO complète sur 10 000 m² de bureaux et locaux d'activité, 8 M€ de travaux, livraisons de 2018 à 2022.",
        "h1": "ZAC des Quais à Floirac, 10 000 m² de bureaux et locaux d'activité",
        "facts": [("Commune", "Floirac (33)"), ("Mission", "AMO complète"), ("Surface", "10 000 m²"),
                  ("Travaux", "8 M€ (coût communiqué)"), ("Livraisons", "2018 à 2022"), ("Architecte", "Archi Concept")],
        "body": [
            ("Le projet", "Sur la rive droite de Bordeaux, la ZAC des Quais à Floirac accueille des bureaux et des locaux d'activité. Le programme suivi par Real Concept représente 10 000 m²."),
            ("Notre mission", "Real Concept a assuré une mission d'AMO complète, avec Archi Concept comme architecte, pour un coût de travaux communiqué de 8 M€. Les livraisons se sont échelonnées de 2018 à 2022. Dans une zone d'aménagement, l'AMO fait aussi le lien avec l'aménageur et la collectivité : cahiers des charges de la ZAC, calendrier des autorisations, coordination avec les voiries et réseaux."),
        ],
    },
    {
        "slug": "bureaux-laboratoires-canejan", "nom": "Bureaux et laboratoires", "ville": "canejan",
        "img": "investissement-bureaux-laboratoires-canejan", "metiers": ["invest"],
        "kind": "Investissement et gestion d'un site occupé par des entreprises innovantes",
        "title": "Bureaux et laboratoires à Canéjan, investissement et property | Real Concept",
        "meta": "Canéjan : 1 500 m² de bureaux et laboratoires détenus et gérés par Real Concept, occupés par Elysia Bioscience, Cosmoya, Neo Earth et Ciele Inovelec.",
        "h1": "Bureaux et laboratoires à Canéjan, investis et gérés par Real Concept",
        "facts": [("Commune", "Canéjan (33)"), ("Mission", "Investissement et property"), ("Surface", "1 500 m²"),
                  ("Usages", "Bureaux et laboratoires"), ("Utilisateurs", "Elysia Bioscience, Cosmoya, Neo Earth, Ciele Inovelec")],
        "body": [
            ("Le site", "À Canéjan, au sud-ouest de la métropole bordelaise, Real Concept détient et gère 1 500 m² de bureaux et de laboratoires. Le site accueille des entreprises innovantes de la santé, de la cosmétique, de l'environnement et de l'électronique : Elysia Bioscience, Cosmoya, Neo Earth et Ciele Inovelec."),
            ("Investissement et property", "C'est le métier qui prolonge les autres : investir dans un bâtiment, puis le gérer au quotidien pour ses occupants. Entretien, adaptation des surfaces quand une entreprise grandit, relation directe avec un propriétaire joignable : la gestion fait partie du service rendu aux entreprises."),
        ],
    },
    {
        "slug": "batiment-activite-le-haillan-5-chemins", "nom": "Les 5 Chemins", "ville": "le-haillan", "dev": True,
        "img": "batiment-activite-le-haillan-5-chemins", "metiers": ["promo", "invest", "dev"],
        "kind": "Bâtiments d'activité et bureaux pour l'aéronautique, le spatial et la défense",
        "title": "Les 5 Chemins au Haillan, bâtiments d'activité aéronautique | Real Concept",
        "meta": "Les 5 Chemins au Haillan : bâtiments d'activité et bureaux pour l'aéronautique, le spatial et la défense, Real Concept promoteur et investisseur, permis obtenu.",
        "h1": "Les 5 Chemins au Haillan, des bâtiments pour l'aéronautique, le spatial et la défense",
        "facts": [("Commune", "Le Haillan (33)"), ("Rôle", "Promoteur · investisseur"), ("Filière", "Aéronautique, spatial et défense"),
                  ("Architecte", "TVA Architecture"), ("Statut", "En développement, permis de construire obtenu")],
        "body": [
            ("Le projet", "Au Haillan, dans le secteur de Bordeaux Aéroparc, Les 5 Chemins réunissent des bâtiments d'activité et des bureaux destinés aux entreprises de l'aéronautique, du spatial et de la défense. Le permis de construire est obtenu."),
            ("Notre rôle", "Real Concept intervient comme promoteur et investisseur, avec TVA Architecture. Les bâtiments sont conçus pour leurs futurs utilisateurs : surface d'atelier, hauteur, dallage, bureaux et stationnement s'adaptent à chaque entreprise, à la vente ou à la location clés en main."),
            ("Du terrain au site livré", "C'est ce chantier que raconte l'animation de notre page d'accueil : acquérir le terrain, construire, aménager. Pour connaître les surfaces encore disponibles, contactez directement Olivier Agnola ou Frédéric Demarest."),
        ],
    },
    {
        "slug": "amo-margaux-chateau-giscours", "nom": "Château Giscours", "ville": "margaux", "dev": True,
        "img": "amo-margaux-chateau-giscours", "metiers": ["amo", "dev"],
        "kind": "Nouveau chai, rénovation du château classé et restaurant",
        "title": "Château Giscours à Margaux, AMO d'un projet patrimonial | Real Concept",
        "meta": "Château Giscours à Margaux : mission d'AMO complète pour un nouveau chai, la rénovation du château classé et un restaurant, avec l'architecte Daniel Roméo.",
        "h1": "Château Giscours à Margaux, un projet viticole et patrimonial",
        "facts": [("Commune", "Margaux-Cantenac (33)"), ("Mission", "AMO complète"),
                  ("Programme", "Nouveau chai, rénovation du château classé, restaurant"), ("Architecte", "Daniel Roméo"),
                  ("Statut", "En développement")],
        "body": [
            ("Le projet", "Dans le Médoc, le Château Giscours prépare un nouveau chai, la rénovation de son château classé et l'ouverture d'un restaurant. Trois chantiers de nature très différente, sur un site où le patrimoine et l'activité viticole doivent continuer à vivre pendant les travaux."),
            ("Notre mission", "Real Concept assure une mission d'AMO complète aux côtés du propriétaire, avec l'architecte Daniel Roméo : programme, budget, calendrier, coordination des intervenants et des autorisations propres à un bâtiment protégé."),
        ],
    },
]

# ---------------------------------------------------------------- Métiers
SERVICES = [
    {
        "slug": "amo-bordeaux", "key": "amo", "n": "01", "nom": "AMO",
        "title": "Assistance à maîtrise d'ouvrage (AMO) à Bordeaux | Real Concept",
        "meta": "AMO à Bordeaux et en Nouvelle-Aquitaine : Real Concept pilote votre projet immobilier d'entreprise, du programme à la livraison. Bureaux, activité, laboratoires. 20 000 m² à Pessac.",
        "h1": "Assistance à maîtrise d'ouvrage à Bordeaux",
        "lead": "Vous portez un projet immobilier d'entreprise. Nous le pilotons à vos côtés, avec une équipe de spécialistes, du programme à la livraison.",
        "img": "amo-pessac-coeur-bersol", "img2": "construction-batiment-activite-bordeaux",
        "sections": [
            ("Qu'est-ce qu'une AMO en immobilier d'entreprise ?",
             "<p>L'assistance à maîtrise d'ouvrage, ou AMO, consiste à conseiller et représenter celui qui fait construire, le maître d'ouvrage. Une entreprise qui construit ses locaux, une collectivité ou un propriétaire qui rénove un site n'a pas toujours en interne les compétences pour mener un projet de plusieurs millions d'euros. L'AMO apporte ces compétences le temps du projet.</p>"
             "<p>Ce n'est pas la maîtrise d'œuvre : l'architecte et les bureaux d'études conçoivent le bâtiment et dirigent les travaux. L'AMO se tient du côté du client. Elle vérifie que le projet répond au besoin, qu'il reste dans le budget et qu'il tient ses délais.</p>"),
            ("Programme, budget, calendrier : nos trois engagements",
             "<p>Trois questions guident chaque mission. Le <strong>programme</strong> : quelles surfaces, quels usages, quelles contraintes techniques, quelles évolutions prévoir dans dix ans. Le <strong>budget</strong> : chiffrer l'opération, consulter les entreprises, comparer les offres lot par lot et tenir l'enveloppe. Le <strong>calendrier</strong> : fixer les jalons, suivre les autorisations, coordonner architectes, bureaux d'études et entreprises.</p>"
             "<p>Nous y répondons avant le chantier, puis nous les tenons jusqu'à la remise des clés : représentation du maître d'ouvrage en réunion de chantier, contrôle de l'avancement, réception des ouvrages et levée des réserves.</p>"),
            ("Bureaux, locaux d'activité, laboratoires et sites patrimoniaux",
             "<p>Nos missions d'AMO couvrent des programmes très différents en Nouvelle-Aquitaine. À Pessac, Cœur Bersol représente 20 000 m² de bureaux, locaux d'activité et laboratoires, 30 M€ de travaux livrés de 2018 à 2022. À Floirac, la ZAC des Quais compte 10 000 m² de bureaux et locaux d'activité. À Bordeaux, Upsilon réunit bureaux et logements, livrés en 2023. À Margaux, nous accompagnons le Château Giscours pour un nouveau chai, la rénovation du château classé et un restaurant.</p>"
             "<p>Cette diversité est utile à nos clients : un laboratoire, un atelier et un immeuble de bureaux ne posent pas les mêmes questions, et nous les avons déjà rencontrées.</p>"),
            ("Une équipe adaptée à chaque projet",
             "<p>À chaque opération, nous réunissons l'équipe dont elle a besoin : architectes, compétences techniques, investisseurs, banques et exploitants. Olivier Agnola et Frédéric Demarest, les deux associés de Real Concept, suivent personnellement les missions. Vous avez un interlocuteur direct, du premier rendez-vous à la réception.</p>"
             "<p>Parce que Real Concept est aussi promoteur et investisseur, nous regardons votre projet avec les yeux de celui qui finance et qui gère un bâtiment. C'est souvent là que se jouent les économies : un choix technique qui simplifie l'entretien, une surface divisible qui facilite une revente ou une location future.</p>"),
            ("Quand faire appel à une AMO ?",
             "<p>Le plus tôt est le mieux. C'est au stade du programme que les décisions coûtent le moins cher à changer. Une AMO est particulièrement utile quand l'entreprise construit pour la première fois, quand le projet mêle plusieurs usages, quand le site doit rester en activité pendant les travaux, ou quand le calendrier est serré par un déménagement ou une fin de bail.</p>"
             "<p>Nous intervenons à Bordeaux, dans la métropole et partout en Nouvelle-Aquitaine. Parlons de votre projet : un premier échange permet de voir si une mission complète ou un accompagnement ponctuel vous convient.</p>"),
        ],
        "faq": [
            ("Quelle différence entre AMO et maîtrise d'œuvre ?", "L'AMO conseille et représente le maître d'ouvrage, c'est-à-dire le client. La maîtrise d'œuvre, l'architecte et les bureaux d'études, conçoit le bâtiment et dirige les travaux."),
            ("L'AMO est-elle réservée aux grands projets ?", "Non. Elle se justifie dès qu'une entreprise n'a pas en interne le temps ou les compétences pour piloter un chantier, quelle que soit sa taille. Le périmètre de la mission s'adapte au projet."),
            ("Intervenez-vous hors de Bordeaux ?", "Oui, partout en Nouvelle-Aquitaine : nos références vont de Pessac et Floirac à Margaux, dans le Médoc."),
        ],
        "refs": ["amo-pessac-coeur-bersol", "amo-floirac-zac-des-quais", "amo-bordeaux-upsilon-bureaux-logements", "amo-margaux-chateau-giscours"],
    },
    {
        "slug": "promotion-immobiliere-entreprise-bordeaux", "key": "promo", "n": "02", "nom": "Promotion & CPI",
        "title": "Promotion immobilière d'entreprise et CPI à Bordeaux | Real Concept",
        "meta": "Promoteur d'immobilier d'entreprise à Bordeaux : Real Concept acquiert, construit et aménage des bâtiments d'activité et des bureaux, à la vente ou à la location clés en main.",
        "h1": "Promotion immobilière d'entreprise à Bordeaux",
        "lead": "Acquérir, construire, aménager. Nous réalisons des bâtiments d'activité, des bureaux et des laboratoires, proposés à la vente ou à la location clés en main.",
        "img": "batiment-activite-le-haillan-5-chemins", "img2": "construction-batiment-activite-le-haillan-charpente",
        "sections": [
            ("Un promoteur au service des entreprises",
             "<p>Real Concept est promoteur en immobilier d'entreprise en Nouvelle-Aquitaine. Nous acquérons des terrains ou des bâtiments existants, nous construisons ou rénovons, puis nous aménageons des sites industriels, artisanaux et tertiaires. Ces bâtiments sont proposés à la vente ou à la location, clés en main.</p>"
             "<p>Notre point de départ est toujours l'entreprise qui va occuper les lieux : son activité, ses flux, ses équipes, sa croissance. Un bâtiment d'activité bien conçu est un outil de travail, pas seulement des mètres carrés.</p>"),
            ("Acquérir : trouver le bon terrain",
             "<p>Tout commence par le foncier. Un terrain bien desservi, au bon endroit pour vos clients et vos salariés, compatible avec les règles d'urbanisme et avec votre activité. Nous repérons les parcelles, vérifions leur constructibilité et leurs contraintes, puis nous les acquérons. Quand un bâtiment existant peut être réhabilité, comme pour Distri Cash à Martignas-sur-Jalle, la rénovation est souvent plus rapide et plus économique.</p>"),
            ("Construire : un bâtiment sur mesure",
             "<p>Hauteur sous plafond, résistance du dallage, portes sectionnelles, bureaux en mezzanine, salles blanches ou laboratoires : chaque bâtiment est conçu avec son utilisateur. Nous travaillons avec des architectes que nous connaissons, comme TVA Architecture, Hobo Architecture ou Nadau Architecture, et nous pilotons les entreprises jusqu'à la livraison.</p>"
             "<p>Pour FineHeart à Pessac, nous avons ainsi réalisé en co-promotion 3 500 m² de bureaux, salles blanches et laboratoires adaptés à une entreprise de technologie médicale.</p>"),
            ("Le contrat de promotion immobilière (CPI)",
             "<p>Une entreprise qui possède déjà son terrain peut nous confier la construction dans le cadre d'un contrat de promotion immobilière. Real Concept s'engage alors sur un programme, un prix et un délai, et réalise l'ensemble des opérations pour le compte du propriétaire du terrain : études, autorisations, consultation des entreprises, chantier et livraison.</p>"
             "<p>C'est une formule adaptée aux entreprises qui veulent rester propriétaires sans gérer elles-mêmes un chantier.</p>"),
            ("Aménager : vendre ou louer clés en main",
             "<p>Une fois le bâtiment livré, l'entreprise peut l'acheter ou le louer. La location clés en main permet de disposer d'un bâtiment neuf, conçu pour son activité, sans immobiliser ses fonds propres. Nous savons aussi monter le schéma juridique entre l'entreprise locataire et un investisseur propriétaire, comme pour FineHeart.</p>"
             "<p>Au Haillan, notre projet des 5 Chemins réunit des bâtiments d'activité et des bureaux pour la filière aéronautique, spatiale et défense, avec un permis de construire obtenu. D'autres opérations sont en préparation autour de Bordeaux : contactez-nous pour connaître les disponibilités.</p>"),
        ],
        "faq": [
            ("Construisez-vous pour une entreprise déjà identifiée ?", "Oui. Une grande partie de nos bâtiments est conçue pour un utilisateur connu, qui l'achète ou le loue à la livraison."),
            ("Qu'est-ce qu'un contrat de promotion immobilière ?", "Un contrat par lequel le promoteur s'engage, pour le compte du propriétaire du terrain, à faire réaliser un programme de construction à un prix et dans un délai convenus."),
            ("Peut-on louer un bâtiment neuf plutôt que l'acheter ?", "Oui. La location clés en main permet de disposer d'un bâtiment conçu pour son activité sans immobiliser de fonds propres dans les murs."),
        ],
        "refs": ["batiment-activite-le-haillan-5-chemins", "promotion-immobiliere-pessac-fineheart", "renovation-batiment-activite-martignas-distri-cash", "coliving-bordeaux-the-babel-community"],
    },
    {
        "slug": "investissement-immobilier-entreprise-bordeaux", "key": "invest", "n": "03", "nom": "Investissement",
        "title": "Investissement en immobilier d'entreprise à Bordeaux | Real Concept",
        "meta": "Investir dans l'immobilier d'entreprise à Bordeaux et en Nouvelle-Aquitaine avec Real Concept : montage des opérations, partenaires investisseurs, bâtiments d'activité et bureaux loués.",
        "h1": "Investissement en immobilier d'entreprise à Bordeaux",
        "lead": "Nous participons au montage des opérations et réunissons les partenaires investisseurs adaptés à chaque projet.",
        "img": "investissement-bureaux-laboratoires-canejan", "img2": "batiment-activite-livre-bordeaux",
        "sections": [
            ("Investir aux côtés d'un opérateur",
             "<p>Real Concept n'est pas seulement promoteur : nous investissons dans les bâtiments que nous réalisons et dans des sites existants. Cette position change notre façon de travailler. Un bâtiment que l'on garde doit être bien construit, simple à entretenir et facile à relouer. Ce sont aussi les critères d'un bon investissement pour nos partenaires.</p>"),
            ("Le montage des opérations",
             "<p>Chaque opération a son schéma : un investisseur qui achète un bâtiment loué, une entreprise qui préfère louer plutôt qu'acheter, une société dédiée qui réunit plusieurs associés. Nous participons au montage juridique et financier, nous réunissons les partenaires, banques et investisseurs, et nous sécurisons les engagements de chacun.</p>"
             "<p>Pour FineHeart à Pessac, nous avons monté le schéma entre l'entreprise locataire et l'investisseur propriétaire d'un bâtiment de 3 500 m² de bureaux, salles blanches et laboratoires.</p>"),
            ("Quels actifs ?",
             "<p>Nous travaillons sur des bâtiments d'activité, des bureaux, des laboratoires et des programmes d'usages mixtes, en Nouvelle-Aquitaine. À Canéjan, nous détenons et gérons 1 500 m² de bureaux et de laboratoires occupés par des entreprises innovantes. À Pessac, une partie historique de Cœur Bersol, 7 000 m², est suivie en investissement et en property. Au Haillan, nous sommes promoteur et investisseur des 5 Chemins, destinés à l'aéronautique, au spatial et à la défense.</p>"),
            ("Pourquoi l'immobilier d'entreprise en Nouvelle-Aquitaine ?",
             "<p>La métropole bordelaise attire des entreprises de l'aéronautique, de la santé, du numérique et de l'industrie, qui cherchent des locaux adaptés à leur activité. Les bâtiments d'activité récents et bien situés y restent recherchés. Un actif loué à une entreprise installée durablement offre des revenus réguliers, à condition d'être bien choisi et bien géré.</p>"),
            ("Un investissement suivi dans la durée",
             "<p>Notre métier de property prolonge l'investissement : gestion des baux, entretien, relation avec les occupants, adaptation des surfaces. Vous investissez avec une équipe qui connaît le bâtiment, puisqu'elle l'a souvent construit, et qui reste présente ensuite.</p>"
             "<p>Vous êtes investisseur, conseiller en gestion de patrimoine ou entreprise propriétaire de ses murs ? Parlons de vos critères.</p>"),
        ],
        "faq": [
            ("Peut-on investir dans une opération de Real Concept ?", "Oui, selon les opérations. Nous réunissons des partenaires investisseurs adaptés à chaque projet. Contactez Olivier Agnola ou Frédéric Demarest pour en parler."),
            ("Quels types de bâtiments ?", "Des bâtiments d'activité, des bureaux, des laboratoires et des programmes d'usages mixtes, en Nouvelle-Aquitaine."),
            ("Qui gère le bâtiment après l'investissement ?", "Real Concept peut assurer la gestion dans le cadre de son métier de property."),
        ],
        "refs": ["bureaux-laboratoires-canejan", "promotion-immobiliere-pessac-fineheart", "amo-pessac-coeur-bersol", "batiment-activite-le-haillan-5-chemins"],
    },
    {
        "slug": "gestion-immobiliere-entreprise-bordeaux", "key": "property", "n": "04", "nom": "Property",
        "title": "Gestion immobilière d'entreprise (property) à Bordeaux | Real Concept",
        "meta": "Property management à Bordeaux : Real Concept gère bureaux, locaux d'activité et laboratoires en Nouvelle-Aquitaine. Un propriétaire présent qui prolonge la réalisation du bâtiment.",
        "h1": "Gestion immobilière d'entreprise à Bordeaux",
        "lead": "Investissement et gestion immobilière : une présence qui prolonge la réalisation du bâtiment.",
        "img": "parc-activite-le-haillan-amenage", "img2": "investissement-bureaux-laboratoires-canejan",
        "sections": [
            ("Après la livraison, le bâtiment continue",
             "<p>Un bâtiment d'entreprise vit des dizaines d'années après sa livraison. Les occupants changent, grandissent, adaptent leurs locaux. Les équipements vieillissent, les normes évoluent. Notre métier de property, c'est d'accompagner cette vie du bâtiment, pour le compte de nos associés et de nos partenaires investisseurs.</p>"),
            ("Ce que nous gérons",
             "<p>Relation avec les entreprises occupantes, suivi des baux et des charges, entretien et maintenance, travaux d'amélioration, mise en conformité, relocation quand une surface se libère. Nous sommes un interlocuteur unique et joignable pour les occupants comme pour les propriétaires.</p>"),
            ("Des sites occupés par des entreprises innovantes",
             "<p>À Canéjan, nous gérons 1 500 m² de bureaux et de laboratoires occupés par Elysia Bioscience, Cosmoya, Neo Earth et Ciele Inovelec. À Pessac, 7 000 m² du site de Cœur Bersol sont suivis en investissement et en property. Ces sites accueillent des activités exigeantes, laboratoires, salles techniques, qui demandent une gestion attentive des équipements.</p>"),
            ("Un propriétaire qui connaît son bâtiment",
             "<p>Parce que nous avons souvent conçu et construit les bâtiments que nous gérons, nous connaissons leurs réseaux, leurs matériaux et leurs points sensibles. Une intervention se décide plus vite et coûte moins cher quand on sait comment le bâtiment a été fait.</p>"
             "<p>Pour une entreprise locataire, c'est la garantie d'un propriétaire présent, qui comprend son activité. Pour un investisseur, c'est un actif entretenu, occupé et valorisé dans la durée.</p>"),
            ("Faire évoluer les locaux avec l'entreprise",
             "<p>Une entreprise qui recrute a besoin de bureaux supplémentaires, une autre doit créer un laboratoire ou agrandir son atelier. Nous étudions avec elle les solutions sur le site existant ou dans nos autres opérations autour de Bordeaux. Garder une entreprise satisfaite dans nos murs est le meilleur service que nous puissions rendre à nos propriétaires.</p>"
             "<p>Vous cherchez un gestionnaire pour un bâtiment d'activité ou de bureaux en Nouvelle-Aquitaine ? Contactez-nous.</p>"),
        ],
        "faq": [
            ("Gérez-vous des bâtiments que vous n'avez pas construits ?", "Oui, selon les cas. Contactez-nous pour présenter votre bâtiment."),
            ("Quels types de locaux gérez-vous ?", "Des bureaux, des locaux d'activité et des laboratoires, en Nouvelle-Aquitaine."),
            ("Les occupants ont-ils un interlocuteur direct ?", "Oui. Les entreprises occupantes ont un contact direct chez Real Concept."),
        ],
        "refs": ["bureaux-laboratoires-canejan", "amo-pessac-coeur-bersol"],
    },
]

# ---------------------------------------------------------------- Communes
CITIES = [
    {
        "slug": "immobilier-entreprise-le-haillan", "ville": "Le Haillan", "cp": "33185", "dans": "au Haillan",
        "img": "batiment-activite-le-haillan-5-chemins",
        "title": "Immobilier d'entreprise au Haillan (33185) | Real Concept",
        "meta": "Bâtiments d'activité et bureaux au Haillan, à Bordeaux Aéroparc : Real Concept promoteur et investisseur des 5 Chemins pour l'aéronautique, le spatial et la défense.",
        "h1": "Immobilier d'entreprise au Haillan",
        "lead": "Au Haillan, à Bordeaux Aéroparc, Real Concept développe Les 5 Chemins : des bâtiments d'activité et des bureaux pour l'aéronautique, le spatial et la défense.",
        "sections": [
            ("Le Haillan, au cœur de la filière aérospatiale bordelaise", "<p>Le Haillan est voisin de Mérignac, à l'ouest de Bordeaux, avec un accès rapide à la rocade et à l'aéroport. La commune fait partie du secteur de Bordeaux Aéroparc, où sont implantés de grands noms de l'aéronautique, du spatial et de la défense ainsi que leurs sous-traitants. Pour une entreprise de la filière, être au Haillan, c'est être à quelques minutes de ses clients et partenaires.</p>"),
            ("Les 5 Chemins, notre projet au Haillan", "<p>Real Concept est promoteur et investisseur des 5 Chemins, avec TVA Architecture. Le projet réunit des bâtiments d'activité et des bureaux destinés aux entreprises de l'aéronautique, du spatial et de la défense. Le permis de construire est obtenu.</p><p>Chaque bâtiment s'adapte à son utilisateur : surface d'atelier, hauteur, dallage, bureaux, stationnement. Les locaux sont proposés à la vente ou à la location clés en main.</p>"),
            ("Ce que nous pouvons faire pour vous au Haillan", "<p>Construire un bâtiment sur mesure pour votre activité, vous le vendre ou vous le louer, ou vous accompagner en AMO si vous construisez vous-même. Nos bureaux sont à Mérignac, à quelques minutes : nous connaissons le secteur et ses règles.</p>"),
        ],
        "faq": [("Y a-t-il des locaux disponibles aux 5 Chemins ?", "Contactez directement Olivier Agnola ou Frédéric Demarest pour connaître les surfaces disponibles et le calendrier."),
                ("Les 5 Chemins sont-ils réservés à l'aéronautique ?", "Le projet est destiné aux entreprises de l'aéronautique, du spatial et de la défense.")],
        "projects": ["batiment-activite-le-haillan-5-chemins"], "near": ["immobilier-entreprise-merignac", "immobilier-entreprise-martignas-sur-jalle", "immobilier-entreprise-bordeaux"],
    },
    {
        "slug": "immobilier-entreprise-merignac", "ville": "Mérignac", "cp": "33700", "dans": "à Mérignac",
        "img": "bureaux-real-concept-merignac-technowest",
        "title": "Immobilier d'entreprise à Mérignac (33700) | Real Concept",
        "meta": "Real Concept, promoteur et AMO en immobilier d'entreprise, a ses bureaux à Mérignac (Le Cockpit, Technowest). Bâtiments d'activité et bureaux à l'ouest de Bordeaux.",
        "h1": "Immobilier d'entreprise à Mérignac",
        "lead": "Nos bureaux sont à Mérignac, au Cockpit, dans la technopole Bordeaux Technowest. C'est de là que nous pilotons nos opérations en Nouvelle-Aquitaine.",
        "sections": [
            ("Mérignac, premier pôle économique de l'ouest bordelais", "<p>Avec son aéroport, la rocade et ses parcs d'activités, Mérignac accueille un grand nombre d'entreprises de l'aéronautique, du numérique et des services. La demande en bâtiments d'activité et en bureaux bien placés y est forte, et le foncier rare.</p>"),
            ("Real Concept à Mérignac", "<p>Nos bureaux sont au Cockpit, bureau 215, 58 avenue Marcel Dassault, dans la technopole Bordeaux Technowest. Olivier Agnola et Frédéric Demarest y reçoivent les entreprises et les investisseurs. Une entreprise qui cherche à Mérignac trouve souvent au Haillan, commune voisine, le même accès à l'aéroport et à la rocade : c'est là que nous développons Les 5 Chemins.</p>"),
            ("Ce que nous pouvons faire pour vous", "<p>Rechercher un terrain ou un bâtiment, construire ou rénover vos locaux, vous accompagner en AMO, investir à vos côtés. Prenez rendez-vous à nos bureaux de Mérignac.</p>"),
        ],
        "faq": [("Peut-on vous rencontrer à Mérignac ?", "Oui, sur rendez-vous, au Cockpit, bureau 215, 58 avenue Marcel Dassault.")],
        "projects": ["batiment-activite-le-haillan-5-chemins"], "near": ["immobilier-entreprise-le-haillan", "immobilier-entreprise-pessac", "immobilier-entreprise-martignas-sur-jalle"],
    },
    {
        "slug": "immobilier-entreprise-pessac", "ville": "Pessac", "cp": "33600", "dans": "à Pessac",
        "img": "amo-pessac-coeur-bersol",
        "title": "Immobilier d'entreprise à Pessac (33600) | Real Concept",
        "meta": "Real Concept à Pessac : AMO de Cœur Bersol (20 000 m², 30 M€) et co-promotion de FineHeart (3 500 m² de laboratoires et salles blanches). Bureaux, activité, labos.",
        "h1": "Immobilier d'entreprise à Pessac",
        "lead": "À Pessac, Real Concept a piloté Cœur Bersol, 20 000 m² de bureaux, activité et laboratoires, et réalisé FineHeart pour la medtech.",
        "sections": [
            ("Pessac, entre campus, santé et parcs d'activités", "<p>Au sud-ouest de Bordeaux, Pessac réunit le campus universitaire, des laboratoires de recherche, des entreprises de la santé et de l'innovation, et le parc d'activités de Bersol. Les entreprises y cherchent des bureaux, mais aussi des laboratoires et des locaux techniques.</p>"),
            ("Nos réalisations à Pessac", "<p><strong>Cœur Bersol</strong> : mission d'AMO complète sur 20 000 m² de bureaux, locaux d'activité, laboratoires et services, 30 M€ de travaux, livrés de 2018 à 2022 avec Hobo Architecture. 7 000 m² du site sont aussi suivis en investissement et property.</p><p><strong>FineHeart</strong> : co-promotion de 3 500 m² de bureaux, salles blanches et laboratoires pour une entreprise medtech, avec TVA Architecture, et montage juridique entre le locataire et l'investisseur.</p>"),
            ("Un projet à Pessac ?", "<p>Laboratoires, salles blanches, bureaux ou locaux d'activité : nous savons concevoir et piloter des bâtiments techniques. Parlons de votre besoin.</p>"),
        ],
        "faq": [("Réalisez-vous des laboratoires et salles blanches ?", "Oui. FineHeart à Pessac compte des salles blanches et des laboratoires, et Cœur Bersol des laboratoires.")],
        "projects": ["amo-pessac-coeur-bersol", "promotion-immobiliere-pessac-fineheart"], "near": ["immobilier-entreprise-canejan", "immobilier-entreprise-merignac", "immobilier-entreprise-bordeaux"],
    },
    {
        "slug": "immobilier-entreprise-bordeaux", "ville": "Bordeaux", "cp": "33000", "dans": "à Bordeaux",
        "img": "promotion-coliving-bordeaux-the-babel-community",
        "title": "Immobilier d'entreprise à Bordeaux | Real Concept",
        "meta": "Real Concept à Bordeaux : promoteur, AMO et investisseur en immobilier d'entreprise. The Babel Community (coliving 230 lits) et Upsilon (bureaux et logements, 2023).",
        "h1": "Immobilier d'entreprise à Bordeaux",
        "lead": "À Bordeaux, Real Concept a monté The Babel Community, 8 500 m² de coliving et coworking, et piloté Upsilon, bureaux et logements livrés en 2023.",
        "sections": [
            ("Bordeaux, des programmes d'usages mixtes", "<p>Dans la ville-centre, le foncier est rare et les programmes mêlent souvent plusieurs usages : bureaux, logements, services, restauration. Ces opérations demandent un montage précis et une coordination serrée.</p>"),
            ("Nos réalisations à Bordeaux", "<p><strong>The Babel Community</strong> : montage et co-promotion d'un programme de 8 500 m² réunissant coliving (230 lits), coworking, fitness et restaurant, 25 M€ de travaux, avec Nadau Architecture.</p><p><strong>Upsilon</strong> : mission d'AMO complète sur 2 800 m² de bureaux et logements, 6,6 M€ de travaux, livré en 2023 avec Hobo Architecture.</p>"),
            ("Partout dans la métropole", "<p>Au-delà de Bordeaux, nous intervenons à Mérignac, au Haillan, à Pessac, à Canéjan, à Floirac et à Martignas-sur-Jalle, et partout en Nouvelle-Aquitaine.</p>"),
        ],
        "faq": [("Travaillez-vous sur des programmes mixtes ?", "Oui : The Babel Community associe coliving, coworking, fitness et restaurant, et Upsilon bureaux et logements.")],
        "projects": ["coliving-bordeaux-the-babel-community", "amo-bordeaux-upsilon-bureaux-logements"], "near": ["immobilier-entreprise-merignac", "immobilier-entreprise-pessac", "immobilier-entreprise-floirac"],
    },
    {
        "slug": "immobilier-entreprise-canejan", "ville": "Canéjan", "cp": "33610", "dans": "à Canéjan",
        "img": "investissement-bureaux-laboratoires-canejan",
        "title": "Bureaux et laboratoires à Canéjan (33610) | Real Concept",
        "meta": "À Canéjan, Real Concept détient et gère 1 500 m² de bureaux et laboratoires occupés par des entreprises innovantes. Investissement et property au sud-ouest de Bordeaux.",
        "h1": "Bureaux et laboratoires à Canéjan",
        "lead": "À Canéjan, Real Concept détient et gère 1 500 m² de bureaux et de laboratoires, occupés par des entreprises innovantes.",
        "sections": [
            ("Canéjan, au sud-ouest de la métropole", "<p>Canéjan se trouve au sud-ouest de Bordeaux, près de Pessac et de Gradignan, avec un accès rapide à la rocade et à l'A63. Ses zones d'activités accueillent des PME et des entreprises technologiques qui cherchent des locaux plus accessibles qu'en ville.</p>"),
            ("Notre site de Canéjan", "<p>Real Concept y détient et gère 1 500 m² de bureaux et de laboratoires. Le site accueille Elysia Bioscience, Cosmoya, Neo Earth et Ciele Inovelec. C'est un exemple de nos métiers d'investissement et de property : un bâtiment occupé, entretenu et suivi par un propriétaire présent.</p>"),
            ("Une surface vous intéresse ?", "<p>Contactez-nous pour connaître les disponibilités à Canéjan ou dans nos autres sites autour de Bordeaux.</p>"),
        ],
        "faq": [("Y a-t-il des bureaux disponibles à Canéjan ?", "Contactez-nous pour connaître les disponibilités du moment.")],
        "projects": ["bureaux-laboratoires-canejan"], "near": ["immobilier-entreprise-pessac", "immobilier-entreprise-bordeaux", "immobilier-entreprise-merignac"],
    },
    {
        "slug": "immobilier-entreprise-floirac", "ville": "Floirac", "cp": "33270", "dans": "à Floirac",
        "img": "amo-floirac-zac-des-quais",
        "title": "Immobilier d'entreprise à Floirac (33270) | Real Concept",
        "meta": "Real Concept à Floirac : AMO complète de la ZAC des Quais, 10 000 m² de bureaux et locaux d'activité sur la rive droite de Bordeaux, 8 M€ de travaux.",
        "h1": "Immobilier d'entreprise à Floirac",
        "lead": "Sur la rive droite, Real Concept a piloté en AMO 10 000 m² de bureaux et locaux d'activité dans la ZAC des Quais.",
        "sections": [
            ("Floirac et la rive droite", "<p>Face à Bordeaux, la rive droite se transforme depuis plusieurs années avec de nouveaux quartiers mêlant logements, bureaux et activités. Les zones d'aménagement concerté y organisent l'arrivée de nouvelles entreprises.</p>"),
            ("La ZAC des Quais", "<p>Real Concept a assuré une mission d'AMO complète sur 10 000 m² de bureaux et de locaux d'activité, avec Archi Concept, pour un coût de travaux communiqué de 8 M€, livrés de 2018 à 2022.</p>"),
            ("Un projet sur la rive droite ?", "<p>Nous connaissons les règles et les acteurs des zones d'aménagement. Parlons de votre projet.</p>"),
        ],
        "faq": [("Intervenez-vous dans les ZAC ?", "Oui. La ZAC des Quais à Floirac en est un exemple : l'AMO y fait aussi le lien avec l'aménageur et la collectivité.")],
        "projects": ["amo-floirac-zac-des-quais"], "near": ["immobilier-entreprise-bordeaux", "immobilier-entreprise-pessac", "immobilier-entreprise-merignac"],
    },
    {
        "slug": "immobilier-entreprise-martignas-sur-jalle", "ville": "Martignas-sur-Jalle", "cp": "33127", "dans": "à Martignas-sur-Jalle",
        "img": "renovation-batiment-activite-martignas-distri-cash",
        "title": "Bâtiment d'activité à Martignas-sur-Jalle (33127) | Real Concept",
        "meta": "Real Concept à Martignas-sur-Jalle : rénovation de Distri Cash, 5 000 m² de bâtiment d'activité et bureaux, 2 M€ de travaux. Promoteur en immobilier d'entreprise.",
        "h1": "Bâtiment d'activité à Martignas-sur-Jalle",
        "lead": "À Martignas-sur-Jalle, Real Concept a rénové comme promoteur Distri Cash, un bâtiment d'activité et de bureaux de 5 000 m².",
        "sections": [
            ("Martignas-sur-Jalle, à l'ouest de la métropole", "<p>À l'ouest de Mérignac, Martignas-sur-Jalle offre du foncier d'activité et un accès vers la rocade et le secteur aéroportuaire. Les entreprises artisanales, logistiques et de distribution y trouvent des surfaces plus importantes qu'en cœur de métropole.</p>"),
            ("Distri Cash, une rénovation", "<p>Real Concept a porté comme promoteur la rénovation d'un bâtiment d'activité et de bureaux de 5 000 m², avec TVA Architecture, pour un coût de travaux communiqué de 2 M€. L'opération est livrée.</p>"),
            ("Rénover plutôt que construire", "<p>Un bâtiment existant bien situé peut souvent être remis à niveau plus vite et pour moins cher qu'une construction neuve. Nous étudions les deux options avec vous.</p>"),
        ],
        "faq": [("Rénovez-vous des bâtiments existants ?", "Oui. Distri Cash à Martignas-sur-Jalle est la rénovation d'un bâtiment de 5 000 m².")],
        "projects": ["renovation-batiment-activite-martignas-distri-cash"], "near": ["immobilier-entreprise-merignac", "immobilier-entreprise-le-haillan", "immobilier-entreprise-bordeaux"],
    },
    {
        "slug": "immobilier-entreprise-margaux", "ville": "Margaux", "cp": "33460", "dans": "à Margaux",
        "img": "amo-margaux-chateau-giscours",
        "title": "AMO pour les châteaux et chais à Margaux (33460) | Real Concept",
        "meta": "Real Concept à Margaux : AMO complète du Château Giscours, nouveau chai, rénovation du château classé et restaurant. Assistance à maîtrise d'ouvrage dans le Médoc.",
        "h1": "AMO pour les châteaux et les chais à Margaux",
        "lead": "Dans le Médoc, Real Concept accompagne le Château Giscours en AMO : nouveau chai, rénovation du château classé et restaurant.",
        "sections": [
            ("Des projets viticoles et patrimoniaux", "<p>Les propriétés viticoles du Médoc investissent dans leurs chais, leurs lieux d'accueil et leur patrimoine bâti. Ces projets mêlent outil de production, monuments protégés et accueil du public, avec des calendriers liés aux vendanges.</p>"),
            ("Le Château Giscours", "<p>Real Concept assure une mission d'AMO complète pour un nouveau chai, la rénovation du château classé et l'ouverture d'un restaurant, avec l'architecte Daniel Roméo.</p>"),
            ("Votre projet dans le vignoble", "<p>Nous pilotons programme, budget et calendrier pour le compte du propriétaire, et coordonnons l'ensemble des intervenants.</p>"),
        ],
        "faq": [("Accompagnez-vous des propriétés viticoles ?", "Oui, en AMO : le Château Giscours à Margaux en est un exemple.")],
        "projects": ["amo-margaux-chateau-giscours"], "near": ["immobilier-entreprise-le-haillan", "immobilier-entreprise-merignac", "immobilier-entreprise-bordeaux"],
    },
]

HOME_FAQ = [
    ("Que fait Real Concept ?", "Real Concept acquiert, construit et aménage des bâtiments d'activité, des bureaux et des laboratoires en Nouvelle-Aquitaine, à la vente ou à la location clés en main. La société assure aussi des missions d'AMO, investit et gère des bâtiments."),
    ("Où intervenez-vous ?", "À Bordeaux, dans la métropole (Mérignac, Le Haillan, Pessac, Canéjan, Floirac, Martignas-sur-Jalle) et partout en Nouvelle-Aquitaine, jusqu'au Médoc."),
    ("Pouvez-vous construire un bâtiment sur mesure pour mon entreprise ?", "Oui. Nous concevons le bâtiment avec vous, puis nous vous le vendons ou vous le louons clés en main. Si vous avez déjà un terrain, nous pouvons construire dans le cadre d'un contrat de promotion immobilière."),
    ("Qu'est-ce qu'une mission d'AMO ?", "L'assistance à maîtrise d'ouvrage consiste à conseiller et représenter le client qui fait construire : programme, budget, calendrier, suivi du chantier et réception."),
    ("Qui sont les dirigeants de Real Concept ?", "Olivier Agnola et Frédéric Demarest, associés et cogérants."),
]


# ======================================================================
# Retours de Frédéric Demarest (15/12/2026) : Cestas, Pau, Saint-Jean-d'Illac,
# Saint-Sulpice-et-Cameyrac, zone Nouvelle-Aquitaine, photos de référence.
# Tout ce qui est marqué A_VALIDER est à confirmer avec Olivier et Frédéric.
# ======================================================================
SITE["region"] = "Nouvelle-Aquitaine"

PROJECTS += [
    {
        "slug": "batiment-activite-cestas-marticot", "nom": "Marticot", "ville": "cestas",
        "img": "batiment-activite-a-louer-cestas-marticot", "metiers": ["promo"],
        "kind": "Bâtiment d'activité et bureaux rénové, à louer",
        "title": "Bâtiment d'activité à louer à Cestas, ZI de Marticot | Real Concept",
        "meta": "Cestas, ZI de Marticot : bâtiment d'activité et bureaux de 1 308 m² sur un terrain de 4 223 m², 30 places de parking, à 1 km de la rocade. Real Concept promoteur.",
        "h1": "Cestas, un bâtiment d'activité rénové dans la ZI de Marticot",
        "facts": [("Commune", "Cestas (33)"), ("Adresse", "9, chemin de Marticot, ZI de Marticot"), ("Rôle", "Promoteur"),
                  ("Bâtiment", "1 308 m² : atelier, bureaux, mezzanines de stockage"), ("Terrain", "4 223 m²"),
                  ("Stationnement", "30 places"), ("Offre", "À louer")],
        "gallery": [("batiment-activite-a-louer-cestas-marticot", "Le site de Marticot à Cestas (visuel retouché, source Google Maps, non contractuel)"),
                    ("batiment-activite-a-louer-cestas-atelier", "L'atelier libéré, avec ses mezzanines de stockage")],
        "body": [
            ("Le site", "À Cestas, au sud-ouest de Bordeaux, le site du 9, chemin de Marticot est un bâtiment indépendant au cœur de la zone industrielle de Marticot. Il réunit un atelier, des bureaux et des mezzanines de stockage, soit 1 308 m² sur un terrain de 4 223 m², avec 30 places de stationnement."),
            ("Notre rôle", "Real Concept porte l'opération comme promoteur : remise à niveau du bâtiment existant, puis commercialisation auprès d'une entreprise utilisatrice. Rénover un bâtiment d'activité bien placé permet de proposer une surface prête à l'emploi plus vite et pour moins cher qu'une construction neuve."),
            ("Un accès direct à la rocade et à l'A63", "La rocade de Bordeaux est à 1 km et l'A63 dessert directement la zone, en direction d'Arcachon, de Bayonne et de l'Espagne. Le site est voisin d'entreprises établies comme Lectra. Pour visiter le bâtiment ou connaître les conditions de location, contactez directement Olivier Agnola ou Frédéric Demarest."),
        ],
    },
    {
        "slug": "amo-pau-batiments-aeronautiques", "nom": "Plateforme aéronautique de Pau-Pyrénées", "ville": "pau", "dev": True,
        "img": "amo-batiments-aeronautiques-pau-pyrenees", "metiers": ["amo", "dev"],
        "kind": "Quatre bâtiments aéronautiques, dont une aire de démantèlement d'avions",
        "title": "Pau-Pyrénées, AMO de bâtiments aéronautiques et de démantèlement d'avions | Real Concept",
        "meta": "Aéroport de Pau-Pyrénées : Real Concept en AMO de 4 bâtiments aéronautiques, 15 905 m² bâtis, hangars connectés au taxiway et aire de démantèlement d'avions.",
        "h1": "Pau-Pyrénées, des bâtiments aéronautiques pour le démantèlement d'avions",
        "facts": [("Commune", "Pau-Pyrénées (64)"), ("Mission", "AMO"), ("Programme", "4 bâtiments, 15 905 m² bâtis"),
                  ("Ateliers et hangars", "14 705 m²"), ("Bureaux", "1 200 m²"),
                  ("Spécificités", "Connexion au taxiway, aire de démantèlement, portes avion 50 × 15 m"),
                  ("Architecte", "Atelier FGA"), ("Ingénierie", "Artelia"), ("Statut", "En développement")],
        "gallery": [("amo-batiments-aeronautiques-pau-pyrenees", "Vue d'ensemble côté piste (illustration non contractuelle)"),
                    ("amo-hangar-aeronautique-pau-pyrenees", "Vue intérieure d'un hangar (illustration non contractuelle)")],
        "body": [
            ("Le projet", "En bordure de la plateforme aéroportuaire de Pau-Pyrénées, le projet réunit quatre bâtiments à vocation industrielle dédiés à la maintenance et aux activités aéronautiques, dont le démantèlement d'avions en fin de vie. Le programme compte 15 905 m² bâtis : 14 705 m² d'ateliers et de hangars et 1 200 m² de bureaux, complétés par une aire de démantèlement, des aires de stationnement avion et une connexion directe au taxiway."),
            ("Des bâtiments faits pour les avions", "Un hangar aéronautique ne se conçoit pas comme un entrepôt. Les unités font environ 55 × 60 m avec 15 m de hauteur libre, et des portes avion de 50 × 15 m pour accueillir des appareils de type A320 ou B737. Les flux des aéronefs et les flux logistiques sont séparés, et le site prévoit l'arrivée des fluides et la possibilité d'équiper les hangars de ponts roulants."),
            ("Notre mission d'AMO", "Real Concept accompagne le maître d'ouvrage en assistance à maîtrise d'ouvrage, avec l'architecte Atelier FGA et le bureau d'études Artelia : programme, faisabilité, budget et calendrier. C'est un dossier phare pour notre activité dans l'aéronautique, aux côtés des 5 Chemins au Haillan."),
        ],
    },
    {
        "slug": "investissement-saint-jean-d-illac-daher-aerix", "nom": "Saint-Jean-d'Illac", "ville": "saint-jean-d-illac",
        "img": "investissement-immobilier-saint-jean-d-illac", "metiers": ["invest", "property"],
        "kind": "Investissement et property pour DAHER et Aerix Systems",
        "title": "Saint-Jean-d'Illac, investissement et property pour l'aéronautique | Real Concept",
        "meta": "À Saint-Jean-d'Illac, Real Concept investit dans des bâtiments occupés par DAHER et Aerix Systems et assure la gestion du site d'Aerix Systems.",
        "h1": "Saint-Jean-d'Illac, investir aux côtés de l'industrie aéronautique",
        "facts": [("Commune", "Saint-Jean-d'Illac (33)"), ("DAHER", "Investissement"), ("Aerix Systems", "Investissement et property"),
                  ("Surfaces", "À préciser")],  # A_VALIDER : surfaces, dates, GIFI (investissement ?)
        "body": [
            ("Le secteur", "Saint-Jean-d'Illac fait partie du bassin de Bordeaux Aéroparc, à l'ouest de Mérignac, autour de l'aéroport de Bordeaux-Mérignac. Les industriels de l'aéronautique et leurs sous-traitants y cherchent des bâtiments d'activité adaptés à leurs process."),
            ("Notre rôle", "Real Concept y intervient en investisseur : pour DAHER, acteur de l'aéronautique, et pour Aerix Systems, pour qui nous assurons aussi la gestion du site (property). Investir dans les murs d'un industriel installé durablement, puis rester présent pour faire évoluer le bâtiment avec lui : c'est la logique de nos métiers d'investissement et de property."),
        ],
    },
    {
        "slug": "amo-saint-sulpice-et-cameyrac", "nom": "Saint-Sulpice-et-Cameyrac", "ville": "saint-sulpice-et-cameyrac", "dev": True,
        "img": "amo-saint-sulpice-et-cameyrac", "metiers": ["amo", "dev"],
        "kind": "AMO sur la rive droite, permis de construire déposé",
        "title": "Saint-Sulpice-et-Cameyrac, une mission d'AMO sur la rive droite | Real Concept",
        "meta": "Saint-Sulpice-et-Cameyrac : Real Concept accompagne le projet en AMO. Permis de construire déposé, travaux prévus en 2027. Immobilier d'entreprise sur la rive droite.",
        "h1": "Saint-Sulpice-et-Cameyrac, un projet en AMO sur la rive droite",
        "facts": [("Commune", "Saint-Sulpice-et-Cameyrac (33)"), ("Mission", "AMO"), ("Permis de construire", "Déposé"),
                  ("Travaux", "Prévus en 2027"), ("Programme", "À préciser")],  # A_VALIDER : programme, surface, architecte
        "body": [
            ("Le projet", "À l'est de Bordeaux, sur la rive droite, Saint-Sulpice-et-Cameyrac accueille un projet que Real Concept accompagne en assistance à maîtrise d'ouvrage. Le permis de construire est déposé et les travaux sont prévus en 2027."),
            ("Pourquoi c'est important", "Après la ZAC des Quais à Floirac, ce dossier étend notre présence sur la rive droite, un secteur où les entreprises trouvent du foncier et un accès rapide à la rocade et à l'A89."),
        ],
    },
]

# Photos de référence ajoutées aux fiches existantes
for _p in PROJECTS:
    if _p["slug"] == "promotion-immobiliere-pessac-fineheart":
        _p["gallery"] = [("promotion-immobiliere-pessac-fineheart-plateau-bureaux", "Un plateau de bureaux livré"),
                         ("promotion-immobiliere-pessac-fineheart-terrasse", "Terrasse en étage"),
                         ("promotion-immobiliere-pessac-fineheart-vue-aerienne", "Vue aérienne du bâtiment livré"),
                         ("promotion-immobiliere-pessac-fineheart-facade-arriere", "Façade arrière"),
                         ("promotion-immobiliere-pessac-fineheart-parvis", "Parvis végétalisé"),
                         ("promotion-immobiliere-pessac-fineheart-chantier", "En chantier, vue aérienne")]
    if _p["slug"] == "amo-bordeaux-upsilon-bureaux-logements":
        _p["gallery"] = [("amo-bordeaux-upsilon-livraison", "Upsilon à la livraison : terrasses plantées en gradins"),
                         ("amo-bordeaux-upsilon-facade", "Façade sur rue"),
                         ("amo-bordeaux-upsilon-gros-oeuvre", "Gros œuvre")]
    if _p["slug"] == "amo-pessac-coeur-bersol":
        _p["gallery"] = [("amo-pessac-coeur-bersol-pergola", "Pergola et cheminements plantés"),
                         ("amo-pessac-coeur-bersol-batiment-activite", "Bâtiment d'activité et parking"),
                         ("amo-pessac-coeur-bersol-allee", "Allée piétonne et bureaux"),
                         ("amo-pessac-coeur-bersol-jardins", "Jardins entre les bâtiments"),
                         ("amo-pessac-coeur-bersol-hall", "Hall d'accueil aménagé"),
                         ("amo-pessac-coeur-bersol-chantier", "En chantier")]
    if _p["slug"] == "amo-floirac-zac-des-quais":
        _p["gallery"] = [("amo-floirac-zac-des-quais-charpente", "Charpente métallique en cours de montage"),
                         ("amo-floirac-zac-des-quais-structure", "Structure et nacelle"),
                         ("amo-floirac-zac-des-quais-bardage", "Pose du bardage")]
    if _p["slug"] == "bureaux-laboratoires-canejan":
        _p["gallery"] = [("investissement-bureaux-laboratoires-canejan-facade", "Façade et escalier extérieur"),
                         ("investissement-bureaux-laboratoires-canejan-jardin", "Le bâtiment côté jardin"),
                         ("investissement-bureaux-laboratoires-canejan-plateau", "Plateau en cours d'aménagement")]

# Métiers : photos de référence (demande de Frédéric) + nouvelles références
_GAL = {
    "amo": [("amo-bordeaux-upsilon-livraison", "Upsilon · Bordeaux", "amo-bordeaux-upsilon-bureaux-logements"),
            ("amo-batiments-aeronautiques-pau-pyrenees", "Bâtiments aéronautiques · Pau-Pyrénées (illustration)", "amo-pau-batiments-aeronautiques"),
            ("amo-pessac-coeur-bersol", "Cœur Bersol · Pessac", "amo-pessac-coeur-bersol")],
    "promo": [("promotion-immobiliere-pessac-fineheart-facade", "FineHeart · Pessac", "promotion-immobiliere-pessac-fineheart"),
              ("promotion-coliving-bordeaux-the-babel-community", "The Babel Community · Bordeaux", "coliving-bordeaux-the-babel-community"),
              ("batiment-activite-a-louer-cestas-marticot", "Marticot · Cestas", "batiment-activite-cestas-marticot")],
}
_REFS = {
    "amo": ["amo-pau-batiments-aeronautiques", "amo-bordeaux-upsilon-bureaux-logements", "amo-saint-sulpice-et-cameyrac", "amo-pessac-coeur-bersol", "amo-floirac-zac-des-quais", "amo-margaux-chateau-giscours"],
    "promo": ["promotion-immobiliere-pessac-fineheart", "coliving-bordeaux-the-babel-community", "batiment-activite-cestas-marticot", "batiment-activite-le-haillan-5-chemins", "renovation-batiment-activite-martignas-distri-cash"],
    "invest": ["investissement-saint-jean-d-illac-daher-aerix", "bureaux-laboratoires-canejan", "promotion-immobiliere-pessac-fineheart", "amo-pessac-coeur-bersol", "batiment-activite-le-haillan-5-chemins"],
    "property": ["investissement-saint-jean-d-illac-daher-aerix", "bureaux-laboratoires-canejan", "amo-pessac-coeur-bersol"],
}
for _s in SERVICES:
    if _s["key"] in _GAL:
        _s["gallery"] = _GAL[_s["key"]]
    _s["refs"] = _REFS[_s["key"]]
    if _s["key"] == "amo":
        _s["img2"] = "amo-bordeaux-upsilon-facade"
        _s["sections"][2] = ("Bureaux, logements, bâtiments aéronautiques et sites patrimoniaux",
             "<p>Nos missions d'AMO couvrent des programmes très différents en Nouvelle-Aquitaine. À Pau, nous accompagnons quatre bâtiments aéronautiques en bordure de l'aéroport de Pau-Pyrénées : 15 905 m² de hangars, d'ateliers et de bureaux, avec une aire dédiée au démantèlement d'avions. À Bordeaux, Upsilon réunit bureaux et logements. À Pessac, Cœur Bersol représente 20 000 m² de bureaux, locaux d'activité et laboratoires, 30 M€ de travaux livrés de 2018 à 2022. À Floirac, la ZAC des Quais compte 10 000 m² de bureaux et locaux d'activité. À Saint-Sulpice-et-Cameyrac, sur la rive droite, le permis est déposé et les travaux sont prévus en 2027. À Margaux, nous accompagnons le Château Giscours pour un nouveau chai, la rénovation du château classé et un restaurant.</p>"
             "<p>Cette diversité est utile à nos clients : un hangar d'avions, un laboratoire et un immeuble de bureaux ne posent pas les mêmes questions, et nous les avons déjà rencontrées.</p>")
        _s["faq"][2] = ("Intervenez-vous hors de Bordeaux ?", "Oui, partout en Nouvelle-Aquitaine : nos références vont de Pessac, Floirac et Saint-Sulpice-et-Cameyrac jusqu'à Margaux, dans le Médoc, et à Pau, dans les Pyrénées-Atlantiques.")
        _s["meta"] = "AMO à Bordeaux et en Nouvelle-Aquitaine : Real Concept pilote votre projet immobilier d'entreprise, du programme à la livraison. Bureaux, activité, laboratoires, bâtiments aéronautiques à Pau."
    if _s["key"] == "promo":
        _s["sections"][3] = ("Le contrat de promotion immobilière (CPI)", _s["sections"][3][1])
        _s["sections"][1] = ("Acquérir : trouver le bon terrain ou le bon bâtiment",
             "<p>Tout commence par le foncier. Un terrain bien desservi, au bon endroit pour vos clients et vos salariés, compatible avec les règles d'urbanisme et avec votre activité. Nous repérons les parcelles, vérifions leur constructibilité et leurs contraintes, puis nous les acquérons. Quand un bâtiment existant peut être réhabilité, comme pour Distri Cash à Martignas-sur-Jalle ou dans la ZI de Marticot à Cestas, la rénovation est souvent plus rapide et plus économique.</p>")
    if _s["key"] == "invest":
        _s["sections"][2] = ("Quels actifs ?",
             "<p>Nous travaillons sur des bâtiments d'activité, des bureaux, des laboratoires et des programmes d'usages mixtes, en Nouvelle-Aquitaine. À Saint-Jean-d'Illac, nous investissons dans des bâtiments occupés par DAHER et Aerix Systems. À Canéjan, nous détenons et gérons 1 500 m² de bureaux et de laboratoires occupés par des entreprises innovantes. À Pessac, une partie historique de Cœur Bersol, 7 000 m², est suivie en investissement et en property. Au Haillan, nous sommes promoteur et investisseur des 5 Chemins, destinés à l'aéronautique, au spatial et à la défense.</p>")
    if _s["key"] == "property":
        _s["sections"][2] = ("Des sites occupés par des entreprises innovantes",
             "<p>À Saint-Jean-d'Illac, nous assurons la gestion du site d'Aerix Systems. À Canéjan, nous gérons 1 500 m² de bureaux et de laboratoires occupés par Elysia Bioscience, Cosmoya, Neo Earth et Ciele Inovelec. À Pessac, 7 000 m² du site de Cœur Bersol sont suivis en investissement et en property. Ces sites accueillent des activités exigeantes, ateliers industriels, laboratoires, salles techniques, qui demandent une gestion attentive des équipements.</p>")

CITIES += [
    {
        "slug": "immobilier-entreprise-cestas", "ville": "Cestas", "cp": "33610", "dans": "à Cestas",
        "img": "batiment-activite-a-louer-cestas-marticot",
        "title": "Bâtiment d'activité à louer à Cestas (33610) | Real Concept",
        "meta": "Real Concept à Cestas : bâtiment d'activité et bureaux de 1 308 m² dans la ZI de Marticot, terrain de 4 223 m², 30 places, à 1 km de la rocade et de l'A63.",
        "h1": "Immobilier d'entreprise à Cestas",
        "lead": "À Cestas, dans la ZI de Marticot, Real Concept propose à la location un bâtiment d'activité et de bureaux rénové de 1 308 m².",
        "sections": [
            ("Cestas, au sud-ouest de la métropole", "<p>Cestas est voisine de Canéjan et de Pessac, au sud-ouest de Bordeaux. Ses zones d'activités, dont la ZI de Marticot, sont desservies directement par l'A63 et à 1 km de la rocade : un emplacement recherché par les entreprises artisanales, industrielles et logistiques.</p>"),
            ("Notre site de Marticot", "<p>Au 9, chemin de Marticot, Real Concept porte comme promoteur un bâtiment indépendant : atelier, bureaux et mezzanines de stockage, 1 308 m² sur un terrain de 4 223 m², avec 30 places de stationnement. Le bâtiment est proposé à la location.</p>"),
            ("Un projet à Cestas ?", "<p>Visite, conditions de location, aménagements : contactez directement Olivier Agnola ou Frédéric Demarest.</p>"),
        ],
        "faq": [("Le bâtiment de Cestas est-il disponible ?", "Oui, il est proposé à la location. Contactez-nous pour organiser une visite.")],
        "projects": ["batiment-activite-cestas-marticot"], "near": ["immobilier-entreprise-canejan", "immobilier-entreprise-pessac", "immobilier-entreprise-merignac"],
    },
    {
        "slug": "immobilier-entreprise-saint-jean-d-illac", "ville": "Saint-Jean-d'Illac", "cp": "33127", "dans": "à Saint-Jean-d'Illac",
        "img": "investissement-immobilier-saint-jean-d-illac",
        "title": "Immobilier d'entreprise à Saint-Jean-d'Illac (33127) | Real Concept",
        "meta": "Real Concept à Saint-Jean-d'Illac : investissement dans des bâtiments occupés par DAHER et Aerix Systems, gestion du site d'Aerix Systems. Secteur Bordeaux Aéroparc.",
        "h1": "Immobilier d'entreprise à Saint-Jean-d'Illac",
        "lead": "À Saint-Jean-d'Illac, Real Concept investit aux côtés de l'industrie aéronautique : DAHER et Aerix Systems.",
        "sections": [
            ("Saint-Jean-d'Illac, à l'ouest de l'aéroport", "<p>Saint-Jean-d'Illac fait partie du bassin de Bordeaux Aéroparc, avec Mérignac, Le Haillan, Saint-Médard-en-Jalles et Martignas-sur-Jalle. Les entreprises de l'aéronautique et leurs sous-traitants y trouvent du foncier et des bâtiments d'activité à quelques minutes de l'aéroport et de la rocade.</p>"),
            ("Nos opérations à Saint-Jean-d'Illac", "<p>Real Concept y est investisseur pour DAHER, et investisseur et gestionnaire (property) pour Aerix Systems.</p>"),
            ("Un projet à Saint-Jean-d'Illac ?", "<p>Construire, louer, investir ou confier la gestion d'un bâtiment : parlons de votre projet.</p>"),
        ],
        "faq": [("Investissez-vous dans des bâtiments occupés par des industriels ?", "Oui. À Saint-Jean-d'Illac, nous investissons dans des bâtiments occupés par DAHER et Aerix Systems.")],
        "projects": ["investissement-saint-jean-d-illac-daher-aerix"], "near": ["immobilier-entreprise-martignas-sur-jalle", "immobilier-entreprise-le-haillan", "immobilier-entreprise-merignac"],
    },
    {
        "slug": "immobilier-entreprise-pau", "ville": "Pau", "cp": "64000", "dans": "à Pau", "dept": "Pyrénées-Atlantiques (64)",
        "img": "amo-batiments-aeronautiques-pau-pyrenees",
        "title": "Bâtiments aéronautiques à Pau-Pyrénées, AMO | Real Concept",
        "meta": "Real Concept à Pau : AMO de 4 bâtiments aéronautiques en bordure de l'aéroport de Pau-Pyrénées, 15 905 m² bâtis, hangars et aire de démantèlement d'avions.",
        "h1": "Bâtiments aéronautiques à Pau",
        "lead": "En bordure de l'aéroport de Pau-Pyrénées, Real Concept accompagne en AMO quatre bâtiments dédiés à la maintenance et au démantèlement d'avions.",
        "sections": [
            ("Pau, une plateforme aéroportuaire", "<p>L'aéroport de Pau-Pyrénées offre du foncier directement relié aux pistes, une ressource rare pour les entreprises de maintenance, de stockage et de démantèlement d'avions. Un bâtiment connecté au taxiway permet d'y faire entrer les appareils sans rupture de charge.</p>"),
            ("Notre projet à Pau-Pyrénées", "<p>Quatre bâtiments, 15 905 m² bâtis : 14 705 m² d'ateliers et de hangars et 1 200 m² de bureaux, avec une aire de démantèlement, des aires de stationnement avion et des portes de 50 × 15 m pour des appareils de type A320 ou B737. Real Concept accompagne le maître d'ouvrage en AMO, avec Atelier FGA et Artelia.</p>"),
            ("Au-delà de la Gironde", "<p>Nos bureaux sont à Mérignac, au cœur de la filière aéronautique bordelaise, et nous intervenons dans toute la Nouvelle-Aquitaine. Parlons de votre projet.</p>"),
        ],
        "faq": [("Concevez-vous des hangars pour avions ?", "Oui. À Pau-Pyrénées, nous accompagnons en AMO quatre bâtiments aéronautiques connectés au taxiway, dont une aire de démantèlement d'avions.")],
        "projects": ["amo-pau-batiments-aeronautiques"], "near": ["immobilier-entreprise-le-haillan", "immobilier-entreprise-saint-jean-d-illac", "immobilier-entreprise-merignac"],
    },
    {
        "slug": "immobilier-entreprise-saint-sulpice-et-cameyrac", "ville": "Saint-Sulpice-et-Cameyrac", "cp": "33450", "dans": "à Saint-Sulpice-et-Cameyrac",
        "img": "amo-saint-sulpice-et-cameyrac",
        "title": "Immobilier d'entreprise à Saint-Sulpice-et-Cameyrac (33450) | Real Concept",
        "meta": "Real Concept à Saint-Sulpice-et-Cameyrac : mission d'AMO sur la rive droite de Bordeaux, permis de construire déposé, travaux prévus en 2027.",
        "h1": "Immobilier d'entreprise à Saint-Sulpice-et-Cameyrac",
        "lead": "Sur la rive droite, Real Concept accompagne en AMO un projet à Saint-Sulpice-et-Cameyrac : permis déposé, travaux en 2027.",
        "sections": [
            ("La rive droite, au-delà de la rocade", "<p>À l'est de Bordeaux, Saint-Sulpice-et-Cameyrac se situe entre la métropole et l'Entre-deux-Mers, près de l'A89. Les entreprises de la rive droite y trouvent des terrains et un accès rapide à l'agglomération.</p>"),
            ("Notre projet", "<p>Real Concept accompagne le projet en assistance à maîtrise d'ouvrage. Le permis de construire est déposé et les travaux sont prévus en 2027.</p>"),
            ("Un projet sur la rive droite ?", "<p>De Floirac à Saint-Sulpice-et-Cameyrac, nous connaissons les acteurs de la rive droite. Parlons de votre projet.</p>"),
        ],
        "faq": [("Intervenez-vous sur la rive droite ?", "Oui : à Floirac (ZAC des Quais) et à Saint-Sulpice-et-Cameyrac, où le permis est déposé.")],
        "projects": ["amo-saint-sulpice-et-cameyrac"], "near": ["immobilier-entreprise-floirac", "immobilier-entreprise-bordeaux", "immobilier-entreprise-merignac"],
    },
]
for _c in CITIES:
    if _c["slug"] == "immobilier-entreprise-floirac":
        _c["near"] = ["immobilier-entreprise-saint-sulpice-et-cameyrac", "immobilier-entreprise-bordeaux", "immobilier-entreprise-pessac"]
    if _c["slug"] == "immobilier-entreprise-canejan":
        _c["near"] = ["immobilier-entreprise-cestas", "immobilier-entreprise-pessac", "immobilier-entreprise-bordeaux"]
    if _c["slug"] == "immobilier-entreprise-martignas-sur-jalle":
        _c["near"] = ["immobilier-entreprise-saint-jean-d-illac", "immobilier-entreprise-merignac", "immobilier-entreprise-le-haillan"]
    if _c["slug"] == "immobilier-entreprise-bordeaux":
        _c["sections"][2] = ("Partout en Nouvelle-Aquitaine", "<p>Au-delà de Bordeaux, nous intervenons à Mérignac, au Haillan, à Pessac, à Canéjan, à Cestas, à Saint-Jean-d'Illac, à Floirac, à Saint-Sulpice-et-Cameyrac et à Martignas-sur-Jalle, jusqu'à Margaux et Pau.</p>")

HOME_FAQ[0] = ("Que fait Real Concept ?", "Real Concept acquiert, construit et aménage des bâtiments d'activité, des bureaux et des laboratoires en Nouvelle-Aquitaine, à la vente ou à la location clés en main. La société assure aussi des missions d'AMO, investit et gère des bâtiments.")
HOME_FAQ[1] = ("Où intervenez-vous ?", "À Bordeaux, dans la métropole (Mérignac, Le Haillan, Pessac, Canéjan, Cestas, Saint-Jean-d'Illac, Floirac, Martignas-sur-Jalle), sur la rive droite (Saint-Sulpice-et-Cameyrac) et partout en Nouvelle-Aquitaine, du Médoc à Pau.")


# Sites internet des entreprises utilisatrices des locaux (demande d'Alex 15/12) : lien sur la 1re mention de chaque page
USER_LINKS = {
    "FineHeart": "https://fineheart.fr/",
    "Elysia Bioscience": "https://www.elysia-bioscience.com/",
    "Cosmoya": "https://www.cosmoya.fr/",
    "Neo Earth": "https://neoearth.fr/",
    "Ciele Inovelec": "https://inovelec-groupe.com/",
    "DAHER": "https://www.daher.com/",
    "Aerix Systems": "https://aerix-systems.com/",
    "The Babel Community": "https://www.thebabelcommunity.com/bordeaux/",
    # Architectes et ingénierie (demande d'Alex 15/12)
    "Hobo Architecture": "https://www.hobo.fr/",
    "TVA Architecture": "https://architectes-tva.fr/",
    "Nadau Architecture": "https://www.nadau-architecture.com/",
    "Atelier FGA": "https://atelierfga.com/",
    "Artelia": "https://www.arteliagroup.com/fr/",
}


# Projets en développement en tête de liste (demande d'Alex 15/12)
DEV_FIRST = ["batiment-activite-le-haillan-5-chemins", "amo-pau-batiments-aeronautiques", "amo-saint-sulpice-et-cameyrac", "amo-margaux-chateau-giscours"]
PROJECTS.sort(key=lambda p: DEV_FIRST.index(p["slug"]) if p["slug"] in DEV_FIRST else len(DEV_FIRST))
HOME_DEV_TRIO = DEV_FIRST[:3]


# Textes alternatifs des images (grille SEO, étape « Optimisez les images ») : métier ou mot-clé + commune + description.
# img() les utilise partout où l'image apparaît.
IMG_ALT = {
    "amo-bordeaux-upsilon-bureaux-logements": "AMO à Bordeaux : Upsilon, bureaux et logements livrés en 2023, terrasses plantées en gradins",
    "amo-bordeaux-upsilon-livraison": "AMO à Bordeaux : immeuble Upsilon à la livraison, bureaux et logements à terrasses végétalisées",
    "amo-bordeaux-upsilon-facade": "AMO à Bordeaux : façade sur rue de l'immeuble de bureaux et logements Upsilon",
    "amo-bordeaux-upsilon-gros-oeuvre": "AMO à Bordeaux : chantier Upsilon, gros œuvre de l'immeuble de bureaux et logements",
    "amo-floirac-zac-des-quais": "AMO à Floirac : locaux d'activité livrés dans la ZAC des Quais, rive droite de Bordeaux",
    "amo-floirac-zac-des-quais-charpente": "AMO à Floirac : montage de la charpente métallique d'un bâtiment d'activité, ZAC des Quais",
    "amo-floirac-zac-des-quais-structure": "AMO à Floirac : structure métallique d'un local d'activité en construction, ZAC des Quais",
    "amo-floirac-zac-des-quais-bardage": "AMO à Floirac : pose du bardage d'un bâtiment d'activité, ZAC des Quais",
    "amo-margaux-chateau-giscours": "AMO à Margaux : Château Giscours, nouveau chai et rénovation du château classé dans le Médoc",
    "amo-pessac-coeur-bersol": "AMO à Pessac : Cœur Bersol, bureaux, laboratoires et jardins plantés dans le parc d'activités de Bersol",
    "amo-pessac-coeur-bersol-pergola": "AMO à Pessac : pergola et cheminements plantés entre les bureaux de Cœur Bersol",
    "amo-pessac-coeur-bersol-batiment-activite": "AMO à Pessac : bâtiment d'activité et parking du site Cœur Bersol, parc de Bersol",
    "amo-pessac-coeur-bersol-allee": "AMO à Pessac : allée piétonne le long des bureaux de Cœur Bersol",
    "amo-pessac-coeur-bersol-jardins": "AMO à Pessac : jardins entre les bâtiments de bureaux de Cœur Bersol",
    "amo-pessac-coeur-bersol-hall": "AMO à Pessac : hall d'accueil aménagé d'un immeuble de bureaux, Cœur Bersol",
    "amo-pessac-coeur-bersol-chantier": "AMO à Pessac : chantier des bureaux et laboratoires de Cœur Bersol",
    "amo-batiments-aeronautiques-pau-pyrenees": "AMO à Pau : quatre bâtiments aéronautiques et aire de démantèlement d'avions, aéroport de Pau-Pyrénées (illustration)",
    "amo-hangar-aeronautique-pau-pyrenees": "AMO à Pau : intérieur d'un hangar aéronautique à l'aéroport de Pau-Pyrénées (illustration)",
    "amo-saint-sulpice-et-cameyrac": "AMO à Saint-Sulpice-et-Cameyrac : perspective des cellules commerciales et d'entrepôts, route de Libourne",
    "batiment-activite-a-louer-cestas-marticot": "Bâtiment d'activité et bureaux à louer à Cestas, 1 308 m² dans la ZI de Marticot",
    "batiment-activite-a-louer-cestas-atelier": "Atelier à louer à Cestas avec mezzanines de stockage, ZI de Marticot",
    "batiment-activite-le-haillan-5-chemins": "Bâtiments d'activité et bureaux pour l'aéronautique au Haillan, Les 5 Chemins à Bordeaux Aéroparc",
    "batiment-activite-livre-bordeaux": "Bâtiment d'activité livré près de Bordeaux, ateliers et bureaux pour une entreprise",
    "bureaux-real-concept-merignac-technowest": "Bureaux de Real Concept à Mérignac, Le Cockpit, Bordeaux Technowest : Olivier Agnola et Frédéric Demarest",
    "construction-batiment-activite-bordeaux": "Construction d'un bâtiment d'activité près de Bordeaux : charpente métallique en cours de montage",
    "construction-batiment-activite-le-haillan-charpente": "Construction d'un bâtiment d'activité au Haillan : charpente métallique",
    "construction-batiment-activite-le-haillan-facades": "Construction d'un bâtiment d'activité au Haillan : pose des façades",
    "facades-batiment-activite-bordeaux": "Façades d'un bâtiment d'activité en construction près de Bordeaux",
    "frederic-demarest-real-concept": "Frédéric Demarest, associé cogérant de Real Concept, immobilier d'entreprise à Bordeaux",
    "olivier-agnola-real-concept": "Olivier Agnola, associé cogérant de Real Concept, immobilier d'entreprise à Bordeaux",
    "investissement-bureaux-laboratoires-canejan": "Investissement à Canéjan : bureaux et laboratoires de 1 500 m² gérés par Real Concept",
    "investissement-bureaux-laboratoires-canejan-facade": "Investissement à Canéjan : façade et escalier extérieur des bureaux et laboratoires",
    "investissement-bureaux-laboratoires-canejan-jardin": "Investissement à Canéjan : bureaux et laboratoires côté jardin",
    "investissement-bureaux-laboratoires-canejan-plateau": "Investissement à Canéjan : plateau de bureaux en cours d'aménagement",
    "investissement-immobilier-saint-jean-d-illac": "Investissement immobilier à Saint-Jean-d'Illac : bâtiments aéronautiques DAHER et Aerix Systems, photo à venir",
    "parc-activite-le-haillan-amenage": "Parc d'activités aménagé au Haillan : bâtiments d'activité, bureaux et espaces verts",
    "promotion-coliving-bordeaux-the-babel-community": "Promotion à Bordeaux : The Babel Community Chartrons, coliving et coworking autour d'un parc boisé",
    "promotion-immobiliere-pessac-fineheart": "Promotion immobilière à Pessac : bâtiment FineHeart, bureaux, salles blanches et laboratoires avenue de Canteranne",
    "promotion-immobiliere-pessac-fineheart-facade": "Promotion immobilière à Pessac : façade du bâtiment FineHeart, bureaux et laboratoires",
    "promotion-immobiliere-pessac-fineheart-facade-arriere": "Promotion immobilière à Pessac : façade arrière du bâtiment FineHeart",
    "promotion-immobiliere-pessac-fineheart-parvis": "Promotion immobilière à Pessac : parvis végétalisé du bâtiment FineHeart",
    "promotion-immobiliere-pessac-fineheart-plateau-bureaux": "Promotion immobilière à Pessac : plateau de bureaux livré dans le bâtiment FineHeart",
    "promotion-immobiliere-pessac-fineheart-terrasse": "Promotion immobilière à Pessac : terrasse en étage du bâtiment FineHeart",
    "promotion-immobiliere-pessac-fineheart-vue-aerienne": "Promotion immobilière à Pessac : vue aérienne du bâtiment FineHeart livré",
    "promotion-immobiliere-pessac-fineheart-chantier": "Promotion immobilière à Pessac : chantier du bâtiment FineHeart vu du ciel",
    "real-concept-logo": "Real Concept, immobilier d'entreprise à Bordeaux",
    "real-concept-logo-grand": "Real Concept, promoteur immobilier d'entreprise à Bordeaux",
    "renovation-batiment-activite-martignas-distri-cash": "Rénovation d'un bâtiment d'activité à Martignas-sur-Jalle : Distri Cash, 5 000 m² d'ateliers et bureaux",
    "terrain-a-batir-entreprise-bordeaux-gironde": "Terrain à bâtir pour entreprise près de Bordeaux, en Gironde",
    "terrain-le-haillan-avant-travaux": "Terrain avant travaux au Haillan, futur parc d'activités des 5 Chemins",
}

# Olivier Agnola toujours en premier (demande d'Alex 15/12)
SITE["contacts"].sort(key=lambda c: 0 if c["nom"].startswith("Olivier") else 1)


# ---- 15/12 audit SEO : titres <= ~65 caractères et méta-descriptions <= ~160 (grille, étapes 3-4)
TITLE_FIX = {
    "realisations.html": "Nos réalisations : bureaux, locaux, laboratoires | Real Concept",
    "amo-pau-batiments-aeronautiques.html": "AMO bâtiments aéronautiques à Pau-Pyrénées | Real Concept",
    "investissement-saint-jean-d-illac-daher-aerix.html": "Investissement aéronautique à Saint-Jean-d'Illac | Real Concept",
    "amo-saint-sulpice-et-cameyrac.html": "AMO à Saint-Sulpice-et-Cameyrac (Gironde) | Real Concept",
    "bureaux-laboratoires-canejan.html": "Bureaux et laboratoires à louer à Canéjan | Real Concept",
    "actualites.html": "Actualités immobilier d'entreprise Bordeaux | Real Concept",
    "batiment-activite-le-haillan-5-chemins.html": "Bâtiments d'activité au Haillan, 5 Chemins | Real Concept",
    "renovation-batiment-activite-martignas-distri-cash.html": "Rénovation bâtiment d'activité à Martignas | Real Concept",
    "immobilier-entreprise-nouvelle-aquitaine.html": "Immobilier d'entreprise en Nouvelle-Aquitaine | Real Concept",
    "immobilier-entreprise-saint-sulpice-et-cameyrac.html": "Immobilier d'entreprise Saint-Sulpice-et-Cameyrac | Real Concept",
    "amo-margaux-chateau-giscours.html": "AMO du Château Giscours à Margaux | Real Concept",
    "contact.html": "Contact : immobilier d'entreprise à Mérignac | Real Concept",
}
META_FIX = {
    "amo-bordeaux.html": "AMO à Bordeaux : Real Concept pilote votre projet immobilier d'entreprise, du programme à la livraison. Bureaux, locaux d'activité, laboratoires, aéronautique.",
    "gestion-immobiliere-entreprise-bordeaux.html": "Property management à Bordeaux : Real Concept gère bureaux, locaux d'activité et laboratoires en Nouvelle-Aquitaine, en propriétaire présent.",
    "investissement-immobilier-entreprise-bordeaux.html": "Investir dans l'immobilier d'entreprise à Bordeaux avec Real Concept : montage d'opérations, partenaires investisseurs, bâtiments d'activité et bureaux loués.",
    "promotion-immobiliere-entreprise-bordeaux.html": "Promoteur d'immobilier d'entreprise à Bordeaux : Real Concept construit bâtiments d'activité et bureaux, à la vente ou à la location clés en main.",
    "real-concept.html": "Real Concept, fondée par Olivier Agnola et Frédéric Demarest : promotion, investissement, AMO et gestion d'immobilier d'entreprise à Bordeaux.",
    "immobilier-entreprise-nouvelle-aquitaine.html": "Bâtiments d'activité, bureaux et laboratoires à Bordeaux, Mérignac, Le Haillan, Pessac, Cestas, Pau… Real Concept en Nouvelle-Aquitaine.",
    "realisations.html": "Nos réalisations en immobilier d'entreprise à Bordeaux et en Nouvelle-Aquitaine : bureaux, locaux d'activité, laboratoires, coliving, aéronautique.",
    "amo-saint-sulpice-et-cameyrac.html": None,
}
META_FIX = {k: v for k, v in META_FIX.items() if v}


# ---- 15/12 : perspectives 3D du PC envoyées par Frédéric (TVA Architectes, PC 06a/06b, cartouche retiré)
IMG_ALT["amo-saint-sulpice-et-cameyrac-vue-aerienne"] = "AMO à Saint-Sulpice-et-Cameyrac : vue aérienne du projet d'entrepôts et de commerces avec toiture photovoltaïque"
for _p in PROJECTS:
    if _p["slug"] == "amo-saint-sulpice-et-cameyrac":
        _p["h1"] = "Saint-Sulpice-et-Cameyrac, commerces et entrepôts en AMO"
        _p["kind"] = "AMO : 2 commerces et 5 entrepôts, permis de construire déposé"
        _p["meta"] = "Saint-Sulpice-et-Cameyrac, route de Libourne : 2 commerces et 5 entrepôts (787 m²) accompagnés par Real Concept en AMO. Permis déposé, travaux en 2027."
        _p["facts"] = [("Commune", "Saint-Sulpice-et-Cameyrac (33)"), ("Adresse", "1, route de Libourne"), ("Mission", "AMO"),
                       ("Programme", "2 commerces et 5 entrepôts avec mezzanine"), ("Surface de plancher", "787 m²"), ("Terrain", "1 920 m²"),
                       ("Architecte", "TVA Architecture"), ("Permis de construire", "Déposé"), ("Travaux", "Prévus en 2027")]
        _p["gallery"] = [("amo-saint-sulpice-et-cameyrac", "Perspective d'insertion depuis le parking (illustration non contractuelle)"),
                         ("amo-saint-sulpice-et-cameyrac-vue-aerienne", "Vue de dessus : les cinq entrepôts et la toiture photovoltaïque (illustration non contractuelle)")]
        _p["body"] = [
            ("Le projet", "À l'est de Bordeaux, sur la rive droite, Saint-Sulpice-et-Cameyrac accueille au 1, route de Libourne un petit parc mixte : deux cellules commerciales en façade et cinq entrepôts avec mezzanine à l'arrière, soit 787 m² de surface de plancher sur un terrain de 1 920 m². Les commerces font 74 et 116 m², les entrepôts de 112 à 147 m², chacun avec sa porte sectionnelle."),
            ("Notre mission d'AMO", "Real Concept accompagne le maître d'ouvrage en assistance à maîtrise d'ouvrage, aux côtés de l'architecte, TVA Architecture. Le permis de construire est déposé et les travaux sont prévus en 2027."),
            ("Le bâtiment", "Les entrepôts sont regroupés sous une même toiture couverte de panneaux photovoltaïques, avec un bardage métallique gris. Les commerces, plus vitrés, s'ouvrent sur le parking et la route de Libourne. Les places de stationnement sont en pavés engazonnés pour limiter l'imperméabilisation du terrain."),
            ("Pourquoi c'est important", "Après la ZAC des Quais à Floirac, ce dossier étend notre présence sur la rive droite. Les petites cellules d'activité de 100 à 150 m² y sont recherchées par les artisans et les PME, qui trouvent ici un accès rapide à la rocade et à l'A89."),
        ]
IMG_ALT["amo-saint-sulpice-et-cameyrac-plan-de-masse"] = "AMO à Saint-Sulpice-et-Cameyrac : plan de masse des commerces, entrepôts et 18 places de stationnement"
for _p in PROJECTS:
    if _p["slug"] == "amo-saint-sulpice-et-cameyrac":
        _p["gallery"].append(("amo-saint-sulpice-et-cameyrac-plan-de-masse", "Plan de masse : commerces côté route de Libourne, cinq entrepôts et 18 places (TVA Architecture)"))
