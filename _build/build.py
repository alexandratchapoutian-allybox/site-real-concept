#!/usr/bin/env python3
"""Générateur du site Real Concept.

Lancer depuis le dossier du site :  python3 _build/build.py
Contenus : _build/content.py  ·  accueil animé : _build/home-source.html (maquette 4)
Structure : grille « Les 22 étapes » (accueil, une page par métier, une page par commune,
une page par réalisation, à propos, contact, FAQ, NAP, maillage, JSON-LD, sitemap, llms.txt).
"""
import html, json, os, re, sys, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import content as C  # noqa: E402
import articles as A  # noqa: E402

S = C.SITE
BASE = S["url"].rstrip("/")
TODAY = datetime.date.today().isoformat()
PREVIEW = "--prod" not in sys.argv   # bandeau « aperçu » + noindex tant que le site n'est pas en ligne

PROJ = {p["slug"]: p for p in C.PROJECTS}
SERV = {s["slug"]: s for s in C.SERVICES}
SERV_BY_KEY = {s["key"]: s for s in C.SERVICES}
CITY = {c["slug"]: c for c in C.CITIES}
CITY_BY_VILLE = {c["slug"].replace("immobilier-entreprise-", ""): c for c in C.CITIES}
IMG_MAP = json.load(open(os.path.join(HERE, "img-map.json")))

def e(t):
    t = re.sub(r" ([:;?!»])", "\u00a0\\1", t)   # espace insécable avant : ; ? ! (typographie française)
    return html.escape(t, quote=True)

def para(t):
    t = t.strip()
    return t if t.startswith("<") else "<p>" + e(t) + "</p>"

def img_size(name):
    """Largeur et hauteur d'une image webp/png (pour éviter les décalages au chargement)."""
    path = os.path.join(ROOT, "img", name)
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return (1600, 1000)

def img(name, alt, cls="", lazy=True, ext="webp"):
    alt = getattr(C, "IMG_ALT", {}).get(name, alt)  # texte alternatif SEO de référence
    w, h = img_size(name + "." + ext)
    return ('<img src="img/%s.%s" alt="%s" width="%d" height="%d"%s%s>'
            % (name, ext, e(alt), w, h, ' class="%s"' % cls if cls else "", ' loading="lazy" decoding="async"' if lazy else ""))

def metier_link(key):
    s = SERV_BY_KEY.get(key)
    return s and '<a href="%s.html">%s</a>' % (s["slug"], e(s["nom"]))

def city_of(p):
    return CITY_BY_VILLE.get(p["ville"])

# ------------------------------------------------------------------ CSS
def build_css():
    src = open(os.path.join(HERE, "home-source.html"), encoding="utf-8").read()
    css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
    css += r"""
/* ---------- Site : pages intérieures (générées par _build/build.py) ---------- */
nav.main a[aria-current="page"]{color:var(--fg)}
.crumbs{font-size:13.5px;color:var(--muted);padding-top:26px}
.crumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:6px}
.crumbs li+li::before{content:"›";margin-right:6px;opacity:.6}
.crumbs a{text-decoration:none}.crumbs a:hover{color:var(--fg)}
.phero{padding-block:28px clamp(48px,7vw,84px)}
.phero .in{display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr);gap:clamp(28px,5vw,64px);align-items:center}
.phero h1{font-size:clamp(38px,5.4vw,72px);line-height:1;margin-top:16px}
.phero .lead{margin-top:20px}
.phero .row{display:flex;flex-wrap:wrap;gap:12px;margin-top:28px}
.phero figure{margin:0;border-radius:6px;overflow:hidden;aspect-ratio:4/3;background:var(--panel)}
.phero figure img{width:100%;height:100%;object-fit:cover}
.phero figure.wide{aspect-ratio:auto}
.phero figure.wide img{height:auto}
@media (max-width:900px){.phero .in{grid-template-columns:minmax(0,1fr)}}
.body{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(32px,5vw,72px);align-items:start;padding-block:0 clamp(56px,8vw,96px)}
.prose h2{font-size:clamp(26px,2.8vw,36px);line-height:1.1;margin:44px 0 14px}
.prose h2:first-child{margin-top:0}
.prose p,.prose li{color:#d8d6d2;max-width:68ch}
.prose strong{color:var(--fg)}
.prose a{color:var(--accent)}
.prose figure{margin:36px 0;border-radius:6px;overflow:hidden}
.prose figure img{width:100%;height:auto}
.prose figcaption{font-size:13px;color:var(--muted);padding-top:8px}
.side{position:sticky;top:92px;display:grid;gap:16px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:6px;padding:22px}
.card h2,.card h3{font-size:19px;margin-bottom:10px}
.card p{margin:6px 0 0;color:var(--muted);font-size:15px}
.card .tel{font:700 19px var(--f-display);color:var(--fg);text-decoration:none;display:block;margin-top:6px}
.card .btn{margin-top:16px;width:100%;justify-content:center}
.card ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.card ul a{text-decoration:none;color:var(--fg)}.card ul a:hover{color:var(--accent)}
.facts{display:grid;grid-template-columns:auto minmax(0,1fr);gap:10px 18px;margin:0}
.facts dt{color:var(--muted);font-size:14px}
.facts dd{margin:0;font-weight:600}
@media (max-width:960px){.body{grid-template-columns:minmax(0,1fr)} .side{position:static}}
.band{background:var(--panel);border-block:1px solid var(--line)}
.band h2{font-size:clamp(28px,3.6vw,44px)}
.refs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:28px}
a.ref{text-decoration:none}
@media (max-width:980px){.refs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:560px){.refs{grid-template-columns:minmax(0,1fr)}}
.faq{max-width:860px;margin-top:28px;border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:20px 40px 20px 0;font:700 19px/1.3 var(--f-display);position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:4px;top:16px;font:400 26px/1 var(--f-text);color:var(--accent)}
.faq details[open] summary::after{content:"–"}
.faq details p{margin:0 0 20px;color:var(--muted);max-width:70ch}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.chips a{text-decoration:none;border:1px solid var(--line);border-radius:2px;padding:10px 16px;font-size:15px}
.chips a:hover{border-color:var(--accent);color:var(--accent)}
.cities{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-top:36px}
.city{display:flex;flex-direction:column;gap:10px;text-decoration:none;min-width:0}
.city .ph{aspect-ratio:4/3;border-radius:4px;overflow:hidden;background:var(--panel-2)}
.city .ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.city:hover .ph img{transform:scale(1.04)}
.city h3{font-size:20px}
.city span{color:var(--muted);font-size:14px}
@media (max-width:1000px){.cities{grid-template-columns:repeat(2,minmax(0,1fr))}}
.cta{display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between}
.cta p{color:var(--muted);margin:10px 0 0;max-width:56ch}
.cta .row{display:flex;flex-wrap:wrap;gap:12px}
/* Contacts (à la place de l'organigramme) */
.gcontacts{display:grid;gap:14px}
.gcard{background:var(--bg);border:1px solid var(--line);border-radius:6px;padding:20px 22px;display:grid;gap:4px}
.gcard h3{font-size:19px}
.gcard .role{color:var(--muted);font-size:14px;margin:0 0 6px}
.gcard a{text-decoration:none}
.gcard a.tel{font:700 20px var(--f-display);color:var(--fg)}
.gcard a.mail{color:var(--accent);font-size:15px;overflow-wrap:anywhere}
.gcard a.li{display:inline-flex;align-items:center;gap:8px;margin-top:8px;font-size:14px;font-weight:600;color:var(--fg);border:1px solid var(--line);border-radius:2px;padding:7px 12px;justify-self:start}
.gcard a.li:hover{border-color:var(--accent);color:var(--accent)}
.gcard address{font-style:normal;color:var(--muted)}
/* Pied de page NAP */
footer.site{border-top:1px solid var(--line);padding-block:56px 32px;color:var(--muted);font-size:14.5px}
footer.site .cols{display:grid;grid-template-columns:minmax(0,1.4fr) repeat(3,minmax(0,1fr));gap:32px}
footer.site h2{font:700 13px/1 var(--f-text);letter-spacing:.14em;text-transform:uppercase;color:var(--fg);margin-bottom:14px}
footer.site ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}
footer.site a{text-decoration:none}footer.site a:hover{color:var(--fg)}
footer.site address{font-style:normal;line-height:1.6}
footer.site .logo{height:20px;width:auto;margin-bottom:18px}
footer.site .legal{border-top:1px solid var(--line);margin-top:40px;padding-top:20px;display:flex;flex-wrap:wrap;gap:8px 24px;font-size:13px}
@media (max-width:900px){footer.site .cols{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:520px){footer.site .cols{grid-template-columns:minmax(0,1fr)}}
.h1-kw{display:block;font:600 12px/1.3 var(--f-text);letter-spacing:.16em;text-transform:uppercase;color:var(--accent);margin-bottom:14px}
.form{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;margin-top:30px}
.form label{display:grid;gap:6px;font-size:13.5px;color:var(--muted)}
.form .full{grid-column:1/-1}
.form input,.form select,.form textarea{font:500 16px var(--f-text);background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:4px;padding:12px;width:100%}
.form textarea{min-height:140px;resize:vertical}
@media (max-width:600px){.form{grid-template-columns:minmax(0,1fr)}}
/* Photos de référence (retours de Frédéric, 15/12) */
.gallery{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:28px}
.gallery figure{margin:0;display:flex;flex-direction:column;gap:8px}
.gallery a{text-decoration:none}
.gallery .ph{aspect-ratio:4/3;border-radius:6px;overflow:hidden;background:var(--panel-2)}
.gallery .ph img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.gallery .ph img[src*="plan"]{object-fit:contain;background:#fff}
.gallery a:hover .ph img{transform:scale(1.04)}
.gallery figcaption{font-size:14px;color:var(--muted)}
.gallery.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.side:has(.office-ph){position:static}
.dev-h{font-size:clamp(20px,1.8vw,26px);margin:36px 0 0}
.dev-trio{margin-top:18px}
.dev-trio .ref .ph img{width:100%;aspect-ratio:4/3;height:auto;object-fit:cover}
.office-ph{margin:0}
.office-ph img{width:100%;aspect-ratio:4/3;height:auto;object-fit:cover;border-radius:6px;display:block}
.office-ph figcaption{font-size:13px;color:var(--muted);margin-top:6px}
@media (max-width:760px){.gallery,.gallery.two{grid-template-columns:minmax(0,1fr)}}
.metier-card .mph{margin:-26px -22px 6px;aspect-ratio:16/10;overflow:hidden;border-radius:6px 6px 0 0;background:var(--panel-2)}
.metier-card .mph{position:relative}
.metier-card .mph img{width:100%;height:100%;object-fit:cover;filter:grayscale(1) contrast(1.1);transition:filter .4s}
.metier-card .mph::after{content:"";position:absolute;inset:0;background:var(--accent);mix-blend-mode:multiply;opacity:.85;transition:opacity .4s;pointer-events:none}
.metier-card:hover .mph img{filter:none}
.metier-card:hover .mph::after{opacity:0}
.figures .note-new{grid-column:1/-1}
/* Actualités : titres et images à la bonne taille (retour d'Alex, 15/12) */
.ref.art h2,.ref.art h3{font-size:clamp(20px,1.7vw,24px);line-height:1.2}
.ref.art .ph{aspect-ratio:16/10}
.ref.art .ph img{width:100%;height:100%;object-fit:cover}
.art-hero h1{font-size:clamp(30px,3.4vw,46px);line-height:1.08}
.art-hero figure{aspect-ratio:16/10}
.wizard .free{display:grid;gap:8px;font-size:14px;color:var(--muted);margin-top:14px}
.wizard .free input{font:500 17px var(--f-text);background:var(--bg);color:var(--fg);border:1px solid var(--line);border-radius:4px;padding:14px;width:100%}
.wizard .free input:focus{outline:2px solid var(--accent);outline-offset:1px}
.highlights{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:22px}
.highlights a{display:block;text-decoration:none;border:1px solid var(--line);border-radius:6px;padding:16px 18px;background:var(--panel)}
.highlights a:hover{border-color:var(--accent)}
.highlights b{display:block;font:700 18px/1.2 var(--f-display);color:var(--fg)}
.highlights span{display:block;color:var(--muted);font-size:14.5px;margin-top:6px}
.highlights i{display:inline-block;font-style:normal;font-weight:700;color:#141a1c;background:var(--accent);font-size:15px;letter-spacing:.08em;text-transform:uppercase;padding:6px 12px;border-radius:4px;margin-bottom:12px}
.highlights b{font-size:22px}
@media (max-width:900px){.highlights{grid-template-columns:minmax(0,1fr)}}
"""
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    open(os.path.join(ROOT, "assets", "site.css"), "w", encoding="utf-8").write(css)

