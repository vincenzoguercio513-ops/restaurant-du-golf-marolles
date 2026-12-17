# -*- coding: utf-8 -*-
"""Génère index.html et carte.html à partir de tools/carte_data.py.

Usage : python tools/build.py
"""
import json
import pathlib
import sys
from html import escape as e

ROOT = pathlib.Path(__file__).resolve().parent.parent
import hashlib  # noqa: E402


def ver(rel):
    """Empreinte courte du fichier, pour forcer le navigateur à recharger après une modif."""
    return hashlib.md5((ROOT / rel).read_bytes()).hexdigest()[:8]


def dims(rel):
    """Largeur et hauteur réelles d'une image, pour réserver la place (évite les sauts de page)."""
    try:
        from PIL import Image
        with Image.open(ROOT / rel) as im:
            return f' width="{im.width}" height="{im.height}"'
    except Exception:
        return ""


sys.path.insert(0, str(ROOT / "tools"))
from carte_data import RESTAURANT as R, HOURS, FOOD, KIDS, DRINKS, SIGNATURES  # noqa: E402

FONTS = ("https://fonts.googleapis.com/css2?family=Karla:wght@400;500;600;700;800"
         "&family=Playfair+Display:ital,wght@0,500;0,600;0,700;1,500&family=Yellowtail&display=swap")

ICONS = {
    "menu": '<line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/>',
    "x": '<path d="M18 6 6 18"/><path d="m6 6 12 12"/>',
    "clock": '<circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/>',
    "pin": '<path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/>',
    "phone": '<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/>',
    "mail": '<rect width="20" height="16" x="2" y="4" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41"/>',
    "car": '<path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.4 2.9A3.7 3.7 0 0 0 2 12v4c0 .6.4 1 1 1h2"/><circle cx="7" cy="17" r="2"/><path d="M9 17h6"/><circle cx="17" cy="17" r="2"/>',
    "access": '<circle cx="16" cy="4" r="1"/><path d="m18 19 1-7-6 1"/><path d="m5 8 3-3 5.5 3-2.36 3.5"/><path d="M4.24 14.5a5 5 0 0 0 6.88 6"/><path d="M13.76 17.5a5 5 0 0 0-6.88-6"/>',
    "wifi": '<path d="M12 20h.01"/><path d="M2 8.82a15 15 0 0 1 20 0"/><path d="M5 12.86a10 10 0 0 1 14 0"/><path d="M8.5 16.43a5 5 0 0 1 7 0"/>',
    "wine": '<path d="M8 22h8"/><path d="M7 10h10"/><path d="M12 15v7"/><path d="M12 15a5 5 0 0 0 5-5c0-2-.5-4-2-8H9c-1.5 4-2 6-2 8a5 5 0 0 0 5 5Z"/>',
    "heart": '<path d="M19 14c1.49-1.46 3-3.21 3-5.5A5.5 5.5 0 0 0 16.5 3c-1.76 0-3 .5-4.5 2-1.5-1.5-2.74-2-4.5-2A5.5 5.5 0 0 0 2 8.5c0 2.3 1.5 4.05 3 5.5l7 7Z"/>',
    "users": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87"/><path d="M16 3.13a4 4 0 0 1 0 7.75"/>',
    "card": '<rect width="20" height="14" x="2" y="5" rx="2"/><line x1="2" x2="22" y1="10" y2="10"/>',
    "flag": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><line x1="4" x2="4" y1="22" y2="15"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "download": '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12" x2="12" y1="15" y2="3"/>',
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "coffee": '<path d="M17 8h1a4 4 0 1 1 0 8h-1"/><path d="M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4Z"/><line x1="6" x2="6" y1="2" y2="4"/><line x1="10" x2="10" y1="2" y2="4"/><line x1="14" x2="14" y1="2" y2="4"/>',
    "utensils": '<path d="M3 2v7c0 1.1.9 2 2 2h4a2 2 0 0 0 2-2V2"/><path d="M7 2v20"/><path d="M21 15V2a5 5 0 0 0-5 5v6c0 1.1.9 2 2 2h3Zm0 0v7"/>',
    "cloche": '<path d="M3 20a1 1 0 0 1-1-1v-1a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v1a1 1 0 0 1-1 1Z"/><path d="M20 16a8 8 0 1 0-16 0"/><path d="M12 4v4"/><path d="M10 4h4"/>',
    "route": '<circle cx="6" cy="19" r="3"/><path d="M9 19h8.5a3.5 3.5 0 0 0 0-7h-11a3.5 3.5 0 0 1 0-7H15"/><circle cx="18" cy="5" r="3"/>',
}


