"""Articles de conseils écrits en Markdown dans le dossier `articles/` à la racine du site.

Un article = un fichier `articles/<adresse-de-la-page>.md` (+ son image de couverture, déposée
dans le même dossier ou dans assets/img/). Le nom du fichier donne l'adresse de la page.

Format :
    ---
    titre: Local d'activité ou entrepôt : que choisir pour votre PME ?
    titre_google: Local d'activité ou entrepôt à Bordeaux | Real Concept
    description: Phrase de 150 caractères environ pour Google.
    chapo: Une ou deux phrases sous le titre.
    en_bref: La réponse directe, en 2 ou 3 phrases (reprise par Google et les IA).
    carte: Une phrase courte pour la carte de la page Actualités.
    date: 2026-11-05
    image: local-activite-ou-entrepot-bordeaux.png
    image_alt: Description de l'image avec le mot-clé et la ville
    ---
    Texte en Markdown : ## sous-titre, ### sous-sous-titre, **gras**, *italique*,
    listes « - » ou « 1. », liens [texte](https://...) ou vers une page du site [texte](contact).

    ## Questions fréquentes
    ### La question ?
    La réponse.

Un article mal rempli n'empêche jamais le site de se construire : il est ignoré ou complété
par défaut, et un avertissement s'affiche dans le journal du build.
"""
import html, os, re, shutil

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
DIR = os.path.join(ROOT, "articles")
IMG_DIR = os.path.join(ROOT, "img")
DEFAULT_IMG = "batiment-activite-le-haillan-5-chemins.webp"
MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
IMG_EXT = (".webp", ".png", ".jpg", ".jpeg")


def warn(msg):
    print("  ⚠ article :", msg)


def _inline(t, slugs, name):
    t = html.escape(t, quote=False)
    def link(m):
        txt, href = m.group(1), m.group(2).strip()
        if re.match(r"https?://|mailto:|tel:", href):
            return f'<a href="{href}" rel="noopener">{txt}</a>'
        s = href.lstrip("/").removesuffix(".html")
        if s.split("#")[0] in slugs:
            return f'<a href="{{{{u:{s}}}}}">{txt}</a>'
        warn(f"{name} : lien vers une page inconnue « {href} », texte gardé sans lien")
        return txt
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?!\w)", r"<em>\1</em>", t)
    return t


def markdown(md, slugs, name):
    """Markdown simple -> HTML (titres, paragraphes, listes, citations)."""
    out, para, lst = [], [], None
    def flush():
        nonlocal para, lst
        if para:
            out.append("<p>" + _inline(" ".join(para), slugs, name) + "</p>")
            para = []
        if lst:
            tag, items = lst
            out.append(f"<{tag}>" + "".join(f"<li>{_inline(i, slugs, name)}</li>" for i in items) + f"</{tag}>")
            lst = None
    for line in md.splitlines():
        s = line.strip()
        if not s:
            flush(); continue
        m = re.match(r"(#{1,4})\s+(.*)", s)
        if m:
            flush()
            lvl = max(2, min(4, len(m.group(1)) if len(m.group(1)) > 1 else 2))
            out.append(f"<h{lvl}>{_inline(m.group(2).strip(), slugs, name)}</h{lvl}>")
            continue
        m = re.match(r"([-*•]|\d+[.)])\s+(.*)", s)
        if m:
            tag = "ol" if m.group(1)[0].isdigit() else "ul"
            if para:
                flush()
            if lst and lst[0] != tag:
                flush()
            if not lst:
                lst = (tag, [])
            lst[1].append(m.group(2))
            continue
        if s.startswith(">"):
            flush(); out.append("<blockquote><p>" + _inline(s.lstrip("> "), slugs, name) + "</p></blockquote>"); continue
        if lst:
            lst[1][-1] += " " + s
        else:
            para.append(s)
    flush()
    return "\n".join(out)


def _front(text):
    meta, body = {}, text
    m = re.match(r"﻿?\s*---\s*\n(.*?)\n---\s*\n?(.*)", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip().strip('"').strip("'").strip()
        body = m.group(2)
    return meta, body


def _strip(t):
    return re.sub(r"<[^>]+>", "", t)


def load(known_slugs):
    """Renvoie la liste des articles (dict) triés du plus récent au plus ancien."""
    if not os.path.isdir(DIR):
        return []
    os.makedirs(IMG_DIR, exist_ok=True)
    for f in os.listdir(DIR):  # images déposées avec l'article : copiées dans assets/img
        if f.lower().endswith(IMG_EXT):
            shutil.copy2(os.path.join(DIR, f), os.path.join(IMG_DIR, f))
    arts = []
    taken = set(known_slugs)
    known_slugs = taken | {f[:-3].lower() for f in os.listdir(DIR) if f.endswith(".md")}
    for f in sorted(os.listdir(DIR)):
        if not f.endswith(".md") or f.lower().startswith(("modele", "lisez", "readme", "_")):
            continue
        slug = re.sub(r"[^a-z0-9-]", "", f[:-3].lower().replace(" ", "-"))
        name = f
        if not slug or slug in taken:
            warn(f"{f} ignoré : adresse vide ou déjà utilisée par une autre page")
            continue
        try:
            meta, body = _front(open(os.path.join(DIR, f), encoding="utf-8").read())
        except Exception as e:
            warn(f"{f} illisible ({e})"); continue
        titre = meta.get("titre")
        if not titre or len(body.strip()) < 200:
            warn(f"{f} ignoré : il manque le titre ou le texte"); continue
        date = meta.get("date", "")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date):
            warn(f"{f} : date absente ou au mauvais format (AAAA-MM-JJ), date du jour utilisée")
            import datetime; date = datetime.date.today().isoformat()
        y, mth, d = date.split("-")
        img = meta.get("image", "")
        if not img or not os.path.exists(os.path.join(IMG_DIR, img)):
            if img:
                warn(f"{f} : image « {img} » introuvable, image par défaut utilisée")
            img = DEFAULT_IMG
        tg = meta.get("titre_google") or (titre if len(titre) <= 47 else titre[:47].rsplit(" ", 1)[0]) + " | Real Concept"
        if len(tg) > 65:
            warn(f"{f} : titre_google de {len(tg)} caractères (60 conseillés)")
        desc = meta.get("description") or meta.get("chapo") or titre
        # FAQ : section « Questions fréquentes » en fin d'article
        faq = []
        parts = re.split(r"\n#{2,3}\s*Questions fréquentes\s*\n", "\n" + body, maxsplit=1, flags=re.I)
        if len(parts) == 2:
            body = parts[0]
            for q in re.split(r"\n#{3,4}\s+", "\n" + parts[1])[1:]:
                q_lines = q.strip().split("\n", 1)
                if len(q_lines) == 2 and q_lines[1].strip():
                    faq.append((html.escape(q_lines[0].strip()), _strip(markdown(q_lines[1], known_slugs, name)).replace("\n", " ")))
        arts.append(dict(slug=slug, titre=titre, title=tg, desc=desc, chapo=meta.get("chapo", ""), enbref=meta.get("en_bref", ""),
                         carte=meta.get("carte") or desc, date=date, date_txt=f"{int(d)} {MOIS[int(mth) - 1]} {y}", img=img,
                         alt=meta.get("image_alt") or titre, html=markdown(body, known_slugs, name), faq=faq))
    arts.sort(key=lambda a: a["date"], reverse=True)
    return arts