# ------------------------------------------------------------------ gabarit commun
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@500;700;800&family=Instrument+Serif:ital@0;1&family=Inter+Tight:wght@400;500;600&display=swap">')

NAV = [("index.html#metiers", "Métiers", None), ("immobilier-entreprise-nouvelle-aquitaine.html", "Communes", "communes"),
       ("realisations.html", "Réalisations", "realisations"), ("actualites.html", "Actualités", "actualites"), ("real-concept.html", "Le groupe", "groupe"),
       ("contact.html", "Contact", "contact")]

def org_ld():
    return {
        "@context": "https://schema.org", "@type": ["Organization", "RealEstateAgent"], "@id": BASE + "/#org",
        "name": S["name"], "legalName": S["legal"], "url": BASE + "/", "logo": BASE + "/img/real-concept-logo.png",
        "image": BASE + "/img/batiment-activite-le-haillan-5-chemins.webp",
        "description": "Promotion immobilière d'entreprise, investissement, AMO et gestion de bâtiments d'activité, de bureaux et de laboratoires à Bordeaux et en Nouvelle-Aquitaine.",
        "telephone": S["contacts"][0]["tel_i"], "email": S["contacts"][0]["mail"],
        "address": {"@type": "PostalAddress", "streetAddress": S["bureau_l2"] + ", Le Cockpit, bureau 215",
                    "postalCode": S["bureau_cp"], "addressLocality": S["bureau_ville"], "addressRegion": "Nouvelle-Aquitaine", "addressCountry": "FR"},
        "openingHours": "Mo-Fr 09:00-18:00",
        "areaServed": [{"@type": "City", "name": c["ville"]} for c in C.CITIES] + [{"@type": "AdministrativeArea", "name": "Nouvelle-Aquitaine"}],
        "founder": [{"@type": "Person", "name": p["nom"], "jobTitle": "Cogérant", "sameAs": [p["linkedin"]]} for p in S["contacts"]],
        "identifier": S["siret"],
    }

def crumbs_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + "/" + (u if u != "index.html" else "")}
                                for i, (n, u) in enumerate(items)]}

def faq_ld(faq):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

def ld_tags(objs):
    return "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(o, ensure_ascii=False) for o in objs)

def head(title, meta, path, og_img, lds=()):
    canon = BASE + "/" + ("" if path == "index.html" else path)
    robots = '<meta name="robots" content="noindex">\n' if PREVIEW else ""
    if PREVIEW and path == "index.html":
        robots += '<meta name="claude:search" content="Aperçu multi-pages du site d\'une société d\'immobilier d\'entreprise en Nouvelle-Aquitaine : accueil animé au défilement, pages par métier, par commune et par réalisation. Thème sombre anthracite et corail. Site vitrine B2B, promoteur, AMO.">\n'
    return f"""<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(meta)}">
<link rel="canonical" href="{canon}">
{robots}<meta property="og:type" content="website">
<meta property="og:site_name" content="Real Concept">
<meta property="og:locale" content="fr_FR">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(meta)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/img/{og_img}">
<meta name="theme-color" content="#121a1c">
<link rel="icon" href="img/real-concept-logo.png">
{FONTS}
<link rel="stylesheet" href="assets/site.css">
{ld_tags(lds)}
</head>
<body>
"""

def proto():
    if not PREVIEW:
        return ""
    return '<div class="proto">Aperçu du site Real Concept · textes et chiffres repris du dossier de références, à valider avant mise en ligne</div>\n'

def header(cur=None):
    links = "\n".join('      <a href="%s"%s>%s</a>' % (u, ' aria-current="page"' if k and k == cur else "", n) for u, n, k in NAV[:-1])
    return f"""<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html" aria-label="Real Concept, accueil"><img src="img/real-concept-logo.png" alt="Real Concept, immobilier d'entreprise à Bordeaux" width="600" height="98"></a>
    <nav class="main" aria-label="Navigation principale">
{links}
    </nav>
    <a class="btn btn-accent" href="contact.html">Parler de votre projet</a>
  </div>
</header>
"""

def footer():
    c1, c2 = S["contacts"]
    met = "".join('<li><a href="%s.html">%s</a></li>' % (s["slug"], e(s["h1"])) for s in C.SERVICES)
    vil = "".join('<li><a href="%s.html">Immobilier d\'entreprise %s</a></li>' % (c["slug"], e(c["dans"])) for c in C.CITIES)
    return f"""<footer class="site">
  <div class="wrap">
    <div class="cols">
      <div>
        <img class="logo" src="img/real-concept-logo.png" alt="Real Concept" width="600" height="98" loading="lazy">
        <address>
          <strong style="color:var(--fg)">{e(S['legal'])}</strong><br>
          {e(S['bureau_l1'])}<br>{e(S['bureau_l2'])}<br>{S['bureau_cp']} {e(S['bureau_ville'])}<br>
          <a href="tel:{c1['tel_i']}">{c1['tel']}</a> · {e(c1['nom'])}<br>
          <a href="tel:{c2['tel_i']}">{c2['tel']}</a> · {e(c2['nom'])}<br>
          {e(S['horaires'])}
        </address>
      </div>
      <div><h2>Nos métiers</h2><ul>{met}</ul></div>
      <div><h2>Nos communes</h2><ul>{vil}<li><a href="immobilier-entreprise-nouvelle-aquitaine.html">Toute la Nouvelle-Aquitaine</a></li></ul></div>
      <div><h2>Real Concept</h2><ul>
        <li><a href="realisations.html">Réalisations</a></li>
        <li><a href="actualites.html">Actualités</a></li>
        <li><a href="real-concept.html">Le groupe</a></li>
        <li><a href="contact.html">Contact</a></li>
        <li><a href="index.html#faq">Questions fréquentes</a></li>
      </ul></div>
    </div>
    <div class="legal">
      <span>{e(S['legal'])} au capital de {S['capital']} · {S['rcs']}</span>
      <a href="mentions-legales.html">Mentions légales</a>
      <a href="confidentialite.html">Confidentialité</a>
    </div>
  </div>
</footer>
"""

def breadcrumbs(items):
    lis = []
    for i, (n, u) in enumerate(items):
        if i == len(items) - 1:
            lis.append('<li aria-current="page">%s</li>' % e(n))
        else:
            lis.append('<li><a href="%s">%s</a></li>' % (u, e(n)))
    return '<nav class="crumbs wrap" aria-label="Fil d\'Ariane"><ol>%s</ol></nav>' % "".join(lis)

