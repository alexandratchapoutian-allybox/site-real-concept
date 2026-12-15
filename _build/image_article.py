"""Crée l'image d'un article avec l'API d'images d'OpenAI et l'enregistre en WebP dans img/.

Usage : python3 _build/image_article.py <nom-de-fichier-sans-extension> "<description de l'image>"

La clé OpenAI n'est jamais écrite dans le dépôt. Deux cas :
- l'environnement cloud ajoute lui-même la clé aux appels vers api.openai.com (secret réseau) : rien à faire ;
- sinon la variable d'environnement OPENAI_API_KEY est lue.
Sortie : img/<nom>.webp (1 600 px de large maximum, qualité 82). Code de sortie 1 si l'image n'a pas pu être créée :
l'article utilise alors une image existante de img/.
"""
import base64, io, json, os, sys, urllib.request, urllib.error
from PIL import Image

STYLE = ("Photographie d'architecture réaliste, lumière naturelle de fin de journée, ciel dégagé, Gironde (sud-ouest de la France). "
         "Immobilier d'entreprise : bâtiments d'activité, bureaux, entrepôts ou chantiers propres et modernes. "
         "Aucun texte, aucun logo, aucune enseigne lisible, aucune personne reconnaissable. Cadrage horizontal.")


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    name, subject = sys.argv[1], sys.argv[2]
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    out = os.path.join(root, "img", name + ".webp")
    payload = {"model": os.environ.get("OPENAI_IMAGE_MODEL", "gpt-image-2"), "prompt": subject + "\n\n" + STYLE,
               "size": "1536x1024", "quality": "medium", "n": 1}
    req = urllib.request.Request("https://api.openai.com/v1/images/generations", data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json"})
    key = os.environ.get("OPENAI_API_KEY")
    if key:
        req.add_header("Authorization", "Bearer " + key)
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            data = json.load(r)
    except urllib.error.HTTPError as e:
        print("Image non créée : OpenAI a répondu %s %s" % (e.code, e.read()[:300].decode("utf-8", "replace")))
        sys.exit(1)
    except Exception as e:  # réseau coupé, hôte non autorisé…
        print("Image non créée : %s" % e)
        sys.exit(1)
    im = Image.open(io.BytesIO(base64.b64decode(data["data"][0]["b64_json"]))).convert("RGB")
    im.thumbnail((1600, 1600))
    im.save(out, "WEBP", quality=82)
    print("Image créée : img/%s.webp (%dx%d)" % (name, im.width, im.height))


if __name__ == "__main__":
    main()
