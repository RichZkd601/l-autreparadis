#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch-photos.py — Récupère automatiquement les photos du site existant
de L'Autre Paradis (Wix) et les enregistre dans site/assets/img/.

À LANCER DEPUIS VOTRE MACHINE (réseau non restreint), pas dans l'environnement
distant Claude où l'accès web est bloqué.

Usage :
    python3 fetch-photos.py
    python3 fetch-photos.py --max 60 --min-kb 15

Dépendances : uniquement la bibliothèque standard de Python 3.
Aucune clé, aucun compte requis.
"""
import argparse, os, re, sys, json, urllib.request, urllib.parse, hashlib

BASE = "https://www.lautreparadis.life"
# Pages connues du site Wix à explorer pour y trouver des images.
PAGES = ["/", "/about-1", "/about-3", "/services-8", "/contact"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets", "img", "site")

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/123.0 Safari/537.36")

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read()

def get_text(url):
    try:
        return get(url).decode("utf-8", "ignore")
    except Exception as e:
        print(f"  ! impossible de lire {url} : {e}")
        return ""

def find_image_urls(html):
    """Extrait les URLs d'images, y compris celles des CDN Wix."""
    urls = set()
    # attributs src / data-src / srcset / og:image / style url(...)
    for m in re.findall(r'(?:src|data-src|content)=["\']([^"\']+)["\']', html):
        urls.add(m)
    for m in re.findall(r'srcset=["\']([^"\']+)["\']', html):
        for part in m.split(","):
            urls.add(part.strip().split(" ")[0])
    for m in re.findall(r'url\((["\']?)([^)\'"]+)\1\)', html):
        urls.add(m[1])
    # Filtre : on ne garde que les images
    keep = []
    for u in urls:
        u = u.strip()
        if not u or u.startswith("data:"):
            continue
        low = u.lower()
        if any(low.split("?")[0].endswith(ext) for ext in (".jpg",".jpeg",".png",".webp",".avif")) \
           or "wixstatic.com/media" in low:
            keep.append(u)
    return keep

def upgrade_wix(u):
    """Transforme une URL Wix vignette en URL pleine résolution.
       .../media/abc~mv2.jpg/v1/fill/w_300,h_200,.../abc.jpg  ->  .../media/abc~mv2.jpg
    """
    m = re.match(r"(https?://static\.wixstatic\.com/media/[^/]+)", u)
    if m:
        return m.group(1)
    return u

def normalize(u):
    if u.startswith("//"):
        return "https:" + u
    if u.startswith("/"):
        return BASE + u
    return u

def ext_of(u):
    path = urllib.parse.urlparse(u).path.lower()
    for e in (".jpg",".jpeg",".png",".webp",".avif"):
        if path.endswith(e):
            return e
    return ".jpg"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--max", type=int, default=80, help="nombre max d'images")
    ap.add_argument("--min-kb", type=int, default=8, help="taille mini en Ko (ignore les icônes)")
    args = ap.parse_args()

    os.makedirs(OUT, exist_ok=True)
    seen, saved = set(), []
    manifest = []

    print(f"Exploration de {BASE} …")
    candidates = []
    for page in PAGES:
        html = get_text(BASE + page)
        if not html:
            continue
        imgs = find_image_urls(html)
        print(f"  {page} : {len(imgs)} image(s) trouvée(s)")
        candidates += imgs

    # dédoublonne en pleine résolution
    final = []
    for u in candidates:
        u = upgrade_wix(normalize(u))
        if u not in seen:
            seen.add(u); final.append(u)

    print(f"\nTéléchargement de {min(len(final), args.max)} image(s) vers {os.path.normpath(OUT)} …")
    n = 0
    for u in final:
        if n >= args.max:
            break
        try:
            data = get(u)
        except Exception as e:
            print(f"  ! échec {u[:70]} : {e}")
            continue
        if len(data) < args.min_kb * 1024:
            continue  # trop petit → logo/icône
        h = hashlib.md5(u.encode()).hexdigest()[:8]
        name = f"photo-{n+1:02d}-{h}{ext_of(u)}"
        with open(os.path.join(OUT, name), "wb") as f:
            f.write(data)
        manifest.append({"file": f"assets/img/site/{name}", "source": u, "kb": round(len(data)/1024)})
        print(f"  ✓ {name}  ({round(len(data)/1024)} Ko)")
        n += 1

    with open(os.path.join(OUT, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"\nTerminé : {n} image(s) enregistrée(s).")
    print(f"Manifest : {os.path.normpath(os.path.join(OUT,'manifest.json'))}")
    if n == 0:
        print("\nAucune image récupérée. Le site bloque peut-être le téléchargement,"
              "\nou les images sont chargées en JavaScript. Voir le README pour l'alternative manuelle.")

if __name__ == "__main__":
    main()