def faq_block(faq, title="Questions fréquentes", sid="faq"):
    items = "".join('<details><summary>%s</summary><p>%s</p></details>' % (e(q), e(a)) for q, a in faq)
    return f"""<section id="{sid}"><div class="wrap">
  <p class="eyebrow">FAQ</p><h2>{title}</h2><span class="rule"></span>
  <div class="faq">{items}</div>
</div></section>"""

def contact_card(title="Parlons de votre projet"):
    rows = "".join('<p style="margin-top:14px;color:var(--fg);font-weight:600">%s</p><a class="tel num" href="tel:%s">%s</a>' % (e(c["nom"]), c["tel_i"], c["tel"]) for c in S["contacts"])
    return f"""<div class="card"><h2>{title}</h2><p>Un échange direct avec un associé.</p>{rows}<a class="btn btn-accent" href="contact.html">Écrire à Real Concept</a></div>"""

def ref_card(p, h="h3"):
    c = city_of(p)
    where = c["ville"] if c else p["ville"].title()
    badge = '<span class="badge">En développement</span>' if p.get("dev") else ""
    return (f'<a class="ref" href="{p["slug"]}.html" data-f="{" ".join(p["metiers"])}"><div class="ph">{img(p["img"], p["nom"] + ", " + where)}{badge}</div>'
            f'<span class="where">{e(where)}</span><{h}>{e(p["nom"])}</{h}><span class="line">{e(p["kind"])}</span></a>')

def cta_band(text="Un terrain, un bâtiment, un projet ? Olivier Agnola et Frédéric Demarest vous répondent directement."):
    c1, c2 = S["contacts"]
    return f"""<section class="band"><div class="wrap cta">
  <div><h2>Parlons de votre <em>projet</em>.</h2><p>{e(text)}</p></div>
  <div class="row"><a class="btn btn-accent" href="contact.html">Parler de votre projet</a><a class="btn btn-ghost" href="tel:{c1['tel_i']}">{c1['tel']}</a></div>
</div></section>"""

def link_users(html):
    """Lien vers le site de chaque entreprise utilisatrice, sur sa 1re mention dans le texte courant."""
    links = getattr(C, "USER_LINKS", {})
    if not links:
        return html
    done = set()
    parts = re.split(r"(<[^>]+>)", html)
    skip = 0
    SKIP = ("a", "h1", "h2", "h3", "script", "style", "title", "button", "label", "option", "figcaption", "nav")
    for i, part in enumerate(parts):
        if part.startswith("<"):
            m = re.match(r"<(/?)([a-zA-Z0-9]+)", part)
            if m and m.group(2).lower() in SKIP and not part.endswith("/>"):
                skip += -1 if m.group(1) else 1
                skip = max(skip, 0)
            continue
        if skip:
            continue
        in_dd = bool(re.match(r"<dd\b", parts[i - 1] if i else ""))
        for name, url in links.items():
            if name in done and not in_dd:
                continue
            k = part.find(name)
            if k >= 0:
                part = part[:k] + '<a href="%s" target="_blank" rel="noopener">%s</a>' % (url, name) + part[k + len(name):]
                done.add(name)
        parts[i] = part
    return "".join(parts)

def page(path, title, meta, og_img, cur, crumbs, main, lds=(), extra_js=""):
    title = getattr(C, "TITLE_FIX", {}).get(path, title)
    meta = getattr(C, "META_FIX", {}).get(path, meta)
    lds = [crumbs_ld(crumbs)] + list(lds) if crumbs else list(lds)
    out = head(title, meta, path, og_img, lds) + proto() + header(cur)
    out += '<main id="top">\n' + (breadcrumbs(crumbs) if crumbs else "") + link_users(main) + "\n</main>\n" + footer() + extra_js + "</body>\n</html>\n"
    open(os.path.join(ROOT, path), "w", encoding="utf-8").write(out)
    PAGES.append(path)

PAGES = []
HOME = [("Accueil", "index.html")]

# ------------------------------------------------------------------ pages métiers
def build_services():
    for s in C.SERVICES:
        path = s["slug"] + ".html"
        secs = s["sections"]
        prose = []
        for i, (h2, *ps) in enumerate(secs):
            prose.append("<h2>%s</h2>%s" % (e(h2), "".join(para(x) for x in ps)))
            if i == 1:
                prose.append("<figure>%s<figcaption>%s</figcaption></figure>" % (
                    img(s["img2"], s["nom"] + " à Bordeaux : " + s["img2"].replace("-", " ")), e(s["nom"]) + " · Real Concept, Nouvelle-Aquitaine"))
        prose.append('<p><a href="realisations.html">Voir toutes nos réalisations</a> · <a href="index.html">Retour à l\'accueil</a></p>')
        others = "".join('<li><a href="%s.html">%s %s</a></li>' % (o["slug"], o["n"], e(o["nom"])) for o in C.SERVICES if o is not s)
        refs = "".join(ref_card(PROJ[r]) for r in s["refs"])
        gallery = ""
        if s.get("gallery"):
            figs = "".join('<a href="%s.html"><figure><div class="ph">%s</div><figcaption>%s</figcaption></figure></a>' % (slug, img(im, cap), e(cap)) for im, cap, slug in s["gallery"])
            gallery = ('<section style="padding-block:0 clamp(48px,7vw,80px)"><div class="wrap"><p class="eyebrow">Photos de référence</p>'
                       '<h2>%s : nos opérations <em>en images</em>.</h2><span class="rule"></span><div class="gallery">%s</div></div></section>\n' % (e(s["nom"]), figs))
        cities = sorted({city_of(PROJ[r])["slug"] for r in s["refs"] if city_of(PROJ[r])} | {"immobilier-entreprise-bordeaux", "immobilier-entreprise-merignac"})
        chips = "".join('<a href="%s.html">%s %s</a>' % (c, e(s["nom"]), e(CITY[c]["dans"])) for c in cities)
        main = f"""
<section class="phero"><div class="wrap in">
  <div><p class="eyebrow">Métier {s['n']} · {e(s['nom'])}</p><h1>{e(s['h1'])}</h1><p class="lead">{e(s['lead'])}</p>
  <p class="row"><a class="btn btn-accent" href="contact.html">Parler de votre projet</a><a class="btn btn-ghost" href="#references">Nos références</a></p></div>
  <figure>{img(s['img'], s['h1'] + ' : ' + PROJ.get(s['img'], {}).get('nom', 'Real Concept'), lazy=False)}</figure>
</div></section>
{gallery}<div class="wrap body">
  <article class="prose">{''.join(prose)}</article>
  <aside class="side">{contact_card()}<div class="card"><h2>Nos autres métiers</h2><ul>{others}</ul></div></aside>
</div>
<section id="references" class="band"><div class="wrap">
  <p class="eyebrow">Références</p><h2>{e(s['nom'])} : nos <em>opérations</em>.</h2><span class="rule"></span>
  <div class="refs">{refs}</div>
  <p class="chips">{chips}</p>
</div></section>
{faq_block(s['faq'])}
{cta_band()}"""
        svc = {"@context": "https://schema.org", "@type": "Service", "name": s["h1"], "serviceType": s["nom"],
               "description": s["meta"], "provider": {"@id": BASE + "/#org"}, "url": BASE + "/" + path,
               "areaServed": [{"@type": "City", "name": "Bordeaux"}, {"@type": "AdministrativeArea", "name": "Nouvelle-Aquitaine"}]}
        page(path, s["title"], s["meta"], s["img"] + ".webp", None,
             HOME + [("Métiers", "index.html#metiers"), (s["nom"], path)], main, [org_ld(), svc, faq_ld(s["faq"])])

# ------------------------------------------------------------------ pages communes
def build_cities():
    for c in C.CITIES:
        path = c["slug"] + ".html"
        prose = []
        for i, (h2, *ps) in enumerate(c["sections"]):
            prose.append("<h2>%s</h2>%s" % (e(h2), "".join(para(x) for x in ps)))
        # Nos 4 métiers dans la commune : liens vers les pages métiers (maillage)
        lis = "".join('<li><a href="%s.html"><strong>%s</strong></a> %s : %s</li>' % (
            s["slug"], e(s["nom"]), e(c["dans"]), e(s["lead"][0].lower() + s["lead"][1:])) for s in C.SERVICES)
        prose.append("<h2>Nos quatre métiers %s</h2><ul>%s</ul>" % (e(c["dans"]), lis))
        prose.append('<p><a href="realisations.html">Toutes nos réalisations en Nouvelle-Aquitaine</a> · <a href="contact.html">Nous contacter</a> · <a href="index.html">Accueil</a></p>')
        refs = "".join(ref_card(PROJ[r]) for r in c["projects"])
        near = "".join('<a href="%s.html">Immobilier d\'entreprise %s</a>' % (n, e(CITY[n]["dans"])) for n in c["near"])
        facts = "".join("<dt>%s</dt><dd>%s</dd>" % x for x in [("Commune", e(c["ville"])), ("Code postal", c["cp"]), ("Département", c.get("dept", "Gironde (33)")),
                                                                ("Nos bureaux", "Mérignac, Bordeaux Technowest")])
        _hp = [x for x in C.PROJECTS if x["img"] == c["img"]]
        hero_alt = "Immobilier d'entreprise %s : %s" % (c["dans"], _hp[0]["nom"] if _hp else "bureaux de Real Concept")
        wide = "wide" if c["img"] == "amo-margaux-chateau-giscours" else ""
        main = f"""
<section class="phero"><div class="wrap in">
  <div><p class="eyebrow">{e(c['ville'])} · {c['cp']}</p><h1>{e(c['h1'])}</h1><p class="lead">{e(c['lead'])}</p>
  <p class="row"><a class="btn btn-accent" href="contact.html">Parler de votre projet</a><a class="btn btn-ghost" href="#references">Nos opérations</a></p></div>
  <figure class="{wide}">{img(c['img'], hero_alt, lazy=False)}</figure>
</div></section>
<div class="wrap body">
  <article class="prose">{''.join(prose)}</article>
  <aside class="side"><div class="card"><h2>En bref</h2><dl class="facts">{facts}</dl></div>{contact_card()}</aside>
</div>
<section id="references" class="band"><div class="wrap">
  <p class="eyebrow">Références</p><h2>Nos opérations <em>{e(c['dans'])}</em>.</h2><span class="rule"></span>
  <div class="refs">{refs}</div>
  <p class="eyebrow" style="margin-top:44px">Autres communes</p><p class="chips">{near}<a href="immobilier-entreprise-nouvelle-aquitaine.html">Toutes les communes</a></p>
</div></section>
{faq_block(c['faq'])}
{cta_band()}"""
        place = {"@context": "https://schema.org", "@type": "Service", "name": c["h1"], "description": c["meta"],
                 "provider": {"@id": BASE + "/#org"}, "url": BASE + "/" + path,
                 "areaServed": {"@type": "City", "name": c["ville"], "address": {"@type": "PostalAddress", "postalCode": c["cp"], "addressLocality": c["ville"], "addressCountry": "FR"}}}
        page(path, c["title"], c["meta"], c["img"] + ".webp", "communes",
             HOME + [("Communes", "immobilier-entreprise-nouvelle-aquitaine.html"), (c["ville"], path)], main, [org_ld(), place, faq_ld(c["faq"])])

