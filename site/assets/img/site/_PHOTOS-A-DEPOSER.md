# Photos à déposer ici

Déposez vos photos dans ce dossier (`site/assets/img/site/`) en respectant
**exactement ces noms de fichiers**. Chaque photo apparaîtra automatiquement
au bon endroit du site — aucune modification de code nécessaire.

Tant qu'un fichier est absent, un joli dégradé de remplacement reste affiché
(le site n'est jamais « cassé »).

| Nom du fichier        | Emplacement(s) sur le site                          | Sujet conseillé                          | Format conseillé |
|-----------------------|-----------------------------------------------------|------------------------------------------|------------------|
| `jardin-01.jpg`       | Accueil, Journal (à la une), article Histoire       | Vue large du jardin / bassins            | paysage 4:3      |
| `jardin-histoire.jpg` | Le lieu (section « Depuis 1967 »)                    | Ambiance du jardin, photo d'archive      | portrait 3:4     |
| `piscines-01.jpg`     | Le lieu (section « L'eau vive »)                     | Piscines naturelles / plages             | portrait 3:4     |
| `sauna-01.jpg`        | Journal (rituel d'eau, carte journal)               | Le sauna immersif                        | paysage 21:9     |
| `gite-01.jpg`         | Accueil, Le gîte (photo principale)                 | Le gîte vu de l'extérieur ou le séjour   | portrait/paysage |
| `gite-sejour.jpg`     | Le gîte (mosaïque)                                   | Le séjour-cuisine                        | carré 1:1        |
| `gite-terrasse.jpg`   | Le gîte (mosaïque)                                   | Une terrasse / le verger                 | carré 1:1        |
| `temple-soin.jpg`     | Activités & soins (« Accompagnement »)              | Le temple de soin / une table de massage | portrait 3:4     |
| `foret-01.jpg`        | Activités & soins, article Rando-yoga, carte journal| Forêt de Fontainebleau / sentier         | paysage          |
| `hote-laurent.jpg`    | Le gîte (section « Vos hôtes »)                     | Portrait de Laurent Mas                   | carré 1:1        |
| `hote-myrtille.jpg`   | Le gîte (section « Vos hôtes »)                     | Portrait de Myrtille Gillet               | carré 1:1        |

## Conseils
- **Poids** : compressez vos images (idéalement < 300 Ko chacune). Outils : [squoosh.app](https://squoosh.app), TinyPNG.
- **Format** : `.jpg` pour les photos. Vous pouvez aussi fournir des `.webp` (plus légers) en gardant le même nom de base et en ajustant l'extension dans le HTML.
- **Cadrage** : respectez l'orientation conseillée pour un rendu net (pas de déformation).
- **Récupérer les photos de l'ancien site** : voir `site/scripts/fetch-photos.py` (à lancer depuis votre ordinateur), puis renommez les fichiers obtenus selon le tableau ci-dessus.