def icon(name, cls="icon"):
    return f'<svg class="{cls}" aria-hidden="true" focusable="false"><use href="#i-{name}"/></svg>'


def sprite():
    syms = "".join(f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k, v in ICONS.items())
    return f'<svg width="0" height="0" style="position:absolute" aria-hidden="true">{syms}</svg>'


LOGO = ('<svg class="brand__mark" viewBox="0 0 48 48" aria-hidden="true">'
        '<circle cx="24" cy="24" r="23" fill="#23603f"/>'
        '<path d="M6 34c6-4 12-5 18-4s12 1 18-3v6a21 21 0 0 1-36 1z" fill="#3f8a5c"/>'
        '<path d="M22 11v20" stroke="#fbf6e6" stroke-width="2" stroke-linecap="round"/>'
        '<path d="M22.5 11.5 33 15l-10.5 4z" fill="#e9b94a"/>'
        '<circle cx="30" cy="31" r="3.2" fill="#fbf6e6"/></svg>')

ADDRESS = f'{R["street"]}, {R["zip"]} {R["city"]}'
MAPS_Q = "Restaurant+du+Golf,+Mail+de+la+Justice,+94440+Marolles-en-Brie"
MAPS_LINK = f"https://www.google.com/maps/search/?api=1&query={MAPS_Q}"
MAPS_EMBED = f"https://www.google.com/maps?q={MAPS_Q}&output=embed"


def head(title, desc, path, extra=""):
    url = R["site_url"].rstrip("/") + "/" + path
    return f"""<!DOCTYPE html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#163a2b">
<meta name="format-detection" content="telephone=no, address=no, email=no, date=no">
<link rel="canonical" href="{url}">
<meta property="og:type" content="restaurant">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{R['site_url']}/assets/img/terrasse-golf.webp">
<meta property="og:locale" content="fr_FR">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">


<link rel="stylesheet" href="assets/css/fonts.css?v={ver('assets/css/fonts.css')}">
<link rel="stylesheet" href="assets/css/styles.css?v={ver('assets/css/styles.css')}">
{extra}
<script>document.documentElement.classList.remove('no-js');</script>
</head>
"""