def cities_grid(h="h3"):
    return "".join('<a class="city" href="%s.html"><div class="ph">%s</div><%s>%s</%s><span>%s · %s</span></a>' % (
        c["slug"], img(c["img"], "Immobilier d'entreprise " + c["dans"]), h, e(c["ville"]), h, c["cp"],
        e(", ".join(PROJ[p]["nom"] for p in c["projects"]))) for c in C.CITIES)

def build_hub():
    path = "immobilier-entreprise-nouvelle-aquitaine.html"
    title = "Immobilier d'entreprise en Nouvelle-Aquitaine : nos communes | Real Concept"
    meta = "Bâtiments d'activité, bureaux et laboratoires à Bordeaux, Mérignac, Le Haillan, Pessac, Canéjan, Cestas, Saint-Jean-d'Illac, Floirac, Saint-Sulpice-et-Cameyrac, Margaux et Pau : Real Concept en Nouvelle-Aquitaine."
    main = f"""
<section class="phero" style="padding-bottom:24px"><div class="wrap">
  <p class="eyebrow">Nos communes</p><h1>Immobilier d'entreprise en <em>Nouvelle-Aquitaine</em></h1>
  <p class="lead">Promotion, investissement, AMO et gestion : nous intervenons dans toute la métropole bordelaise et en Nouvelle-Aquitaine. Une page par commune présente nos opérations et ce que nous pouvons faire pour votre entreprise.</p>
</div></section>
<section style="padding-top:0"><div class="wrap"><div class="cities">{cities_grid("h2")}</div>
<p class="lead" style="margin-top:40px">Votre commune n'est pas dans la liste ? Nous intervenons partout en Nouvelle-Aquitaine. <a href="contact.html" style="color:var(--accent)">Parlons de votre projet</a>.</p></div></section>
{cta_band()}"""
    page(path, title, meta, "batiment-activite-le-haillan-5-chemins.webp", "communes", HOME + [("Communes", path)], main, [org_ld()])

# ------------------------------------------------------------------ réalisations
FILTERS = [("", "Toutes"), ("amo", "AMO"), ("promo", "Promotion & CPI"), ("invest", "Investissement & Property"), ("dev", "En développement")]

def build_projects():
    for p in C.PROJECTS:
        path = p["slug"] + ".html"
        c = city_of(p)
        prose = "".join("<h2>%s</h2>%s" % (e(h2), "".join(para(x) for x in ps)) for h2, *ps in p["body"])
        mets = [m for m in p["metiers"] if m in SERV_BY_KEY]
        prose += "<h2>Nos métiers sur cette opération</h2><p>%s</p>" % " · ".join(metier_link(m) for m in mets)
        prose += '<p><a href="realisations.html">Toutes nos réalisations</a>%s · <a href="index.html">Accueil</a></p>' % (
            ' · <a href="%s.html">Immobilier d\'entreprise %s</a>' % (c["slug"], e(c["dans"])) if c else "")
        facts = "".join("<dt>%s</dt><dd>%s</dd>" % (e(k), e(v)) for k, v in p["facts"])
        if p.get("gallery"):
            prose += '<h2>En images</h2><div class="gallery%s">%s</div>' % (" two" if len(p["gallery"]) == 2 else "",
                "".join('<figure><div class="ph">%s</div><figcaption>%s</figcaption></figure>' % (img(im, cap), e(cap)) for im, cap in p["gallery"]))
        others = [o for o in C.PROJECTS if o is not p and set(o["metiers"]) & set(mets)][:3]
        wide = "wide" if p["img"] == "amo-margaux-chateau-giscours" else ""
        where = c["ville"] if c else p["ville"]
        main = f"""
<section class="phero"><div class="wrap in">
  <div><p class="eyebrow">{e(where)} · {'En développement' if p.get('dev') else 'Réalisation'}</p><h1>{e(p['h1'])}</h1><p class="lead">{e(p['kind'])}.</p>
  <p class="row"><a class="btn btn-accent" href="contact.html">Un projet similaire ?</a><a class="btn btn-ghost" href="realisations.html">Toutes les réalisations</a></p></div>
  <figure class="{wide}">{img(p['img'], p['nom'] + ', ' + p['kind'].split(':')[0].lower() + ' ' + (c['dans'] if c else ''), lazy=False)}</figure>
</div></section>
<div class="wrap body">
  <article class="prose">{prose}</article>
  <aside class="side"><div class="card"><h2>L'opération</h2><dl class="facts">{facts}</dl></div>{contact_card("Un projet similaire ?")}</aside>
</div>
<section class="band"><div class="wrap">
  <p class="eyebrow">Autres réalisations</p><h2>Dans le même <em>esprit</em>.</h2><span class="rule"></span>
  <div class="refs">{''.join(ref_card(o) for o in others)}</div>
</div></section>
{cta_band()}"""
        ld = {"@context": "https://schema.org", "@type": "Place", "name": p["nom"], "description": p["meta"], "url": BASE + "/" + path,
              "image": BASE + "/img/" + p["img"] + ".webp",
              "address": {"@type": "PostalAddress", "addressLocality": where, "addressRegion": "Nouvelle-Aquitaine", "addressCountry": "FR"}}
        page(path, p["title"], p["meta"], p["img"] + ".webp", "realisations",
             HOME + [("Réalisations", "realisations.html"), (p["nom"], path)], main, [org_ld(), ld])

    path = "realisations.html"
    btns = "".join('<button type="button" data-f="%s" aria-pressed="%s">%s</button>' % (k, "true" if not k else "false", e(n)) for k, n in FILTERS)
    main = f"""
<section class="phero" style="padding-bottom:0"><div class="wrap">
  <p class="eyebrow">Réalisations</p><h1>Nos réalisations en immobilier d'entreprise <em>en Nouvelle-Aquitaine</em></h1>
  <p class="lead">Bureaux, locaux d'activité, laboratoires, coliving et sites patrimoniaux : une fiche par opération, de Pessac à Margaux et Pau.</p>
</div></section>
<section style="padding-top:36px"><div class="wrap">
  <div class="filters" role="group" aria-label="Filtrer les réalisations">{btns}</div>
  <div class="refs" id="refs">{''.join(ref_card(p, "h2") for p in C.PROJECTS)}</div>
</div></section>
{cta_band()}"""
    js = """<script>
document.querySelectorAll('.filters button').forEach(function(b){b.addEventListener('click',function(){
  document.querySelectorAll('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});
  var f=b.dataset.f; document.querySelectorAll('#refs .ref').forEach(function(r){r.hidden=!!f&&r.dataset.f.split(' ').indexOf(f)<0});
})});
</script>
"""
    title = "Réalisations : bureaux, locaux d'activité et laboratoires en Nouvelle-Aquitaine | Real Concept"
    meta = "Nos réalisations à Bordeaux et en Nouvelle-Aquitaine : Cœur Bersol, FineHeart, The Babel Community, Upsilon, Pau-Pyrénées, Cestas, Saint-Jean-d'Illac, ZAC des Quais, Distri Cash, Canéjan, Les 5 Chemins, Château Giscours."
    page(path, title, meta, "amo-pessac-coeur-bersol.webp", "realisations", HOME + [("Réalisations", path)], main, [org_ld()], js)

# ------------------------------------------------------------------ à propos, contact, légal
LI_SVG = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M4.98 3.5a2.5 2.5 0 1 1 0 5 2.5 2.5 0 0 1 0-5zM3 9h4v12H3zM9 9h3.8v1.7h.05c.53-1 1.83-2.05 3.77-2.05C20.6 8.65 21 11.2 21 14.5V21h-4v-5.8c0-1.4-.03-3.2-1.95-3.2-1.95 0-2.25 1.5-2.25 3.1V21H9z"/></svg>'

