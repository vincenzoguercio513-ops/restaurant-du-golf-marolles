# Le Restaurant du Golf — Marolles-en-Brie

Site vitrine statique (HTML/CSS/JS, sans dépendance) du Restaurant du Golf,
Mail de la Justice, 94440 Marolles-en-Brie.

- `index.html` : accueil (le lieu, plats incontournables, happy hour, galerie, horaires, accès, contact)
- `carte.html` : carte complète illustrée, avec navigation par rubrique et recherche
- `assets/` : styles, script, images, carte papier

## Modifier la carte

Les plats, prix et horaires sont dans `tools/carte_data.py`. Après modification :

```bash
python tools/build.py
```

puis commit + push : Render redéploie automatiquement.

## Hébergement

Static Site Render (plan gratuit), configuré par `render.yaml` (publication du dossier racine).

Photos des plats : illustrations Unsplash (licence Unsplash). Photos de la terrasse : restaurant.