def header(active, solid=False):
    def link(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<li><a class="nav__link" href="{href}"{cur}>{label}</a></li>'
    pre = "" if active == "home" else "index.html"
    return f"""<a class="skip-link" href="#contenu">Aller au contenu</a>
{sprite()}
<header class="site-header{' site-header--solid' if solid else ''}" data-header>
  <div class="container">
    <a class="brand" href="index.html" aria-label="Le Restaurant du Golf, accueil">
      {LOGO}
      <span class="brand__text"><span class="brand__name">Restaurant du Golf</span><span class="brand__place">Marolles-en-Brie</span></span>
    </a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="site-nav" aria-label="Ouvrir le menu" data-nav-toggle>
      {icon('menu')}
    </button>
    <nav class="nav" id="site-nav" aria-label="Navigation principale" data-nav>
      <ul class="nav__list">
        {link(pre + '#le-lieu', 'Le lieu', 'lieu')}
        {link('carte.html', 'La carte', 'carte')}
        {link(pre + '#happy-hour', 'Happy hour', 'hh')}
        {link(pre + '#infos', 'Horaires & accès', 'infos')}
      </ul>
      <div class="nav__cta"><a class="btn btn--accent btn--sm" href="tel:{R['phone_tel']}">{icon('phone')}Réserver</a></div>
    </nav>
  </div>
</header>
"""


def footer():
    hours_short = "Du lundi au vendredi : 8h à 18h<br>Samedi et dimanche : 8h à 19h30"
    return f"""<footer class="site-footer">
  <div class="container">
    <div class="footer-grid">
      <div>
        <a class="brand" href="index.html">{LOGO}<span class="brand__text"><span class="brand__name">Restaurant du Golf</span><span class="brand__place">Marolles-en-Brie</span></span></a>
        <p>Brasserie conviviale au golf de Marolles-en-Brie : cuisine d'ici ou d'ailleurs, terrasse face au parcours, ouvert 7 jours sur 7.</p>
      </div>
      <div>
        <h4>Nous trouver</h4>
        <p>{e(R['street'])}<br>{R['zip']} {e(R['city'])}</p>
        <p><a href="{MAPS_LINK}" target="_blank" rel="noopener">Itinéraire Google Maps</a></p>
      </div>
      <div>
        <h4>Horaires</h4>
        <p>{hours_short}</p>
      </div>
      <div>
        <h4>Contact</h4>
        <ul>
          <li><a href="tel:{R['phone_tel']}">{R['phone_display']}</a></li>
          <li><a href="tel:{R['mobile_tel']}">{R['mobile_display']}</a></li>
          <li><a href="mailto:{R['email']}">{R['email']}</a></li>
          <li><a href="carte.html">La carte</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© <span data-year>2026</span> Le Restaurant du Golf, ASJ Marolles, SIRET 948 665 401 00014</span>
      <span>Ce site ne dépose aucun cookie. La carte Google Maps ne se charge qu'avec votre accord. <button class="link-btn" type="button" data-map-revoke>Retirer mon accord Google Maps</button></span>
      <span>Les photos des plats sont des illustrations non contractuelles.</span>
    </div>
  </div>
</footer>
<script src="assets/js/main.js?v={ver('assets/js/main.js')}" defer></script>
</body>
</html>
"""


def price_value(txt):
    """"12,50" -> "12.50" ; les prix multiples ('3,00 / 4,20') sont ignorés."""
    txt = txt.strip()
    if "/" in txt or not txt[:1].isdigit():
        return None
    return txt.replace(",", ".")


def menu_schema():
    sections = []
    for cat in FOOD + DRINKS:
        items = []
        for it in cat["items"]:
            item = {"@type": "MenuItem", "name": it[0]}
            if it[1]:
                item["description"] = it[1]
            pv = price_value(it[2])
            if pv:
                item["offers"] = {"@type": "Offer", "price": pv, "priceCurrency": "EUR"}
            items.append(item)
        sections.append({"@type": "MenuSection", "name": cat["title"], "hasMenuItem": items})
    sections.insert(7, {"@type": "MenuSection", "name": "Menu enfant", "description": KIDS["note"],
                        "hasMenuItem": [{"@type": "MenuItem", "name": k,
                                         "offers": {"@type": "Offer", "price": KIDS["price"].replace(",", "."), "priceCurrency": "EUR"}}
                                        for k in KIDS["items"]]})
    return {"@type": "Menu", "name": "La carte du Restaurant du Golf", "url": R["site_url"] + "/carte.html",
            "inLanguage": "fr", "hasMenuSection": sections}


def jsonld(with_menu=False):
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    spec = [{"@type": "OpeningHoursSpecification", "dayOfWeek": d, "opens": o, "closes": c}
            for d, (_, o, c) in zip(days, HOURS)]
    data = {
        "@context": "https://schema.org", "@type": "Restaurant", "@id": R["site_url"] + "/#restaurant",
        "name": R["name"], "alternateName": "Restaurant du Golf de Marolles-en-Brie",
        "description": "Brasserie du golf de Marolles-en-Brie (Val-de-Marne), avec salle et terrasse face au parcours. Ouvert 7 jours sur 7.", "url": R["site_url"], "telephone": R["phone_tel"], "email": R["email"],
        "image": R["site_url"] + "/assets/img/terrasse-golf.webp",
        "servesCuisine": ["Brasserie", "Française", "Burgers"], "priceRange": "€€",
        "menu": R["site_url"] + "/carte.html", "acceptsReservations": True,
        "address": {"@type": "PostalAddress", "streetAddress": R["street"], "postalCode": R["zip"],
                    "addressLocality": R["city"], "addressCountry": "FR"},
        "openingHoursSpecification": spec,
        "paymentAccepted": "Espèces, Carte bancaire, Visa, Mastercard, Sans contact",
        "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True}
                           for n in ["Terrasse", "Parking", "Accès PMR", "Wi-Fi gratuit"]],
    }
    if with_menu:
        data["hasMenu"] = menu_schema()
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False)}</script>'


def hours_table():
    def fmt(t):
        return t.replace(":", "h").replace("h00", "h").lstrip("0")
    rows = "".join(f'<tr data-day="{i}" data-open="{o}" data-close="{c}"><th scope="row">{d}</th><td>{fmt(o)} à {fmt(c)}</td></tr>'
                   for i, (d, o, c) in enumerate(HOURS))
    return f'<table class="hours"><caption class="sr-only">Horaires d\'ouverture</caption><tbody>{rows}</tbody></table>'