def people_cards(bg="var(--bg)"):
    out = []
    for c in S["contacts"]:
        out.append(f'<div class="gcard" style="background:{bg}"><h3>{e(c["nom"])}</h3><p class="role">{e(c["role"])}</p>'
                   f'<a class="tel num" href="tel:{c["tel_i"]}">{c["tel"]}</a><a class="mail" href="mailto:{c["mail"]}">{c["mail"]}</a>'
                   f'<a class="li" href="{c["linkedin"]}" target="_blank" rel="noopener">{LI_SVG}LinkedIn</a></div>')
    out.append(f'<div class="gcard" style="background:{bg}"><h3>Nos bureaux</h3><address>{e(S["bureau_l1"])}<br>{e(S["bureau_l2"])}<br>{S["bureau_cp"]} {e(S["bureau_ville"])}</address></div>')
    return '<div class="gcontacts">' + "".join(out) + "</div>"

def build_about():
    path = "real-concept.html"
    title = "Real Concept, promoteur et AMO en immobilier d'entreprise à Bordeaux"
    meta = "Real Concept, fondée par Olivier Agnola et Frédéric Demarest : promotion, investissement, AMO et gestion d'immobilier d'entreprise à Bordeaux et en Gironde depuis Mérignac."
    people = "".join(f'<div class="person">{img(c["img"], c["nom"] + ", " + c["role"].lower() + " de Real Concept")}<h3>{e(c["nom"])}</h3><p>{e(c["role"])}</p></div>' for c in S["contacts"])
    mets = "".join(f'<a class="metier-card" href="{s["slug"]}.html"><span class="n">{s["n"]}</span><h3>{e(s["nom"])}</h3><p>{e(s["lead"])}</p><span class="more">Découvrir →</span></a>' for s in C.SERVICES)
    main = f"""
<section class="phero"><div class="wrap in">
  <div><p class="eyebrow">Le groupe</p><h1>Real Concept, l'immobilier d'entreprise <em>à Bordeaux</em></h1>
  <p class="lead">Real Concept acquiert, construit, aménage, investit et gère des bâtiments pour les entreprises en Nouvelle-Aquitaine. Deux associés pilotent directement chaque opération, avec une équipe adaptée à chaque projet.</p>
  <p class="row"><a class="btn btn-accent" href="contact.html">Parler de votre projet</a><a class="btn btn-ghost" href="realisations.html">Nos réalisations</a></p></div>
  <figure>{img("bureaux-real-concept-merignac-technowest", "Bureaux de Real Concept au Cockpit, Bordeaux Technowest, Mérignac", lazy=False)}</figure>
</div></section>
<div class="wrap body">
  <article class="prose">
    <h2>Qui sommes-nous ?</h2>
    <p>Real Concept est une société d'immobilier d'entreprise installée à Mérignac, au Cockpit, dans la technopole Bordeaux Technowest. Elle réunit deux associés et cogérants, Olivier Agnola et Frédéric Demarest, qui ont mis en commun leur expérience de la promotion, de l'investissement et de la conduite d'opérations.</p>
    <p>Nous travaillons pour des entreprises qui ont besoin de locaux adaptés à leur activité : ateliers, bâtiments d'activité, bureaux, laboratoires et salles blanches. Nous intervenons aussi pour des investisseurs et pour des propriétaires de sites à transformer.</p>
    <h2>Nos chiffres</h2>
    <p>Nous totalisons <strong>73 500 m²</strong> de bureaux, d'ateliers, de hangars et de laboratoires développés ou en développement, et <strong>77,6 M€</strong> de travaux sur nos sept opérations livrées, à Pessac, Bordeaux, Floirac, Martignas-sur-Jalle et Canéjan. Plusieurs projets sont en développement : Les 5 Chemins au Haillan, le site de Marticot à Cestas, les bâtiments aéronautiques de Pau-Pyrénées, Saint-Sulpice-et-Cameyrac et le Château Giscours à Margaux.</p>
    <h2>Notre zone d'intervention</h2>
    <p>Bordeaux, sa métropole et toute la Nouvelle-Aquitaine : <a href="immobilier-entreprise-merignac.html">Mérignac</a>, <a href="immobilier-entreprise-le-haillan.html">Le Haillan</a>, <a href="immobilier-entreprise-saint-jean-d-illac.html">Saint-Jean-d'Illac</a>, <a href="immobilier-entreprise-pessac.html">Pessac</a>, <a href="immobilier-entreprise-canejan.html">Canéjan</a>, <a href="immobilier-entreprise-cestas.html">Cestas</a>, <a href="immobilier-entreprise-floirac.html">Floirac</a>, <a href="immobilier-entreprise-saint-sulpice-et-cameyrac.html">Saint-Sulpice-et-Cameyrac</a>, <a href="immobilier-entreprise-martignas-sur-jalle.html">Martignas-sur-Jalle</a>, <a href="immobilier-entreprise-bordeaux.html">Bordeaux</a>, jusqu'à <a href="immobilier-entreprise-margaux.html">Margaux</a>, dans le Médoc, et <a href="immobilier-entreprise-pau.html">Pau</a>, dans les Pyrénées-Atlantiques.</p>
    <h2>Une équipe adaptée à chaque opération</h2>
    <p>À chaque projet, nous réunissons les compétences dont il a besoin : architectes (TVA Architecture, Hobo Architecture, Nadau Architecture, Archi Concept, Atelier FGA, Daniel Roméo), compétences techniques, investisseurs, banques et exploitants. Vous gardez un interlocuteur direct, un associé, du premier rendez-vous à la remise des clés.</p>
    <div class="people" style="margin-top:36px">{people}</div>
  </article>
  <aside class="side"><div class="card"><h2>Nous contacter</h2>{people_cards("var(--panel)")}</div></aside>
</div>
<section id="metiers" class="band"><div class="wrap">
  <p class="eyebrow">Nos métiers</p><h2>Quatre métiers, <em>une seule équipe</em>.</h2><span class="rule"></span>
  <div class="metiers">{mets}</div>
</div></section>
{cta_band()}"""
    about = {"@context": "https://schema.org", "@type": "AboutPage", "name": title, "url": BASE + "/" + path, "about": {"@id": BASE + "/#org"}}
    page(path, title, meta, "bureaux-real-concept-merignac-technowest.webp", "groupe", HOME + [("Le groupe", path)], main, [org_ld(), about])

def build_contact():
    path = "contact.html"
    title = "Contact : Real Concept, immobilier d'entreprise à Mérignac et Bordeaux"
    meta = "Contactez Real Concept : Olivier Agnola 06 76 78 22 88, Frédéric Demarest 06 18 78 81 24. Bureaux au Cockpit, 58 avenue Marcel Dassault, 33700 Mérignac."
    besoins = "".join("<option>%s</option>" % x for x in ["Louer un local", "Acheter un bâtiment", "Faire construire", "Être accompagné (AMO)", "Investir", "Confier la gestion d'un bâtiment", "Autre"])
    communes = "".join('<option value="%s">' % e(c["ville"]) for c in C.CITIES)
    main = f"""
<section class="phero" style="padding-bottom:24px"><div class="wrap">
  <p class="eyebrow">Contact</p><h1>Parlons de votre <em>projet immobilier</em></h1>
  <p class="lead">Un terrain à trouver, un bâtiment à construire ou à louer, une mission d'AMO, un investissement : écrivez-nous ou appelez directement un associé.</p>
</div></section>
<div class="wrap body">
  <div>
    <form class="form" id="cform" onsubmit="event.preventDefault();document.getElementById('sent').hidden=false;">
      <label>Nom<input name="nom" autocomplete="name" required></label>
      <label>Société<input name="societe" autocomplete="organization"></label>
      <label>Téléphone<input name="tel" type="tel" autocomplete="tel"></label>
      <label>E-mail<input name="mail" type="email" autocomplete="email" required></label>
      <label>Votre besoin<select name="besoin">{besoins}</select></label>
      <label>Commune du projet<input name="commune" list="communes-rc" autocomplete="address-level2" placeholder="Ex. : Cestas, Libourne, Pau…"><datalist id="communes-rc">{communes}</datalist></label>
      <label class="full">Votre projet<textarea name="message" placeholder="Surface, type de local, délai…"></textarea></label>
      <p class="full"><button class="btn btn-accent" type="submit">Envoyer</button></p>
      <p class="full" id="sent" hidden style="color:var(--fg)">Merci. Sur le site en ligne, votre demande partira directement à Olivier et Frédéric. Dans cet aperçu, rien n'est envoyé.</p>
    </form>
  </div>
  <aside class="side"><div class="card"><h2>Coordonnées</h2>{people_cards("var(--panel)")}<p style="margin-top:14px">{e(S['horaires'])}</p></div>
    <figure class="office-ph">{img("bureaux-real-concept-merignac-technowest", "Bureaux de Real Concept au Cockpit, Bordeaux Technowest, Mérignac")}<figcaption>Nos bureaux au Cockpit, Bordeaux Technowest</figcaption></figure></aside>
</div>"""
    cp = {"@context": "https://schema.org", "@type": "ContactPage", "name": title, "url": BASE + "/" + path, "about": {"@id": BASE + "/#org"}}
    page(path, title, meta, "bureaux-real-concept-merignac-technowest.webp", "contact", HOME + [("Contact", path)], main, [org_ld(), cp])

