# -*- coding: utf-8 -*-
"""Contenu de la carte du Restaurant du Golf.

Modifiez ce fichier puis lancez `python tools/build.py` pour régénérer
index.html et carte.html. Prix en euros, au format texte.
"""

RESTAURANT = {
    "name": "Le Restaurant du Golf",
    "city": "Marolles-en-Brie",
    "street": "Mail de la Justice",
    "zip": "94440",
    "phone_display": "01 45 95 52 02",
    "phone_tel": "+33145955202",
    "mobile_display": "07 66 41 88 89",
    "mobile_tel": "+33766418889",
    "email": "restau.marolles@gmail.com",
    "site_url": "https://restaurant-du-golf-marolles.onrender.com",
}

# (jour, ouverture, fermeture) — 0 = lundi
HOURS = [
    ("Lundi", "08:00", "18:00"),
    ("Mardi", "08:00", "18:00"),
    ("Mercredi", "08:00", "18:00"),
    ("Jeudi", "08:00", "18:00"),
    ("Vendredi", "08:00", "18:00"),
    ("Samedi", "08:00", "19:30"),
    ("Dimanche", "08:00", "19:30"),
]

D = "assets/img/dishes/"

# Rubriques « cuisine » : illustrées (image de rubrique + vignettes)
FOOD = [
    {
        "id": "entrees", "title": "Entrées", "kicker": "Pour commencer",
        "img": D + "soupe.webp", "caption": "Soupe maison de saison",
        "items": [
            ("Œuf de tradition mayonnaise", "", "4,80"),
            ("Assiette de charcuterie", "", "6,90"),
            ("Soupe maison de saison", "Selon le marché", "7,50", D + "soupe.webp", "Maison"),
            ("Camembert rôti au miel et romarin", "", "7,90"),
        ],
    },
    {
        "id": "club", "title": "Club", "kicker": "Entre deux trous",
        "img": D + "croque.webp", "caption": "Croque Monsieur, pain Poilâne",
        "items": [
            ("Planche de charcuterie ou de fromage", "Frites", "16,90", D + "planche.webp"),
            ("Croque Monsieur", "Pain bruschetta ou pain Poilâne, salade, frites", "12,50", D + "croque.webp"),
            ("Croque Madame", "Pain bruschetta ou pain Poilâne, salade, frites", "13,50"),
            ("Hot-dog", "Salade, frites", "10,50"),
            ("Club sandwich bacon", "Pain de mie, avocat, bacon, tomates, oignons, cheddar, sauce maison, salade, frites", "12,90"),
            ("Club sandwich poulet crispy bacon", "Pain de mie, poulet, bacon, tomates, oignons, cheddar, sauce maison, salade, frites", "12,90"),
        ],
    },
    {
        "id": "salades", "title": "Salades", "kicker": "Fraîcheur",
        "img": D + "cesar.webp", "caption": "La César",
        "items": [
            ("La César", "Salade romaine, croûtons, copeaux de grana, poulet frit, sauce César", "13,90", D + "cesar.webp"),
            ("La Poke Bowl hawaï", "Saumon, avocat, haricots verts, fruits frais, radis rond, riz", "14,90", D + "poke.webp"),
            ("La salade de chèvre mariné toasté", "Salade, haricots verts, tomates, jambon de pays, chèvre du Quercy mariné au miel, huile d'olive et thym citronné", "13,90", D + "salade.webp"),
            ("La salade de pâtes au thon", "Salade, pâtes, thon, tomates, anchois, œufs, olives noires", "13,50"),
        ],
    },
    {
        "id": "plats", "title": "Plats d'ici ou d'ailleurs", "kicker": "Nos assiettes",
        "img": D + "entrecote.webp", "caption": "Entrecôte 300 g, sauce béarnaise",
        "items": [
            ("Fish and chips", "Sauce tartare, salade, potatoes", "14,60", D + "fishchips.webp"),
            ("Tartare de bœuf classique ou poêlé", "Salade, frites", "16,50"),
            ("Andouillette", "Sauce moutarde à l'ancienne, salade, potatoes", "16,50"),
            ("Entrecôte 300 g", "Sauce béarnaise, salade, frites", "24,00", D + "entrecote.webp", "Généreux"),
            ("Pièce du boucher 180 g", "Pièce de bœuf, tendre et goûteuse, salade, frites", "16,50", D + "boucher.webp"),
            ("Saumon mariné tandoori", "Riz basmati", "16,50", D + "saumon.webp"),
            ("Magret de canard", "Accompagné de son écrasé de pommes de terre", "18,00", D + "magret.webp"),
        ],
    },
    {
        "id": "burgers", "title": "Burgers", "kicker": "Servis avec salade & frites",
        "img": D + "burger.webp", "caption": "Bacon Burger Golf",
        "items": [
            ("Cheese burger", "Fromage cheddar, galette de pomme de terre, salade, frites", "15,60"),
            ("Bacon Burger Golf", "Fromage cheddar, bacon, champignons grillés, salade, frites", "17,00", D + "burger.webp", "Signature"),
            ("Poulet crispy burger", "Fromage cheddar, œuf, poulet crispy, salade, frites", "15,60"),
            ("Veggie burger", "Fromage cheddar, galette de légumes, salade, frites", "15,60"),
        ],
    },
    {
        "id": "oeufs", "title": "Les Œufs", "kicker": "Simple & bon",
        "img": D + "omelette.webp", "caption": "Omelette complète",
        "items": [
            ("Omelette ou œufs au plat nature", "Salade, frites", "9,90"),
            ("Omelette aux champignons / jambon / fromage", "Oignons et persil, salade, frites", "10,90"),
            ("Omelette complète", "Jambon blanc, emmental, pomme de terre, salade, frites", "12,50", D + "omelette.webp"),
        ],
    },
    {
        "id": "pates", "title": "Pâtes", "kicker": "Trattoria",
        "img": D + "carbonara.webp", "caption": "Linguine carbonara",
        "items": [
            ("Linguine carbonara", "Linguine à la carbonara, bacon, copeaux de grana, jaune d'œuf", "13,90", D + "carbonara.webp"),
            ("Linguine pesto italien", "Linguine, pesto, jambon cru, copeaux de grana", "13,60"),
            ("Lasagne maison de saison", "Salade", "13,90", D + "lasagne.webp", "Maison"),
        ],
    },
    {
        "id": "desserts", "title": "Les Desserts", "kicker": "Une douceur ?",
        "img": D + "coulant.webp", "caption": "Coulant au chocolat",
        "items": [
            ("Café ou thé gourmand", "", "8,50", D + "cafe.webp"),
            ("Crème brûlée maison", "À la gousse de vanille", "8,00", D + "creme.webp", "Maison"),
            ("Salade de fruits", "", "7,00"),
            ("Coulant au chocolat", "Boule de glace vanille", "8,00", D + "coulant.webp"),
            ("Pain perdu brioche maison", "Avec 1 boule de glace caramel beurre salé, chantilly", "7,00"),
            ("Tiramisu maison", "", "7,00", D + "tiramisu.webp", "Maison"),
            ("Tarte du jour avec une boule de glace", "", "7,00"),
            ("Baba au rhum", "", "8,00"),
        ],
    },
    {
        "id": "glaces", "title": "Glaces, sorbets & coupes", "kicker": "Rafraîchissant",
        "img": D + "glace.webp", "caption": "Glaces et sorbets",
        "items": [
            ("Coupe 1 boule avec chantilly", "", "3,00"),
            ("Coupe 2 boules avec chantilly", "", "5,50"),
            ("Coupe 3 boules avec chantilly", "", "7,50"),
            ("Coupe Colonel", "Citron vert, vodka", "6,50"),
            ("Chocolat liégeois", "2 boules, chantilly, chocolat", "5,50"),
            ("Coupe Mint", "Menthe, chocolat, chantilly", "6,50"),
            ("Coupe Aritica", "3 boules, sorbet assortis", "6,50"),
            ("Coupe Prestige", "3 boules au choix, chantilly", "7,50"),
        ],
    },
]