# ------------------------------------------------------------------ INDEX
def build_index():
    sig = ""
    kbs = ["kb-in", "kb-left", "kb-up", "kb-out", "kb-right", "kb-in"]
    for n, (t, d, p, img, tag, wide) in enumerate(SIGNATURES):
        sig += f"""
        <article class="dish-card{' dish-card--wide' if wide else ''}">
          <div class="dish-card__media slow {kbs[n % len(kbs)]}"><img src="{img}" alt="{e(t)}" loading="lazy" width="900" height="600"></div>
          <div class="dish-card__body">
            <div class="dish-card__top"><h3>{e(t)}</h3><span class="price">{p} €</span></div>
            <p>{e(d)}</p>
          </div>
        </article>"""

    cocktails = next(c for c in DRINKS if c["id"] == "cocktails")["items"][:6]
    ck = "".join(f"<li><b>{e(n)}</b><small>{e(d)}</small></li>" for n, d, *_ in cocktails)

    html = head("Restaurant du Golf, brasserie à Marolles-en-Brie",
                "Brasserie du golf de Marolles-en-Brie : burgers, grillades, salades et desserts maison, en terrasse face au parcours. Ouvert 7j/7 dès 8h.",
                "", jsonld() + '\n<link rel="preload" as="image" href="assets/img/terrasse-golf.webp" imagesrcset="assets/img/terrasse-golf-900.webp 900w, assets/img/terrasse-golf.webp 1400w" imagesizes="100vw">')
    html += "<body>\n" + header("home")
    html += f"""
<main id="contenu">
  <section class="hero" aria-labelledby="hero-title">
    <div class="hero__media"><img src="assets/img/terrasse-golf.webp" srcset="assets/img/terrasse-golf-900.webp 900w, assets/img/terrasse-golf.webp 1400w" sizes="100vw" alt="La terrasse du restaurant, tables dressées sous les parasols face au parcours de golf"{dims('assets/img/terrasse-golf.webp')} fetchpriority="high"></div>
    <div class="container hero__inner">
      <p class="hero__status" data-open-status>Ouvert 7 jours sur 7 dès 8h</p>
      <h1 id="hero-title">Le Restaurant du Golf</h1>
      <p class="hero__lead">La brasserie du golf de Marolles-en-Brie. On y mange une cuisine de brasserie, en salle ou sur la terrasse qui donne sur le parcours.</p>
      <div class="hero__actions">
        <a class="btn btn--accent btn--menu" href="carte.html">{icon('utensils')}<span>Voir le menu<small>Plats, desserts et boissons</small></span></a>
        <a class="btn btn--ghost" href="tel:{R['phone_tel']}">{icon('phone')}Réserver au {R['phone_display']}</a>
      </div>
      <ul class="hero__facts">
        <li>Terrasse au bord du green</li>
        <li>Parking sur place</li>
        <li>Mail de la Justice, Marolles-en-Brie</li>
      </ul>
    </div>
  </section>

  <section class="section" id="le-lieu" aria-labelledby="lieu-title">
    <div class="container split">
      <div class="photo-stack">
        <div class="p1 p1-wrap slow kb-up"><img src="assets/img/terrasse-ete.webp" alt="Clients déjeunant en terrasse sous les parasols en été" loading="lazy" width="1200" height="1600"></div>
        <div class="p2 p2-wrap slow kb-in"><img src="assets/img/dishes/golf2.webp" alt="Balle de golf au bord du trou sur le green" loading="lazy" width="900" height="600"></div>
      </div>
      <div>
        <h2 id="lieu-title">Le club-house où l'on vient pour bien manger</h2>
        <p class="lead">On y passe pour un café à 8h, on y revient le midi après sa partie, et on y reste pour l'apéritif en terrasse.</p>
        <p>Côté assiette, des classiques bien faits : entrecôte sauce béarnaise, fish and chips, burgers, croques au pain Poilâne, et des desserts maison. Côté cadre, une salle lumineuse ouverte sur la verdure et une terrasse ombragée où l'on regarde passer les voiturettes.</p>
        <ul class="features">
          <li>Terrasse ombragée</li>
          <li>Événements privés</li>
          <li>Réceptions de mariage</li>
          <li>Accès PMR</li>
          <li>Parking en libre-service</li>
          <li>Wi-Fi gratuit</li>
        </ul>
      </div>
    </div>
  </section>

  <section class="section band" aria-labelledby="sig-title">
    <div class="container">
      <div class="section-head">
        <div>
          <h2 id="sig-title">Quelques plats de la carte</h2>
        </div>
        <a class="btn btn--accent" href="carte.html">{icon('cloche')}Voir tous les plats</a>
      </div>
      <div class="dish-grid">{sig}
      </div>
    </div>
  </section>

  <section class="section band" id="happy-hour" aria-labelledby="hh-title" style="padding-top:0">
    <div class="container hh">
      <div>
        <h2 id="hh-title">Cocktails en semaine, de 15h à 19h</h2>
        <p class="lead">Six cocktails maison et deux sans alcool, servis en 20 cl.</p>
        <div class="hh__prices">
          <div class="pill-price"><span>Cocktail 20 cl</span><strong>7,90 €</strong></div>
          <div class="pill-price"><span>Virgin 20 cl</span><strong>5,90 €</strong></div>
        </div>
        <ul class="cocktail-list">{ck}</ul>
        <a class="text-link" href="carte.html#cocktails">Tous les cocktails, vins et boissons</a>
      </div>
      <div class="hh__img slow slow--drift"><img src="assets/img/dishes/mojito.webp" alt="Mojito frais au citron vert et à la menthe" loading="lazy" width="720" height="900"></div>
    </div>
  </section>

  <section class="section" aria-labelledby="gal-title">
    <div class="container">
      <div class="section-head">
        <div><h2 id="gal-title">Le lieu en photos</h2></div>
      </div>
      <div class="gallery">
        <figure class="g-wide g-tall slow slow--pan"><img src="assets/img/terrasse-golf.webp" alt="Tables nappées de bordeaux sur la terrasse, golfeurs en arrière-plan"{dims('assets/img/terrasse-golf.webp')} loading="lazy"><figcaption>La terrasse</figcaption></figure>
        <figure class="g-tall"><img src="assets/img/terrasse-ete.webp" alt="Déjeuner d'été en terrasse sous les parasols"{dims('assets/img/terrasse-ete.webp')} loading="lazy"><figcaption>Les déjeuners d'été</figcaption></figure>
        <figure class="slow kb-right"><img src="assets/img/dishes/golf1.webp" alt="Golfeur en plein swing sur le parcours"{dims('assets/img/dishes/golf1.webp')} loading="lazy"><figcaption>Le parcours</figcaption></figure>
        <figure class="slow kb-out"><img src="assets/img/dishes/vin.webp" alt="Verres de vin rouge levés pour trinquer"{dims('assets/img/dishes/vin.webp')} loading="lazy"><figcaption>Carte des vins</figcaption></figure>
      </div>
    </div>
  </section>

  <section class="section band" id="evenements" aria-labelledby="evt-title">
    <div class="container evt">
      <div>
        <h2 id="evt-title">Privatisation, mariages et événements privés</h2>
        <p class="lead">Le Restaurant du Golf accueille des événements privés et des réceptions de mariage à Marolles-en-Brie, dans sa salle ouverte sur la verdure et sur sa terrasse face au parcours.</p>
        <p>Anniversaire, repas de famille, mariage : appelez-nous ou écrivez-nous en précisant la date et le nombre d'invités, nous vous répondrons sur les disponibilités.</p>
      </div>
      <div class="evt__actions">
        <a class="btn btn--accent" href="tel:{R['phone_tel']}">{icon('phone')}{R['phone_display']}</a>
        <a class="btn btn--ghost" href="mailto:{R['email']}?subject=Demande%20de%20privatisation">{icon('mail')}Écrire au restaurant</a>
      </div>
    </div>
  </section>

  <section class="section" id="infos" aria-labelledby="infos-title">
    <div class="container">
      <div class="section-head">
        <div><h2 id="infos-title">Horaires, accès &amp; contact</h2></div>
      </div>
      <div class="info-grid">
        <div class="card">
          <h3>Horaires</h3>
          <span class="status" data-status>Ouvert tous les jours</span>
          {hours_table()}
        </div>
        <div class="card">
          <h3>Réservations</h3>
          <a class="contact-line" href="tel:{R['phone_tel']}">{icon('phone')}{R['phone_display']}</a>
          <a class="contact-line" href="tel:{R['mobile_tel']}">{icon('phone')}{R['mobile_display']}</a>
          <a class="contact-line" href="mailto:{R['email']}">{icon('mail')}{R['email']}</a>
          <a class="contact-line" href="{MAPS_LINK}" target="_blank" rel="noopener">{icon('pin')}{e(ADDRESS)}</a>
          <p style="margin-top:16px;color:var(--text-muted);font-size:.95rem">Groupes, anniversaires ou mariage : appelez-nous pour en parler.</p>
        </div>
        <div class="card">
          <h3>Paiement</h3>
          <ul class="tags" aria-label="Moyens de paiement">
            <li>Espèces</li><li>Carte de débit</li><li>Visa</li><li>Mastercard</li><li>Sans contact</li>
          </ul>
          <h3 style="margin-top:28px">Sur place</h3>
          <ul class="tags">
            <li>Terrasse</li><li>Parking</li><li>Accès PMR</li><li>Wi-Fi</li><li>Événements privés</li><li>Mariages</li>
          </ul>
        </div>
      </div>
      <div class="faq">
        <h3 id="faq-title">Questions pratiques</h3>
        <div class="faq__list">
          <details class="faq__item"><summary>Le restaurant est-il ouvert le week-end ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Oui, le Restaurant du Golf est ouvert 7 jours sur 7 : de 8h à 18h du lundi au vendredi, et de 8h à 19h30 le samedi et le dimanche.</div></details>
          <details class="faq__item"><summary>Comment réserver une table ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Par téléphone au {R['phone_display']} ou au {R['mobile_display']}, ou par email à {R['email']}.</div></details>
          <details class="faq__item"><summary>Peut-on privatiser le restaurant ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Oui, le restaurant accueille des événements privés et des réceptions de mariage. Contactez-nous avec la date et le nombre d'invités.</div></details>
          <details class="faq__item"><summary>Y a-t-il un parking ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Oui, un parking en libre-service est disponible sur place.</div></details>
          <details class="faq__item"><summary>Le restaurant est-il accessible aux personnes à mobilité réduite ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Oui, le restaurant est accessible aux personnes à mobilité réduite.</div></details>
          <details class="faq__item"><summary>Y a-t-il un menu enfant ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Oui, à 8 € : poulet crispy, jambon, steak haché ou saucisse de Francfort avec frites, servi avec un sirop à l'eau et une boule de glace.</div></details>
          <details class="faq__item"><summary>Quand a lieu le happy hour ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">En semaine de 15h à 19h : cocktails maison à 7,90 € et cocktails sans alcool à 5,90 €.</div></details>
          <details class="faq__item"><summary>Quels moyens de paiement sont acceptés ?<span class="faq__icon" aria-hidden="true"></span></summary><div class="faq__answer">Espèces, carte de débit, Visa, Mastercard et paiement sans contact.</div></details>
        </div>
      </div>
      <div class="map-wrap" data-map data-src="{MAPS_EMBED}">
        <div class="map-consent">
          <h3>Plan d'accès</h3>
          <p>Ce plan est fourni par Google Maps. En l'affichant, vous acceptez que Google dépose des cookies et reçoive votre adresse IP, selon sa <a href="https://policies.google.com/privacy?hl=fr" target="_blank" rel="noopener">politique de confidentialité</a>. Rien n'est chargé tant que vous n'avez pas accepté.</p>
          <div class="map-consent__actions">
            <button class="btn" type="button" data-map-accept>{icon('pin')}Accepter et afficher la carte</button>
            <a class="btn btn--outline" href="{MAPS_LINK}" target="_blank" rel="noopener">Ouvrir dans Google Maps</a>
          </div>
          <p class="map-consent__note">{e(ADDRESS)}</p>
        </div>
        <button class="map-hide" type="button" data-map-hide>Masquer la carte et retirer mon accord</button>
      </div>
    </div>
  </section>

  <section class="container" aria-labelledby="cta-title">
    <div class="cta slow slow--settle">
      <img src="assets/img/dishes/entrecote.webp" alt=""{dims('assets/img/dishes/entrecote.webp')} loading="lazy">
      <h2 id="cta-title">Réservez votre table au Restaurant du Golf</h2>
      <p>Un appel suffit pour réserver, en salle ou en terrasse.</p>
      <div class="hero__actions">
        <a class="btn btn--accent" href="tel:{R['phone_tel']}">{icon('phone')}{R['phone_display']}</a>
      </div>
    </div>
  </section>
</main>
"""
    html += footer()
    (ROOT / "index.html").write_text(html, encoding="utf-8")