def build_legal():
    path = "mentions-legales.html"
    main = f"""
<section class="phero" style="padding-bottom:0"><div class="wrap"><h1>Mentions légales</h1></div></section>
<div class="wrap body"><article class="prose">
<h2>Éditeur du site</h2>
<p>{e(S['legal'])}, société à responsabilité limitée au capital de {S['capital']}, immatriculée au {S['rcs']}, SIRET {S['siret']}.<br>
Siège social : {e(S['siege'])}.<br>Bureaux : {e(S['bureau_l1'])}, {e(S['bureau_l2'])}, {S['bureau_cp']} {e(S['bureau_ville'])}.<br>
Téléphone : {S['contacts'][0]['tel']} · E-mail : <a href="mailto:{S['contacts'][0]['mail']}">{S['contacts'][0]['mail']}</a></p>
<p>Directeurs de la publication : Olivier Agnola et Frédéric Demarest, cogérants.</p>
<h2>Hébergement</h2>
<p>[À compléter : nom, adresse et téléphone de l'hébergeur, par exemple Netlify, Inc., 512 2nd Street, Suite 200, San Francisco, CA 94107, États-Unis.]</p>
<h2>Propriété intellectuelle</h2>
<p>Les textes, photographies, perspectives et logos de ce site appartiennent à Real Concept ou à leurs auteurs (architectes, photographes). Toute reproduction sans autorisation est interdite.</p>
<h2>Crédits</h2>
<p>Perspectives : TVA Architecture, Hobo Architecture, Nadau Architecture, Archi Concept, Daniel Roméo. [À compléter : photographes.]</p>
</article><aside class="side">{contact_card()}</aside></div>"""
    page(path, "Mentions légales | Real Concept", "Mentions légales du site de Real Concept, SARL au capital de 300 000 €, RCS Bordeaux 841 368 327.",
         "batiment-activite-le-haillan-5-chemins.webp", None, HOME + [("Mentions légales", path)], main)

    path = "confidentialite.html"
    main = f"""
<section class="phero" style="padding-bottom:0"><div class="wrap"><h1>Politique de confidentialité</h1></div></section>
<div class="wrap body"><article class="prose">
<h2>Données collectées</h2>
<p>Le formulaire de contact recueille votre nom, votre société, votre téléphone, votre e-mail et la description de votre projet. Ces données servent uniquement à vous répondre.</p>
<h2>Responsable du traitement</h2>
<p>{e(S['legal'])}, {e(S['bureau_l2'])}, {S['bureau_cp']} {e(S['bureau_ville'])}.</p>
<h2>Durée de conservation</h2>
<p>Vos données sont conservées trois ans après le dernier échange, puis supprimées.</p>
<h2>Vos droits</h2>
<p>Vous pouvez accéder à vos données, les rectifier ou demander leur suppression en écrivant à <a href="mailto:{S['contacts'][0]['mail']}">{S['contacts'][0]['mail']}</a>. Vous pouvez aussi saisir la CNIL.</p>
<h2>Cookies</h2>
<p>Ce site ne dépose pas de cookie publicitaire. [À compléter si une mesure d'audience est ajoutée.]</p>
</article><aside class="side">{contact_card()}</aside></div>"""
    page(path, "Politique de confidentialité | Real Concept", "Comment Real Concept traite les données envoyées par le formulaire de contact.",
         "batiment-activite-le-haillan-5-chemins.webp", None, HOME + [("Confidentialité", path)], main)

    main = """
<section class="phero"><div class="wrap"><p class="eyebrow">Erreur 404</p><h1>Cette page <em>n'existe pas</em>.</h1>
<p class="lead">Elle a peut-être été déplacée. Voici les pages les plus consultées.</p>
<p class="chips"><a href="index.html">Accueil</a><a href="amo-bordeaux.html">AMO à Bordeaux</a><a href="promotion-immobiliere-entreprise-bordeaux.html">Promotion immobilière</a><a href="immobilier-entreprise-nouvelle-aquitaine.html">Nos communes</a><a href="realisations.html">Réalisations</a><a href="contact.html">Contact</a></p></div></section>"""
    page("404.html", "Page introuvable | Real Concept", "Cette page n'existe pas.", "batiment-activite-le-haillan-5-chemins.webp", None, None, main)
    PAGES.remove("404.html")

# ------------------------------------------------------------------ actualités (articles Markdown)
ARTS = []

def art_card(a, h="h3"):
    w, hh = img_size(a["img"])
    return (f'<a class="ref art" href="{a["slug"]}.html"><div class="ph"><img src="img/{a["img"]}" alt="{e(a["alt"])}" width="{w}" height="{hh}" loading="lazy" decoding="async"></div>'
            f'<span class="where">{a["date_txt"]}</span><{h}>{e(a["titre"])}</{h}><span class="line">{e(a["carte"])}</span></a>')

def build_articles():
    known = [p["slug"] for p in C.PROJECTS] + [s["slug"] for s in C.SERVICES] + [c["slug"] for c in C.CITIES] + \
            ["index", "contact", "realisations", "real-concept", "immobilier-entreprise-nouvelle-aquitaine", "actualites", "mentions-legales", "confidentialite"]
    ARTS[:] = A.load(known)
    for a in ARTS:
        path = a["slug"] + ".html"
        body = re.sub(r"\{\{u:([a-z0-9-]+)(#[^}]*)?\}\}", lambda m: ("index" if m.group(1) == "index" else m.group(1)) + ".html" + (m.group(2) or ""), a["html"])
        w, hh = img_size(a["img"])
        enbref = f'<div class="card" style="margin-bottom:36px"><h2>En bref</h2><p style="color:var(--fg)">{e(a["enbref"])}</p></div>' if a["enbref"] else ""
        others = "".join(f'<li><a href="{o["slug"]}.html">{e(o["titre"])}</a></li>' for o in ARTS if o is not a)
        faq = faq_block([(html.unescape(q), x) for q, x in a["faq"]]) if a["faq"] else ""
        main = f"""
<section class="phero art-hero"><div class="wrap in">
  <div><p class="eyebrow">Actualités · <time datetime="{a['date']}">{a['date_txt']}</time></p><h1>{e(a['titre'])}</h1><p class="lead">{e(a['chapo'])}</p>
  <p class="row"><a class="btn btn-accent" href="contact.html">Parler de votre projet</a><a class="btn btn-ghost" href="actualites.html">Toutes les actualités</a></p></div>
  <figure><img src="img/{a['img']}" alt="{e(a['alt'])}" width="{w}" height="{hh}"></figure>
</div></section>
<div class="wrap body">
  <article class="prose">{enbref}{body}
  <p><a href="actualites.html">Toutes les actualités</a> · <a href="realisations.html">Nos réalisations</a> · <a href="index.html">Accueil</a></p></article>
  <aside class="side">{contact_card()}{'<div class="card"><h2>À lire aussi</h2><ul>' + others + '</ul></div>' if others else ''}</aside>
</div>
{faq}
{cta_band()}"""
        ld = {"@context": "https://schema.org", "@type": "BlogPosting", "headline": a["titre"], "description": a["desc"],
              "datePublished": a["date"], "dateModified": a["date"], "image": BASE + "/img/" + a["img"], "url": BASE + "/" + path,
              "inLanguage": "fr-FR", "author": {"@id": BASE + "/#org"}, "publisher": {"@id": BASE + "/#org"}}
        lds = [org_ld(), ld] + ([faq_ld([(html.unescape(q), x) for q, x in a["faq"]])] if a["faq"] else [])
        page(path, a["title"], a["desc"], a["img"], "actualites", HOME + [("Actualités", "actualites.html"), (a["titre"], path)], main, lds)

    path = "actualites.html"
    cards = "".join(art_card(a, "h2") for a in ARTS) or '<p class="empty">Les premiers articles arrivent bientôt.</p>'
    main = f"""
<section class="phero art-hero" style="padding-bottom:0"><div class="wrap">
  <p class="eyebrow">Actualités</p><h1>Actualités et conseils en immobilier d'entreprise <em>à Bordeaux</em></h1>
  <p class="lead">Construire, louer, investir, s'implanter en Nouvelle-Aquitaine : nos conseils et les nouvelles de nos opérations.</p>
</div></section>
<section style="padding-top:36px"><div class="wrap"><div class="refs">{cards}</div></div></section>
{cta_band()}"""
    blog = {"@context": "https://schema.org", "@type": "Blog", "name": "Actualités Real Concept", "url": BASE + "/" + path, "publisher": {"@id": BASE + "/#org"},
            "blogPost": [{"@type": "BlogPosting", "headline": a["titre"], "url": BASE + "/" + a["slug"] + ".html", "datePublished": a["date"]} for a in ARTS]}
    page(path, "Actualités et conseils en immobilier d'entreprise à Bordeaux | Real Concept",
         "Conseils et actualités de Real Concept : faire construire, louer, investir et s'implanter en Nouvelle-Aquitaine, AMO, promotion immobilière d'entreprise.",
         "batiment-activite-le-haillan-5-chemins.webp", "actualites", HOME + [("Actualités", path)], main, [org_ld(), blog])


