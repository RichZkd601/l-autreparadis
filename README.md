# L'Autre Paradis — nouveau site

Refonte complète du site de **L'Autre Paradis**, jardin de ressourcement, gîte d'exception et lieu de retraites bien-être à Poligny (77), en lisière de la forêt de Fontainebleau, à 1h de Paris.

Site **statique, ultra-rapide, sans framework** (HTML + CSS + un fichier JS léger) — idéal pour le référencement, la fluidité et un hébergement simple/gratuit.

## ✨ Ce qui a été fait

- **Audit** du site existant (Wix) et **récupération de tout le contenu** : présentation du lieu, gîte, activités & soins, agenda des retraites, coordonnées, tarifs.
- **Nouvelle identité UI/UX** « Nature Distilled / Organic Biophilic » : palette terre & forêt, typographie éditoriale (Fraunces + Mulish), grain organique, formes fluides, animations au scroll, parallaxe douce.
- **7 pages + 5 articles de Journal** (blog) entièrement rédigés et optimisés SEO.
- **SEO complet** : balises title/description par page, Open Graph/Twitter, **données structurées JSON-LD** (LodgingBusiness, Event, Article, Breadcrumb), `sitemap.xml`, `robots.txt`, page 404.
- **Accessibilité** : navigation clavier, focus visibles, `prefers-reduced-motion`, contrastes AA, HTML sémantique.
- **100 % responsive** (mobile, tablette, desktop) avec menu mobile et bouton de réservation flottant.

## 📁 Structure

```
site/
├── index.html              Accueil
├── le-lieu.html            Le lieu / histoire depuis 1967
├── le-gite.html            Location du gîte + tarifs
├── activites-soins.html    Soins, yoga, sauna, balades…
├── agenda.html             Retraites & stages 2026
├── contact.html            Contact & demande de réservation
├── 404.html
├── journal/
│   ├── index.html          Le blog
│   ├── histoire-du-jardin.html
│   ├── rando-yoga-fontainebleau.html
│   ├── sauna-piscines-naturelles.html
│   ├── yoga-voix-et-son.html
│   └── retraite-yoga-jeune.html
├── assets/
│   ├── css/style.css       Design system complet
│   ├── js/main.js          Interactions (nav, reveal, parallaxe)
│   └── img/logo.svg
├── robots.txt
├── sitemap.xml
└── site.webmanifest
```

## 🖼️ Ajouter vos photos (important)

Le site est conçu pour **mettre vos vraies photos en valeur**. Partout où vous voyez un cadre coloré avec la mention « Votre photo… », remplacez le bloc `<div class="placeholder">…</div>` par une image :

```html
<div class="media media--tall">
  <img src="/assets/img/jardin.jpg" alt="Le jardin de ressourcement et ses bassins naturels">
</div>
```

Placez vos fichiers dans `site/assets/img/`. Photos recommandées : le jardin, les piscines naturelles, le sauna, le gîte (séjour, chambres, terrasses), le temple de soin, une retraite de yoga. Pensez à une image `og-cover.jpg` (1200×630) pour les partages sur les réseaux.

### Récupérer automatiquement les photos de l'ancien site

Un script télécharge les photos publiées sur l'ancien site Wix `lautreparadis.life`
et les enregistre en pleine résolution dans `site/assets/img/site/`.

> ⚠️ À lancer **depuis votre ordinateur** (réseau libre), pas dans l'environnement
> Claude distant dont l'accès web est volontairement bloqué.

```bash
cd site/scripts
python3 fetch-photos.py            # télécharge jusqu'à 80 images
# options : --max 60 (nombre)  --min-kb 15 (ignore les petites icônes)
```

Le script crée un `manifest.json` listant chaque fichier et son URL d'origine.
Ensuite, remplacez les placeholders par vos images, par ex. :

```html
<div class="media media--tall">
  <img src="/assets/img/site/photo-03-ab12cd34.jpg" alt="Les piscines naturelles du jardin">
</div>
```

Si le script ne récupère rien (images chargées en JavaScript côté Wix), passez par
l'export manuel : sur le site, clic droit → « Enregistrer l'image », ou depuis le
gestionnaire de médias de votre compte Wix.

## 🚀 Mettre en ligne sur Netlify

Le dépôt est **prêt à déployer** : le fichier [`netlify.toml`](./netlify.toml) à la racine
indique déjà à Netlify que le site se trouve dans le dossier `site/`, avec en-têtes de
sécurité, mise en cache et page 404. **Aucune configuration manuelle nécessaire.**

### Méthode recommandée — connecter le dépôt GitHub
1. Sur [app.netlify.com](https://app.netlify.com) → **Add new site → Import an existing project**.
2. Choisir **GitHub**, puis le dépôt `richzkd601/l-autreparadis`.
3. Branche à déployer : `claude/install-ui-ux-pro-max-w2z7pt` (ou `main` après fusion).
4. Laisser les réglages tels quels (le `netlify.toml` s'en occupe : *Publish directory* = `site`,
   *Build command* vide) → **Deploy**. Le site est en ligne en ~30 secondes.

### Méthode rapide — glisser-déposer
[app.netlify.com/drop](https://app.netlify.com/drop) → glissez **le dossier `site/`** (et non
la racine du dépôt). C'est en ligne immédiatement.

### Brancher le domaine
Dans Netlify → **Domain settings** → ajoutez `www.lautreparadis.life`, puis suivez les
instructions DNS (CNAME vers Netlify). Le HTTPS est automatique et gratuit.

### Aperçu en local
```bash
cd site && python3 -m http.server 8000   # puis ouvrir http://localhost:8000
```

> Le site est 100 % statique : il fonctionne aussi sur Cloudflare Pages, GitHub Pages ou Vercel.

## 🔎 Pour viser la 1ʳᵉ place locale (SEO)

1. Créer/optimiser la fiche **Google Business Profile** « L'Autre Paradis » (photos, horaires, avis).
2. Ajouter de vraies photos (ci-dessus) + une `og-cover.jpg`.
3. Insérer une **carte** sur la page Contact (Google Maps / OpenStreetMap embed).
4. Récolter des **avis** clients (Google, Booking, Airbnb) et les renouveler.
5. Publier régulièrement dans le **Journal** (1 article/mois suffit) sur des requêtes ciblées : « retraite yoga près de Paris », « gîte bien-être Fontainebleau », etc.
6. Soumettre `sitemap.xml` dans **Google Search Console**.

---

> Note : le contenu a été reconstitué à partir des informations publiques du site et des annuaires. Vérifiez les tarifs, dates et coordonnées avant publication.