# ------------------------------------------------------------------ CARTE
def item_html(it):
    name, desc, price = it[0], it[1], it[2]
    img = it[3] if len(it) > 3 else ""
    badge = it[4] if len(it) > 4 else ""
    b = ""
    thumb = f'<img class="menu-item__thumb" src="{img}" alt="" loading="lazy" width="64" height="64">' if img else ""
    d = f'<p class="menu-item__desc">{e(desc)}</p>' if desc else ""
    pr = f"{price} €"
    return (f'<li class="menu-item{"" if img else " no-thumb"}" data-search="{e((name + " " + desc).lower())}">{thumb}<div>'
            f'<div class="menu-item__row"><span class="menu-item__name">{e(name)}{b}</span>'
            f'<span class="menu-item__price">{pr}</span></div>{d}</div></li>')


_KB_CYCLE = ["kb-in", "kb-left", "kb-out", "kb-up", "kb-right"]
_kb_i = [0]


def section_html(cat, show_img=True):
    has_img = show_img and cat.get("img")
    note = f'<p class="menu-section__note">{e(cat["note"])}</p>' if cat.get("note") else ""
    kb = _KB_CYCLE[_kb_i[0] % len(_KB_CYCLE)]
    if has_img:
        _kb_i[0] += 1
    visual = (f'<figure class="menu-visual slow {kb}"><img src="{cat["img"]}" alt="{e(cat.get("caption", cat["title"]))}"{dims(cat["img"])} loading="lazy">'
              f'<figcaption>{e(cat.get("caption", ""))}</figcaption></figure>') if has_img else ""
    items = "".join(item_html(i) for i in cat["items"])
    return f"""
    <section class="menu-section container" id="{cat['id']}" aria-labelledby="t-{cat['id']}" data-menu-section>
      <div class="menu-section__head">
        <div><h2 id="t-{cat['id']}">{e(cat['title'])}</h2></div>
        {note}
      </div>
      <div class="menu-layout{'' if has_img else ' menu-layout--noimg'}">
        {visual}
        <ul class="menu-list">{items}</ul>
      </div>
    </section>"""