# ------------------------------------------------------------------ accueil : retours de Frédéric (15/12/2026)
def home_fred(body, scripts):
    lk = lambda slug, n: '<a href="%s.html">%s</a>' % (slug, n)
    # chiffres : m² « développés ou en développement », Nouvelle-Aquitaine, Cestas / Pau / Saint-Jean-d'Illac
    body = sub(body, '<div role="listitem"><b class="num">51 300 m²</b><span>de bureaux, ateliers et laboratoires</span></div>',
               '<div role="listitem"><b class="num">73 500 m²</b><span>développés ou en développement : bureaux, ateliers, hangars et laboratoires</span></div>')
    villes = ", ".join(lk("immobilier-entreprise-" + k, n) for k, n in [("bordeaux", "Bordeaux"), ("merignac", "Mérignac"), ("le-haillan", "Le Haillan"),
             ("saint-jean-d-illac", "Saint-Jean-d'Illac"), ("pessac", "Pessac"), ("canejan", "Canéjan"), ("cestas", "Cestas"), ("floirac", "Floirac"), ("pau", "Pau")])
    body = sub(body, '<div role="listitem"><b>Gironde</b><span>Pessac, Bordeaux, Mérignac, Le Haillan, Canéjan, Floirac</span></div>',
               '<div role="listitem"><b>Nouvelle-Aquitaine</b><span>%s</span></div>' % villes)
    body = sub(body, '<p class="note">Totaux calculés à partir des 7 opérations livrées du dossier de références (octobre 2026). À valider avec Olivier et Frédéric.</p>',
               '<div class="highlights">'
               '<a href="batiment-activite-cestas-marticot.html"><i>Promotion</i><b>Cestas</b><span>Bâtiment d\'activité et bureaux de 1 308 m², ZI de Marticot</span></a>'
               '<a href="amo-pau-batiments-aeronautiques.html"><i>AMO</i><b>Pau-Pyrénées</b><span>Quatre bâtiments aéronautiques, 15 905 m², dont le démantèlement d\'avions</span></a>'
               '<a href="investissement-saint-jean-d-illac-daher-aerix.html"><i>Investissement et property</i><b>Saint-Jean-d\'Illac</b><span>DAHER en investissement, Aerix Systems en investissement et property</span></a>'
               '</div>\n    <p class="note">Travaux : sept opérations livrées. Surfaces : opérations livrées et en développement (Le Haillan, Cestas, Pau-Pyrénées).</p>')
    # cartes métiers : une photo de référence
    for slug, im, alt in [("amo-bordeaux", "amo-bordeaux-upsilon-livraison", "Upsilon à Bordeaux, AMO"),
                          ("promotion-immobiliere-entreprise-bordeaux", "promotion-immobiliere-pessac-fineheart-facade", "FineHeart à Pessac, promotion"),
                          ("investissement-immobilier-entreprise-bordeaux", "investissement-bureaux-laboratoires-canejan", "Bureaux et laboratoires à Canéjan"),
                          ("gestion-immobiliere-entreprise-bordeaux", "amo-pessac-coeur-bersol", "Cœur Bersol à Pessac, investissement et property")]:
        body = sub(body, '<a class="metier-card" href="%s.html">\n' % slug,
                   '<a class="metier-card" href="%s.html">\n          <div class="mph">%s</div>\n' % (slug, img(im, alt)))
    # Trouver un local : toutes les communes
    opts = "".join("\n              <option>%s</option>" % e(c["ville"]) for c in C.CITIES)
    body = sub(body, """<option value="">Toutes les communes</option>
              <option>Le Haillan</option>
              <option>Canéjan</option>""", '<option value="">Toutes les communes</option>' + opts)
    scripts = sub(scripts, "  var lots=[\n",
                  "  var lots=[\n    {nom:'Bâtiment d\\'activité et bureaux',commune:'Cestas',img:'img/batiment-activite-a-louer-cestas-marticot.webp',types:['activite','bureaux'],offre:['location'],meta:'1 308 m² · ZI de Marticot · terrain de 4 223 m², 30 places · rocade à 1 km',tags:['Activité','Bureaux','Location']},\n")
    # Parler de votre projet : la commune se saisit librement
    body = re.sub(r'<fieldset data-q="3" hidden>.*?</fieldset>',
                  """<fieldset data-q="3" hidden>
            <legend>Où se situe votre projet ?</legend>
            <label class="free">Votre commune<input type="text" name="commune" id="q3-commune" list="wiz-communes" autocomplete="address-level2" placeholder="Ex. : Cestas, Libourne, Pau…"></label>
            <datalist id="wiz-communes">%s</datalist>
          </fieldset>""" % "".join('<option value="%s">' % e(c["ville"]) for c in C.CITIES), body, count=1, flags=re.S)
    # Réalisations : nouvelles opérations
    scripts = sub(scripts, "  var refs=[\n",
                  "  var refs=[\n"
                  "    {id:'pau',f:['amo','dev'],badge:'En développement',where:'Pau-Pyrénées',nom:'Bâtiments aéronautiques',line:'Quatre bâtiments connectés au taxiway, dont une aire de démantèlement d\\'avions',img:'img/amo-batiments-aeronautiques-pau-pyrenees.webp',k:[['15 905 m²','bâtis'],['4','bâtiments']],d:{'Mission':'AMO','Architecte':'Atelier FGA','Ingénierie':'Artelia'}},\n"
                  "    {id:'cestas',f:['promo'],where:'Cestas',nom:'Marticot',line:'Bâtiment d\\'activité et bureaux rénové, à louer',img:'img/batiment-activite-a-louer-cestas-marticot.webp',k:[['1 308 m²','bâtiment'],['4 223 m²','terrain']],d:{'Rôle':'Promoteur','Offre':'À louer','Stationnement':'30 places'}},\n"
                  "    {id:'illac',f:['invest'],where:'Saint-Jean-d\\'Illac',nom:'DAHER et Aerix Systems',line:'Investissement et property pour l\\'industrie aéronautique',img:'img/investissement-immobilier-saint-jean-d-illac.webp',k:[],d:{'DAHER':'Investissement','Aerix Systems':'Investissement et property'}},\n"
                  "    {id:'sulpice',f:['amo','dev'],badge:'En développement',where:'Saint-Sulpice-et-Cameyrac',nom:'Rive droite',line:'Mission d\\'AMO, permis de construire déposé, travaux en 2027',img:'img/amo-saint-sulpice-et-cameyrac.webp',k:[],d:{'Mission':'AMO','Permis':'Déposé','Travaux':'2027'}},\n")
    # Projets en développement : en tête de la grille, et en trio au-dessus des réalisations
    m = re.search(r"(  var refs=\[\n)(.*?)(\n  \];)", scripts, re.S)
    if m:
        rows = m.group(2).split("\n")
        order = {k: i for i, k in enumerate(C.DEV_FIRST)}
        def rk(row):
            rid = re.search(r"id:'([^']+)'", row)
            slug = REF_ID.get(rid.group(1)) if rid else None
            return order.get(slug, len(order))
        rows.sort(key=rk)
        scripts = scripts[:m.start(2)] + "\n".join(rows) + scripts[m.end(2):]
    trio_ids = [k for k, v in REF_ID.items() if v in C.HOME_DEV_TRIO]
    scripts = sub(scripts, "return !f||r.f.indexOf(f)>-1",
                  "return f?r.f.indexOf(f)>-1:%s.indexOf(r.id)<0" % json.dumps(trio_ids).replace('"', "'"))
    trio = "".join(ref_card(next(p for p in C.PROJECTS if p["slug"] == s)) for s in C.HOME_DEV_TRIO)
    body = sub(body, """      <h2>Des bâtiments au service de <em>l'activité</em>.</h2>
      <span class="rule"></span>
""", """      <h2>Des bâtiments au service de <em>l'activité</em>.</h2>
      <span class="rule"></span>
      <h3 class="dev-h">En développement</h3>
      <div class="refs dev-trio">%s</div>
      <h3 class="dev-h">Toutes nos réalisations</h3>
""" % trio)
    scripts = scripts.replace("img:'img/fineheart.webp'", "img:'img/promotion-immobiliere-pessac-fineheart-facade.webp'")
    scripts = scripts.replace("img:'img/upsilon.webp'", "img:'img/amo-bordeaux-upsilon-livraison.webp'")
    return body, scripts

# ------------------------------------------------------------------ accueil (maquette 4 + structure SEO)
REF_ID = {"cestas": "batiment-activite-cestas-marticot", "pau": "amo-pau-batiments-aeronautiques", "illac": "investissement-saint-jean-d-illac-daher-aerix",
          "sulpice": "amo-saint-sulpice-et-cameyrac", "haillan": "batiment-activite-le-haillan-5-chemins", "bersol": "amo-pessac-coeur-bersol", "fineheart": "promotion-immobiliere-pessac-fineheart",
          "districash": "renovation-batiment-activite-martignas-distri-cash", "floirac": "amo-floirac-zac-des-quais", "upsilon": "amo-bordeaux-upsilon-bureaux-logements",
          "canejan": "bureaux-laboratoires-canejan", "giscours": "amo-margaux-chateau-giscours", "babel": "coliving-bordeaux-the-babel-community"}

def sub(src, old, new, count=1):
    if old not in src:
        raise SystemExit("Accueil : motif introuvable → " + old[:80])
    return src.replace(old, new, count)