KIDS = {
    "note": "Servi avec un sirop à l'eau et une boule de glace",
    "price": "8,00",
    "items": ["Poulet crispy / frites", "Jambon / frites", "Steak haché / frites", "Saucisse de Francfort / frites"],
}

# Rubriques « bar » : listes compactes
DRINKS = [
    {
        "id": "cocktails", "title": "Cocktails & Virgins", "kicker": "Happy hour",
        "note": "En semaine de 15h à 19h · cocktail 20 cl 7,90 € · virgin 5,90 €",
        "img": D + "mojito.webp", "caption": "Mojito classique",
        "items": [
            ("Le Golf", "Vodka, fruit de la passion, sirop de framboise, citron vert", "7,90", "", "Maison"),
            ("Blue Wohoo", "Rhum, curaçao blue, jus d'ananas, limonade, citron", "7,90"),
            ("Punch Marolles", "Rhum, jus d'orange, jus d'ananas, sirop de grenadine", "7,90"),
            ("Green Tonic", "Gin, fleur de sirop, tonic, citron", "7,90"),
            ("Spritz, le célèbre italien à l'apéro", "Apérol, prosecco, eau gazeuse, 1 tranche d'orange", "7,90"),
            ("Mojito classique", "Rhum, limonade, citron vert, sucre de canne, feuilles de menthe", "7,90"),
            ("Cocktail de fruits (virgin)", "Orange, ananas, mangue, grenadine", "5,90"),
            ("Mojito classique (virgin)", "Limonade, citron vert, sucre de canne, feuilles de menthe", "5,90"),
        ],
    },
    {
        "id": "vins", "title": "Carte des vins", "kicker": "À la bouteille, au pichet, au verre",
        "note": "Vin du mois : voir ardoise",
        "img": D + "vin.webp", "caption": "Carte des vins",
        "items": [
            ("Château Grand Tertre", "Rouge · Bordeaux 75 cl", "25,00"),
            ("Brouilly", "Rouge · Beaujolais 75 cl", "26,00"),
            ("Pinot noir", "Rouge · Bourgogne 75 cl", "28,00"),
            ("Côtes du Rhône", "Rouge · Vallée du Rhône 75 cl", "21,00"),
            ("Saint-Véran", "Blanc · Bourgogne 75 cl", "36,00"),
            ("Chardonnay", "Blanc · Pays d'Oc 75 cl", "21,00"),
            ("Gris blanc", "Rosé · Sud-Ouest 75 cl", "26,00"),
            ("Chemin des Pèlerins", "Rosé · Saint-Mont, Piémont pyrénéen 75 cl", "21,00"),
            ("Champagne Louis Constant", "Brut réserve, Reims 75 cl", "47,00"),
            ("Vin au pichet rouge / blanc / rosé", "25 cl · 50 cl", "8,00 / 13,00"),
            ("Vin au verre rouge / blanc / rosé", "", "6,00"),
        ],
    },
    {
        "id": "aperitifs", "title": "Apéritifs", "kicker": "L'heure de l'apéro",
        "items": [
            ("Kir", "12 cl", "4,20"), ("Ricard", "4 cl", "4,00"), ("Suze", "", "6,00"),
            ("Martini rouge / blanc", "7 cl", "6,50"), ("Porto", "", "6,50"), ("Gin", "5 cl", "6,00"),
            ("Gin tonic", "5 cl", "9,00"), ("Whisky coca", "5 cl", "9,00"), ("Americano", "10 cl", "8,00"),
            ("Ti punch", "", "7,00"), ("Jet 27 / 31", "5 cl", "6,00"), ("Vodka orange / Red Bull", "10 cl", "8,80"),
            ("Cognac", "5 cl", "8,50"),
        ],
    },
    {
        "id": "bieres", "title": "Bières", "kicker": "Bouteilles & pression",
        "img": D + "biere.webp", "caption": "Bières pression",
        "items": [
            ("Desperados", "Bouteille 33 cl", "5,00"), ("Edelweiss blanche", "Bouteille 33 cl", "5,00"),
            ("Tourtel sans alcool", "Bouteille 25 cl", "3,50"),
            ("Heineken pression", "15 cl · 33 cl · 50 cl", "3,00 / 4,20 / 8,40"),
            ("Affligem pression", "15 cl · 33 cl · 50 cl", "3,20 / 5,20 / 8,80"),
            ("Monaco", "15 cl · 33 cl · 50 cl", "3,00 / 4,00 / 8,00"),
            ("Panaché", "15 cl · 33 cl · 50 cl", "3,00 / 4,00 / 8,00"),
            ("Picon bière", "15 cl · 33 cl · 50 cl", "4,40 / 5,20 / 9,00"),
        ],
    },
    {
        "id": "spiritueux", "title": "Rhums & Whiskys", "kicker": "Digestifs · 5 cl",
        "items": [
            ("Bumbu", "Rhum · Caraïbes", "12,00"), ("Don Papa", "Rhum · Philippines", "10,00"),
            ("Reserva Diplomatico", "Rhum · Venezuela", "8,00"), ("Rhums divers", "Voir serveur", "7,00"),
            ("Chivas 12 ans", "Whisky", "12,00"), ("Aberlour 10 ans", "Whisky", "12,00"),
            ("Glengoyne 12 ans", "Whisky", "12,00"), ("Sexton Irish", "Whisky", "12,00"),
            ("Jack Daniel's", "Whisky", "7,00"), ("Whiskys divers", "Voir serveur", "7,00"),
            ("Nikka", "Whisky", "12,00"),
        ],
    },
    {
        "id": "fraiches", "title": "Boissons fraîches", "kicker": "Softs & eaux",
        "items": [
            ("Coca-Cola / Zéro", "33 cl", "4,30"), ("Orangina", "25 cl", "4,00"), ("Ice Tea", "25 cl", "4,00"),
            ("Limonade Phoenix", "25 cl", "3,00"), ("Schweppes Tonic", "25 cl", "4,00"), ("Jus d'orange", "25 cl", "4,00"),
            ("Jus de fruit Granini", "25 cl · tomate, pomme, abricot, ananas", "4,00"),
            ("Sirop à l'eau", "25 cl · 50 cl", "2,00 / 3,00"),
            ("San Pellegrino", "50 cl · 100 cl", "4,20 / 6,50"), ("Vittel", "50 cl · 100 cl", "4,20 / 6,50"),
            ("Perrier", "33 cl", "4,20"), ("Perrier rondelle citron", "33 cl", "4,60"),
            ("Chose", "25 cl · 50 cl", "4,20 / 7,20"), ("Machin", "25 cl · 50 cl", "4,00 / 7,00"),
            ("Diabolo", "25 cl · 50 cl", "3,50 / 6,00"),
            ("À emporter : Coca-Cola 50 cl", "", "3,00"), ("À emporter : Vittel 50 cl / 100 cl", "", "2,50 / 4,00"),
        ],
    },
    {
        "id": "chaudes", "title": "Boissons chaudes", "kicker": "Café & cie",
        "items": [
            ("Expresso", "", "1,90"), ("Décaféiné", "", "2,00"), ("Double expresso", "", "3,80"),
            ("Lait chaud ou froid", "", "2,00"), ("Café crème", "", "3,50"), ("Double crème", "", "5,80"),
            ("Café viennois", "", "3,50"), ("Chocolat viennois", "", "3,50"), ("Chocolat viennois double", "", "4,00"),
            ("Petit chocolat chaud", "", "5,50"), ("Grand chocolat chaud", "", "3,00"), ("Thé", "", "4,00"),
            ("Cappuccino", "", "4,00"), ("Irish coffee", "", "7,00"),
        ],
    },
]

# Plats mis en avant sur l'accueil : (titre, description, prix, image, étiquette, wide)
SIGNATURES = [
    ("Bacon Burger Golf", "Cheddar, bacon, champignons grillés, salade & frites", "17,00", D + "burger.webp", "Signature", True),
    ("Entrecôte 300 g", "Sauce béarnaise, salade, frites", "24,00", D + "entrecote.webp", "Grillade", True),
    ("La Poke Bowl hawaï", "Saumon, avocat, fruits frais, radis, riz", "14,90", D + "poke.webp", "Fraîcheur", False),
    ("Magret de canard", "Et son écrasé de pommes de terre", "18,00", D + "magret.webp", "Plat", False),
    ("Linguine carbonara", "Bacon, copeaux de grana, jaune d'œuf", "13,90", D + "carbonara.webp", "Pâtes", False),
    ("Crème brûlée maison", "À la gousse de vanille", "8,00", D + "creme.webp", "Dessert", False),
]