def build_carte():
    chips = [(c["id"], c["title"].split(" d'")[0]) for c in FOOD[:7]] + [("enfants", "Menu enfant")] + \
            [(c["id"], c["title"].split(",")[0]) for c in FOOD[7:]] + [(c["id"], c["title"]) for c in DRINKS]
    chips_html = "".join(f'<li><a class="chip" href="#{i}" data-chip="{i}">{e(t)}</a></li>' for i, t in chips)

    food = "".join(section_html(c) for c in FOOD[:7])
    kids_items = "".join(f"<li data-search=\"{e(k.lower())}\"><span>{e(k)}</span><span>{KIDS['price']} €</span></li>" for k in KIDS["items"])
    kids = f"""
    <section class="menu-section container" id="enfants" aria-labelledby="t-enfants" data-menu-section>
      <div class="kids">
        <div><h3 id="t-enfants" style="font-size:2rem">Menu enfant, {KIDS['price']} €</h3><p>{e(KIDS['note'])}.</p></div>
        <ul>{kids_items}</ul>
      </div>
    </section>"""
    sweets = "".join(section_html(c) for c in FOOD[7:])
    drinks = "".join(section_html(c) for c in DRINKS)

    html = head("La carte du Restaurant du Golf, Marolles-en-Brie",
                "La carte complète du Restaurant du Golf : entrées, club, salades, plats, burgers, pâtes, desserts, menu enfant, cocktails, vins et boissons. Prix et descriptions.",
                "carte.html", jsonld(with_menu=True))
    html += "<body>\n" + header("carte", solid=True)
    html += f"""
<main id="contenu">
  <section class="page-hero slow slow--breathe" aria-labelledby="carte-title">
    <img src="assets/img/dishes/planche.webp" alt="" width="900" height="601">
    <div class="container">
      <h1 id="carte-title">La carte du Restaurant du Golf</h1>
      <p>Tous nos plats et boissons, avec les prix. Le plat du jour est écrit à l'ardoise.</p>
      <div class="page-hero__actions">
        <a class="btn btn--accent" href="tel:{R['phone_tel']}">{icon('phone')}Réserver une table</a>
        <a class="btn btn--ghost" href="#carte-papier">{icon('download')}Carte imprimable</a>
      </div>
    </div>
  </section>

  <div class="menu-nav" data-menu-nav>
    <div class="container menu-nav__inner">
      <nav aria-label="Rubriques de la carte" style="flex:1;min-width:0"><ul class="chips" data-chips>{chips_html}</ul></nav>
      <div class="search" role="search">
        <label class="sr-only" for="q">Rechercher un plat</label>
        {icon('search')}
        <input id="q" type="search" placeholder="Rechercher un plat…" autocomplete="off" data-search-input>
      </div>
    </div>
  </div>

  <p class="search-empty container" data-search-empty role="status" aria-live="polite">Aucun plat ne correspond à votre recherche.</p>
  {food}
  {kids}
  {sweets}
  {drinks}

  <section class="section container" id="carte-papier" aria-labelledby="papier-title">
    <div class="print-card">
      <div>
        <h2 id="papier-title">La carte papier du restaurant</h2>
        <p class="lead">La version imprimable de la carte, telle que vous la trouverez sur nos tables.</p>
        <div class="hero__actions">
          <a class="btn" href="assets/carte-restaurant-du-golf.jpg" target="_blank" rel="noopener">{icon('book')}Ouvrir la carte</a>
          <a class="btn btn--outline" href="assets/carte-restaurant-du-golf.jpg" download>{icon('download')}Télécharger</a>
        </div>
        <p style="margin-top:20px;color:var(--text-muted);font-size:.92rem">Prix nets en euros, service compris. Les photographies sont des suggestions de présentation. Liste des allergènes disponible sur demande.</p>
      </div>
      <a href="assets/carte-restaurant-du-golf.jpg" target="_blank" rel="noopener" aria-label="Agrandir la carte papier"><img src="assets/img/carte-papier.webp" alt="Carte papier du Restaurant du Golf : boissons, entrées, plats, burgers, desserts" loading="lazy"{dims('assets/img/carte-papier.webp')}></a>
    </div>
  </section>
</main>
"""
    html += footer()
    (ROOT / "carte.html").write_text(html, encoding="utf-8")