def build_home():
    src = open(os.path.join(HERE, "home-source.html"), encoding="utf-8").read()
    body = src[src.index('<main id="top">'):src.index("<footer>")]
    scripts = src[src.index("</footer>") + len("</footer>"):]

    # images : noms SEO
    for old, new in IMG_MAP.items():
        body = body.replace("img/%s.webp" % old, "img/%s.webp" % new)
        scripts = scripts.replace("img/%s.webp" % old, "img/%s.webp" % new)
    body = body.replace("img/logo.png", "img/real-concept-logo.png")

    # H1 : mot-clé + ville (grille, étape 5), même rendu visuel
    body = sub(body, """<p class="eyebrow">Real Concept · Bordeaux Métropole et Gironde</p>
        <h1>L'immobilier au service de <em>votre entreprise</em>.</h1>""",
               """<h1><span class="h1-kw">Immobilier d'entreprise à Bordeaux et en Nouvelle-Aquitaine</span>L'immobilier au service de <em>votre entreprise</em>.</h1>""")
    body = body.replace('alt="REAL CONCEPT" width="1094"', 'alt="Real Concept, promoteur immobilier d\'entreprise à Bordeaux" width="1094"')
    # 4 bandes → pages métiers
    for lab, key in [("Promotion", "promo"), ("Investissement", "invest"), ("AMO", "amo"), ("Property", "property")]:
        body = re.sub(r'<a href="[^"]*"( style="[^"]*"><i>\d\d</i>%s</a>)' % lab, r'<a href="%s.html"\1' % SERV_BY_KEY[key]["slug"], body)
    # cartes métiers
    for old_href, key in [('href="amo.html">\n          <span class="n">01', "amo"), ('href="#metiers">\n          <span class="n">02', "promo"),
                          ('href="#metiers">\n          <span class="n">03', "invest"), ('href="#metiers">\n          <span class="n">04', "property")]:
        body = sub(body, old_href, old_href.replace(old_href.split('"')[1], SERV_BY_KEY[key]["slug"] + ".html"))
    body = body.replace('<span class="more">Page à venir</span>', '<span class="more">Découvrir →</span>')
    body = body.replace("<h3>AMO</h3>", "<h3>AMO</h3>").replace('<p class="eyebrow">Nos métiers</p>', '<p class="eyebrow">Nos métiers à Bordeaux et en Nouvelle-Aquitaine</p>')
    body = sub(body, "Une fiche par site, une page par commune : comme sur le site HA Invest, chaque bien est trouvable sur Google et par les assistants IA.",
               "Bâtiments d'activité, bureaux et laboratoires à louer ou à acheter autour de Bordeaux. Choisissez une commune, un type de local, une offre.")
    body = sub(body, '<div class="results" id="results" aria-live="polite"></div>',
               '<div class="results" id="results" aria-live="polite"></div>\n      <p class="chips" style="grid-column:1/-1;margin-top:0">' +
               "".join('<a href="%s.html">%s</a>' % (c["slug"], e(c["ville"])) for c in C.CITIES) + '<a href="immobilier-entreprise-nouvelle-aquitaine.html">Toutes les communes →</a></p>')
    # réalisations : lien vers la fiche
    body = sub(body, '<div class="grid" id="grid"></div>',
               '<div class="grid" id="grid"></div>\n      <p style="margin-top:32px"><a class="btn btn-ghost" href="realisations.html">Toutes les réalisations →</a></p>')
    body = sub(body, '<dl id="dlg-dl"></dl>', '<dl id="dlg-dl"></dl>\n        <p><a class="btn btn-accent" id="dlg-a" href="realisations.html">Voir la fiche complète</a></p>')
    scripts = sub(scripts, "if(dlg.showModal) dlg.showModal();",
                  "document.getElementById('dlg-a').href=(%s)[r.id]+'.html';\n    if(dlg.showModal) dlg.showModal();" % json.dumps(REF_ID))
    for k, slug in REF_ID.items():
        scripts = scripts.replace("{id:'%s'," % k, "{id:'%s',href:'%s.html'," % (k, slug))
    # groupe : contacts à la place de l'organigramme (demande d'Alex du 09/12)
    org = re.search(r'<svg class="org".*?</svg>\s*<p class="note">.*?</p>', body, re.S).group(0)
    body = body.replace(org, people_cards())
    body = body.replace('<p class="eyebrow">Le groupe</p>', '<p class="eyebrow">Le groupe</p>', 1)
    body = sub(body, '</div>\n      </div>\n      <div>\n        <div class="gcontacts">',
               '</div>\n        <p style="margin-top:22px"><a class="btn btn-ghost" href="real-concept.html">Découvrir Real Concept →</a></p>\n      </div>\n      <div>\n        <div class="gcontacts">')
    body = body.replace("Dans cette maquette, rien n'est envoyé.", "Dans cet aperçu, rien n'est envoyé.")


    body, scripts = home_fred(body, scripts)
    # communes + FAQ avant le contact (grille : pages par ville, FAQ en bas d'accueil)
    news = (f"""<section id="actualites"><div class="wrap">
      <p class="eyebrow">Actualités</p>
      <h2>Nos <em>conseils</em> pour votre projet.</h2>
      <span class="rule"></span>
      <div class="refs">{"".join(art_card(a) for a in ARTS[:3])}</div>
      <p style="margin-top:32px"><a class="btn btn-ghost" href="actualites.html">Toutes les actualités →</a></p>
    </div></section>""" if ARTS else "")
    communes = f"""<section id="communes" style="background:var(--panel)">
    <div class="wrap">
      <p class="eyebrow">Nos communes</p>
      <h2>Immobilier d'entreprise <em>autour de Bordeaux</em>.</h2>
      <span class="rule"></span>
      <div class="cities">{cities_grid()}</div>
    </div>
  </section>

  {news}
  {faq_block(C.HOME_FAQ, "Questions fréquentes sur l'immobilier d'entreprise")}

  <!-- Contact -->"""
    body = sub(body, "<!-- Contact -->", communes)
    body = sub(body, '<section id="contact">', '<section id="contact" style="background:var(--panel)">')

    title = "Immobilier d'entreprise à Bordeaux, promotion et AMO | Real Concept"
    meta = ("Immobilier d'entreprise à Bordeaux : Real Concept, promoteur, investisseur, AMO et gestionnaire de bâtiments d'activité, bureaux et laboratoires.")
    web = {"@context": "https://schema.org", "@type": "WebSite", "name": "Real Concept", "url": BASE + "/", "inLanguage": "fr-FR", "publisher": {"@id": BASE + "/#org"}}
    out = head(title, meta, "index.html", "batiment-activite-le-haillan-5-chemins.webp", [org_ld(), web, faq_ld(C.HOME_FAQ)])
    def set_alt(m):  # textes alternatifs SEO de référence sur les images de l'accueil
        tag = m.group(0)
        name = re.search(r'src="(?:img|loops)/([^"]+?)(?:-fixe)?\.webp"', tag)
        alt = C.IMG_ALT.get(name.group(1)) if name else None
        if name and name.group(1) == "bande-1":
            alt = C.IMG_ALT["terrain-le-haillan-avant-travaux"]
        if not alt or 'id="dlg-img"' in tag:
            return tag
        return re.sub(r'alt="[^"]*"', 'alt="%s"' % e(alt), tag) if 'alt="' in tag else tag.replace("<img ", '<img alt="%s" ' % e(alt), 1)
    body = re.sub(r"<img\b[^>]*>", set_alt, body)
    out += proto() + header() + body + footer() + scripts.lstrip()
    out = out.replace('<header class="top">', '<header class="top">', 1)
    open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
    PAGES.insert(0, "index.html")

# ------------------------------------------------------------------ fichiers SEO / GEO
def build_seo():
    def page_imgs(p):  # images de la page, pour le sitemap des images (Google Images)
        try:
            h = open(os.path.join(ROOT, p), encoding="utf-8").read()
        except OSError:
            return ""
        seen = []
        for src in re.findall(r'<img[^>]+src="img/([^"]+)\.webp"', h):
            if src not in seen:
                seen.append(src)
        return "".join("<image:image><image:loc>%s/img/%s.webp</image:loc></image:image>" % (BASE, n) for n in seen)
    urls = "".join("<url><loc>%s/%s</loc><lastmod>%s</lastmod>%s</url>\n" % (BASE, "" if p == "index.html" else p, TODAY, page_imgs(p)) for p in PAGES)
    open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + urls + "</urlset>\n")
    open(os.path.join(ROOT, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\n# Robots des assistants IA bienvenus\nUser-agent: GPTBot\nAllow: /\nUser-agent: OAI-SearchBot\nAllow: /\n"
        "User-agent: ClaudeBot\nAllow: /\nUser-agent: PerplexityBot\nAllow: /\nUser-agent: Google-Extended\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE)
    c1, c2 = S["contacts"]
    L = ["# Real Concept", "",
         "> Real Concept est une société d'immobilier d'entreprise basée à Mérignac (Gironde). Elle acquiert, construit et aménage des bâtiments d'activité, "
         "des bureaux et des laboratoires, à la vente ou à la location clés en main, assure des missions d'AMO, investit et gère des bâtiments à Bordeaux et en Nouvelle-Aquitaine.", "",
         "- Dirigeants : %s et %s, associés et cogérants" % (c1["nom"], c2["nom"]),
         "- Adresse : %s, %s, %s %s" % (S["bureau_l1"], S["bureau_l2"], S["bureau_cp"], S["bureau_ville"]),
         "- Téléphone : %s (%s), %s (%s)" % (c1["tel"], c1["nom"], c2["tel"], c2["nom"]),
         "- %s, %s" % (S["legal"], S["rcs"]), "", "## Métiers"]
    L += ["- [%s](%s/%s.html) : %s" % (s["h1"], BASE, s["slug"], s["meta"]) for s in C.SERVICES]
    L += ["", "## Communes"] + ["- [%s](%s/%s.html) : %s" % (c["h1"], BASE, c["slug"], c["meta"]) for c in C.CITIES]
    L += ["", "## Réalisations"] + ["- [%s](%s/%s.html) : %s" % (p["nom"], BASE, p["slug"], p["meta"]) for p in C.PROJECTS]
    L += ["", "## Actualités"] + ["- [%s](%s/%s.html) : %s" % (a["titre"], BASE, a["slug"], a["desc"]) for a in ARTS]
    L += ["", "## Questions fréquentes"] + ["- %s %s" % (q, a) for q, a in C.HOME_FAQ]
    L += ["", "## Autres pages", "- [Le groupe](%s/real-concept.html)" % BASE, "- [Contact](%s/contact.html)" % BASE, ""]
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write("\n".join(L))

if __name__ == "__main__":
    build_css()
    build_services(); build_cities(); build_hub(); build_projects(); build_about(); build_contact(); build_legal(); build_articles()
    build_home()
    build_seo()
    print("%d pages générées (+ 404, sitemap.xml, robots.txt, llms.txt)" % len(PAGES))