def build_crawl_files():
    import datetime
    today = datetime.date.today().isoformat()
    base = R["site_url"].rstrip("/")
    urls = [("/", "1.0"), ("/carte.html", "0.9")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"  <url><loc>{base}{u}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>" for u, pr in urls]
    sm.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sm) + "\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {base}/sitemap.xml\n", encoding="utf-8")

    def fmt(t):
        return t.replace(":", "h").replace("h00", "h").lstrip("0")
    hours = "\n".join(f"- {d} : {fmt(o)} à {fmt(c)}" for d, o, c in HOURS)
    lines = [f"# {R['name']}", "",
             f"> Brasserie du golf de Marolles-en-Brie (94440, Val-de-Marne), avec salle et terrasse face au parcours. Ouvert 7 jours sur 7.", "",
             "## Infos pratiques", "",
             f"- Adresse : {R['street']}, {R['zip']} {R['city']}, France",
             f"- Téléphone : {R['phone_display']} (aussi {R['mobile_display']})",
             f"- Email : {R['email']}",
             "- Services : terrasse, parking en libre-service, accès PMR, Wi-Fi gratuit, événements privés, réceptions de mariage",
             "- Paiement : espèces, carte de débit, Visa, Mastercard, sans contact",
             "- Happy hour : en semaine de 15h à 19h, cocktail 7,90 €, sans alcool 5,90 €", "",
             "## Horaires", "", hours, "",
             "## Pages", "",
             f"- [Accueil]({base}/) : le lieu, plats recommandés, happy hour, horaires, accès, privatisation",
             f"- [La carte]({base}/carte.html) : tous les plats et boissons avec leurs prix", "",
             "## Carte (extrait des prix)", ""]
    for cat in FOOD:
        lines.append(f"### {cat['title']}")
        lines += [f"- {it[0]} : {it[2]} €" for it in cat["items"]]
        lines.append("")
    lines.append(f"### Menu enfant : {KIDS['price']} €")
    lines += [f"- {k}" for k in KIDS["items"]]
    (ROOT / "llms.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")


if __name__ == "__main__":
    build_index()
    build_carte()
    build_crawl_files()
    print("OK : index.html et carte.html générés")
