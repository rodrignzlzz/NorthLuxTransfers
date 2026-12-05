# -*- coding: utf-8 -*-
"""Genera la web estática de North Luxury Transfers en la carpeta site/.

Uso:  python build.py
Cambia los datos de abajo (teléfono, dominio, precios) y vuelve a ejecutarlo.
Los textos de la web, en español, inglés y alemán, están en textos.py.
"""
import json, html, datetime, pathlib, re

# ------------------------------------------------------------------ AJUSTES
DOMAIN = "https://www.northluxtransfers.com"      # sin barra final
PHONE_WA = "34629930009"                         # WhatsApp sin + ni espacios
PHONE_LABEL = "+34 629 930 009"                   # como se muestra en la web
EMAIL = "hola@northluxtransfers.com"           # (EJEMPLO)
LICENCIA = "Licencia VTC PM-0000"                 # (EJEMPLO)
NIGHT = 15            # suplemento nocturno 22:00-06:00, en euros
RETURN_DISCOUNT = .05 # descuento ida y vuelta
TODAY = datetime.date.today().isoformat()

# Vehículos. "pi" indica qué precio de la lista "p" de cada destino usa (0, 1 o 2).
# Para añadir otro vehículo, copia la línea y cambia nombre, plazas, "pi" y foto.
VEHICLES = [
    {"n": "Mercedes Clase V", "pax": 7, "bags": 7, "pi": 1, "img": "vclass-lateral.jpg",
     "d": "Monovolumen VIP con asientos de piel, ideal para familias y grupos pequeños."},
]

# Precios de ejemplo: [berlina, Clase V, minibús]. Ahora la web solo usa el del medio (Clase V). m = minutos aprox., km aprox.
# x, y, lx, ly, a = posición en el mapa (no tocar).
DESTS = [
 {"id":"formentor","slug":"traslado-aeropuerto-palma-formentor","n":"Formentor","zona":"Norte","m":65,"km":75,"p":[150,175,290],"x":735,"y":36,"lx":14,"ly":-12,"a":"start",
  "ruta":"Ma-19, Ma-13 y Ma-2210",
  "intro":"El Cap de Formentor es el extremo norte de Mallorca: acantilados sobre el mar, pinares y algunas de las calas más bonitas de la isla. Te llevamos desde el aeropuerto de Palma directamente a tu hotel en la península o en el Port de Pollença.",
  "body":"El trayecto sigue la autopista Ma-13 hasta Pollença y continúa por la carretera de Formentor, una vía de curvas con vistas espectaculares. Nuestros chóferes la conocen bien y conducen con calma para que disfrutes del paisaje desde el primer kilómetro.",
  "cerca":["Mirador d'Es Colomer","Platja de Formentor","Faro de Formentor"]},
 {"id":"pollenca","slug":"traslado-aeropuerto-palma-pollenca","n":"Pollença","zona":"Norte","m":50,"km":60,"p":[130,155,260],"x":666,"y":94,"lx":-14,"ly":6,"a":"end",
  "ruta":"Ma-19 y Ma-13",
  "intro":"Pollença es uno de los pueblos más bonitos del norte de Mallorca, a los pies de la Serra de Tramuntana, y su puerto es uno de los destinos favoritos de familias y parejas.",
  "body":"Desde el aeropuerto tomamos la autopista Ma-13, que cruza el interior de la isla hasta el norte. En unos 50 minutos estás en el pueblo o en el Port de Pollença, sin cambiar de vehículo ni parar para dejar a otros pasajeros.",
  "cerca":["Escalinata del Calvari","Paseo marítimo del Port de Pollença","Cala Sant Vicenç"]},
 {"id":"alcudia","slug":"traslado-aeropuerto-palma-alcudia","n":"Alcúdia","zona":"Norte","m":50,"km":60,"p":[130,155,260],"x":712,"y":116,"lx":14,"ly":18,"a":"start",
  "ruta":"Ma-19 y Ma-13",
  "intro":"Alcúdia combina una ciudad amurallada medieval con una de las playas más largas de Mallorca. Es el destino del norte con más hoteles y uno de los preferidos por las familias.",
  "body":"Te recogemos en llegadas y vamos directos por la autopista Ma-13, que termina prácticamente en Alcúdia. Llevamos sillas infantiles sin coste y espacio de sobra para carritos y maletas grandes.",
  "cerca":["Murallas de Alcúdia","Ciudad romana de Pollentia","Platja d'Alcúdia"]},
 {"id":"picafort","slug":"traslado-aeropuerto-palma-can-picafort","n":"Can Picafort","zona":"Norte","m":50,"km":60,"p":[120,145,240],"x":726,"y":232,"lx":0,"ly":34,"a":"middle",
  "ruta":"Ma-19, Ma-13 y Ma-12",
  "intro":"Can Picafort está en plena bahía de Alcúdia, con playas de arena fina y aguas poco profundas. Un lugar tranquilo para desconectar en familia.",
  "body":"La ruta sigue la Ma-13 y continúa junto a la costa de la bahía. También te llevamos a hoteles de Platja de Muro y Son Serra de Marina: pídenos el precio exacto por WhatsApp.",
  "cerca":["Platja de Muro","Parque natural de s'Albufera","Son Serra de Marina"]},
 {"id":"soller","slug":"traslado-aeropuerto-palma-soller","n":"Sóller","zona":"Oeste","m":35,"km":35,"p":[100,125,210],"x":348,"y":224,"lx":14,"ly":-6,"a":"start",
  "ruta":"Ma-20 y Ma-11 por el túnel de Sóller",
  "intro":"Sóller es el valle de los naranjos, rodeado por las montañas de la Serra de Tramuntana, paisaje cultural Patrimonio de la Humanidad.",
  "body":"Cruzamos la sierra por la Ma-11 y el túnel de Sóller, así que en unos 35 minutos estás en el pueblo o en el Port de Sóller. Ideal si quieres empezar las vacaciones en la montaña.",
  "cerca":["Tranvía de Sóller","Port de Sóller","Mirador de Ses Barques"]},
 {"id":"valld","slug":"traslado-aeropuerto-palma-valldemossa","n":"Valldemossa","zona":"Oeste","m":30,"km":25,"p":[90,110,190],"x":272,"y":292,"lx":14,"ly":8,"a":"start",
  "ruta":"Ma-20 y Ma-1110",
  "intro":"Valldemossa es un pueblo de piedra en plena Serra de Tramuntana, famoso por su Cartuja, donde pasaron un invierno Chopin y George Sand.",
  "body":"Es uno de los traslados más cortos desde el aeropuerto: unos 30 minutos por una carretera de montaña que sube entre olivos y bancales. También te llevamos a fincas y casas rurales de la zona y a Deià.",
  "cerca":["Real Cartuja de Valldemossa","Deià","Port de Valldemossa"]},
 {"id":"palma","slug":"traslado-aeropuerto-palma-centro","n":"Palma centro","zona":"Palma","m":15,"km":11,"p":[70,90,160],"x":300,"y":436,"lx":-14,"ly":-12,"a":"end",
  "ruta":"Ma-19",
  "intro":"Palma está a solo 15 minutos del aeropuerto. Te llevamos a tu hotel en el casco antiguo, el Paseo Marítimo o cualquier barrio de la ciudad.",
  "body":"Es el traslado ideal para estancias cortas, viajes de negocios o llegadas en crucero, porque también te recogemos en el puerto de Palma. Te dejamos en el punto más cercano a tu alojamiento, aunque esté en una calle peatonal.",
  "cerca":["Catedral de Mallorca (La Seu)","Casco antiguo","Paseo Marítimo"]},
 {"id":"andratx","slug":"traslado-aeropuerto-palma-port-andratx","n":"Port d'Andratx","zona":"Oeste","m":35,"km":35,"p":[100,125,210],"x":86,"y":468,"lx":-4,"ly":-18,"a":"middle",
  "ruta":"Ma-19, Ma-20 y Ma-1",
  "intro":"Port d'Andratx es un puerto natural en el suroeste de Mallorca, con yates, restaurantes junto al agua y algunas de las mejores puestas de sol de la isla.",
  "body":"Vamos por la autopista Ma-1, que bordea la bahía de Palma, y en unos 35 minutos estás en el puerto. También hacemos traslados a Camp de Mar, Sant Elm y Puerto Portals.",
  "cerca":["Sant Elm y la isla Dragonera","Camp de Mar","Puerto Portals"]},
 {"id":"ratjada","slug":"traslado-aeropuerto-palma-cala-ratjada","n":"Cala Ratjada","zona":"Este","m":75,"km":80,"p":[160,190,310],"x":972,"y":302,"lx":-14,"ly":-12,"a":"end",
  "ruta":"Ma-19 y Ma-15",
  "intro":"Cala Ratjada, en el municipio de Capdepera, es el punto más oriental de Mallorca, con calas de arena blanca como Cala Agulla y Cala Mesquida.",
  "body":"Es uno de los trayectos más largos desde el aeropuerto, unos 75 minutos cruzando el centro de la isla. En un vehículo amplio, con climatización y agua a bordo, el viaje se hace corto.",
  "cerca":["Cala Agulla","Castillo de Capdepera","Cala Mesquida"]},
 {"id":"cristo","slug":"traslado-aeropuerto-palma-porto-cristo","n":"Porto Cristo","zona":"Este","m":60,"km":65,"p":[140,165,280],"x":858,"y":484,"lx":-14,"ly":6,"a":"end",
  "ruta":"Ma-19 y Ma-15 por Manacor",
  "intro":"Porto Cristo es un pueblo marinero de la costa este, conocido por las Cuevas del Drach y su puerto natural.",
  "body":"Llegamos en una hora aproximadamente atravesando Manacor. También te llevamos a Cala Millor, Sa Coma y s'Illot.",
  "cerca":["Cuevas del Drach","Cuevas dels Hams","Cala Millor"]},
 {"id":"calador","slug":"traslado-aeropuerto-palma-cala-dor","n":"Cala d'Or","zona":"Sur","m":55,"km":65,"p":[130,155,260],"x":784,"y":654,"lx":-14,"ly":6,"a":"end",
  "ruta":"Ma-19 por Campos y Santanyí",
  "intro":"Cala d'Or, en el sureste de Mallorca, es un conjunto de pequeñas calas de agua turquesa con un puerto deportivo y casas blancas.",
  "body":"El trayecto dura unos 55 minutos por la autovía del sur. También te llevamos a Portopetro, Cala Figuera y Cala Santanyí.",
  "cerca":["Caló des Moro","Portopetro","Cala Figuera"]},
 {"id":"santjordi","slug":"traslado-aeropuerto-palma-colonia-sant-jordi","n":"Colònia de Sant Jordi","zona":"Sur","m":45,"km":50,"p":[115,140,235],"x":598,"y":720,"lx":-14,"ly":8,"a":"end",
  "ruta":"Ma-19 por Campos",
  "intro":"La Colònia de Sant Jordi está en el sur de Mallorca, junto a la playa de Es Trenc, famosa por su arena blanca y su agua cristalina.",
  "body":"En unos 45 minutos llegamos pasando por Campos. Desde el puerto de la Colònia salen las excursiones en barco al Parque Nacional de Cabrera.",
  "cerca":["Playa de Es Trenc","Salinas d'Es Trenc","Parque Nacional de Cabrera"]},
]
HOME_CARDS = ["formentor","pollenca","alcudia","soller","palma","calador"]

OUT = pathlib.Path(__file__).parent / "site"
e = html.escape
eur = lambda n: f"{n:,}".replace(",", ".") + "\u00a0€"
byid = {d["id"]: d for d in DESTS}
for d in DESTS:
    d["file"] = d["slug"] + ".html"
    d["url"] = f"{DOMAIN}/{d['file']}"
    d["lo"] = min(d["p"][v["pi"]] for v in VEHICLES)
    d["img"] = f"media/destino-{d['id']}.jpg"
MAXPAX = max(v["pax"] for v in VEHICLES)

# Mapa: contorno real de Mallorca y posición de cada lugar (mapa.json, hecho a partir de OpenStreetMap).
MAPA = json.loads((pathlib.Path(__file__).parent / "mapa.json").read_text(encoding="utf-8"))
# Dónde va el nombre de cada destino respecto a su punto: desplazamiento x, y y alineación.
ETIQ = {"formentor": (13, -10, "start"), "pollenca": (-13, -8, "end"), "alcudia": (14, 6, "start"), "picafort": (14, 6, "start"),
        "soller": (-12, -10, "end"), "valld": (-14, 5, "end"), "palma": (-14, -6, "end"), "andratx": (0, -17, "middle"),
        "ratjada": (-14, 5, "end"), "cristo": (14, 5, "start"), "calador": (14, 5, "start"), "santjordi": (0, 30, "middle")}
for d in DESTS:
    d["x"], d["y"] = MAPA["places"][d["id"]]
    d["lx"], d["ly"], d["a"] = ETIQ[d["id"]]

# ------------------------------------------------------------------ IDIOMAS
# Los textos de la web están en textos.py, en español, inglés y alemán.
from textos import T, JS_T, VEH_TR, DEST_TR

LANGS = ["es", "en", "de"]
# dir = carpeta de ese idioma dentro de site/, pre = comienzo del nombre de las páginas de destino.
LANG = {
    "es": {"dir": "", "og": "es_ES", "locale": "es-ES", "name": "Español", "pre": "traslado-aeropuerto-palma-"},
    "en": {"dir": "en/", "og": "en_GB", "locale": "en-GB", "name": "English", "pre": "palma-airport-transfer-"},
    "de": {"dir": "de/", "og": "de_DE", "locale": "de-DE", "name": "Deutsch", "pre": "flughafentransfer-palma-"},
}
L = "es"  # idioma de la página que se está generando en cada momento

def t(k, **kw):
    """Texto k en el idioma actual, con sus huecos {…} rellenados."""
    s = T[k][LANGS.index(L)]
    return s.format(**kw) if kw else s

def eur(n):
    return f"€{n:,}" if L == "en" else f"{n:,}".replace(",", ".") + " €"

def R():
    """Camino desde la página actual hasta la raíz de la web (css, js y fotos)."""
    return "" if L == "es" else "../"

def dtr(d, k):
    """Dato k de un destino (nombre, textos…) en el idioma actual."""
    return d[k] if L == "es" else DEST_TR[L][d["id"]].get(k, d[k])

def dn(d):
    return dtr(d, "n")

def vn(v):
    return v["n"] if L == "es" else VEH_TR[v["n"]][L][0]

def vd(v):
    return v["d"] if L == "es" else VEH_TR[v["n"]][L][1]

def dfile(d, lang=None):
    """Nombre del archivo de un destino en un idioma."""
    lang = lang or L
    tail = d["slug"][len(LANG["es"]["pre"]):]
    if lang != "es":
        tail = DEST_TR[lang][d["id"]].get("slug", tail)
    return LANG[lang]["pre"] + tail + ".html"

def purl(d, lang):
    """Dirección completa de una página (d = None es la portada) en un idioma."""
    return f"{DOMAIN}/{LANG[lang]['dir']}{dfile(d, lang) if d else ''}"

def alts(d):
    """Avisa a Google de que la página existe en los tres idiomas."""
    return "\n".join(f'<link rel="alternate" hreflang="{x}" href="{purl(d, x)}">' for x in LANGS) + \
        f'\n<link rel="alternate" hreflang="x-default" href="{purl(d, "en")}">'

# ------------------------------------------------------------------ PIEZAS
WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M8.6 8.2c.2-.5.5-.5.8-.5h.6c.2 0 .4 0 .5.4l.7 1.7c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .5.6 1 1.4 1.8 2.5 2.4.2.1.4.1.5-.1l.6-.7c.2-.2.3-.2.6-.1l1.6.8c.2.1.4.2.4.4 0 .4-.1 1-.6 1.4-.5.4-1.4.7-2.4.4-2.6-.8-4.6-3-5.3-5.3-.2-.8 0-1.6.1-1.9z" fill="currentColor"/></svg>'

# Banderas del selector de idioma.
FLAGS = {
    "es": '<svg viewBox="0 0 30 30" aria-hidden="true"><path fill="#AA151B" d="M0 0h30v30H0z"/><path fill="#F1BF00" d="M0 7.5h30v15H0z"/></svg>',
    "en": '<svg viewBox="15 0 30 30" aria-hidden="true"><clipPath id="uj"><path d="M30,15 h30 v15 z v15 h-30 z h-30 v-15 z v-15 h30 z"/></clipPath><path fill="#012169" d="M0 0h60v30H0z"/><path stroke="#fff" stroke-width="6" d="M0,0 L60,30 M60,0 L0,30"/><path stroke="#C8102E" stroke-width="4" clip-path="url(#uj)" d="M0,0 L60,30 M60,0 L0,30"/><path stroke="#fff" stroke-width="10" d="M30,0 v30 M0,15 h60"/><path stroke="#C8102E" stroke-width="6" d="M30,0 v30 M0,15 h60"/></svg>',
    "de": '<svg viewBox="0 0 30 30" aria-hidden="true"><path d="M0 0h30v10H0z"/><path fill="#D00" d="M0 10h30v10H0z"/><path fill="#FFCE00" d="M0 20h30v10H0z"/></svg>',
}

def wa(text=None):
    from urllib.parse import quote
    return f"https://wa.me/{PHONE_WA}" + (f"?text={quote(text)}" if text else "")

def lang_href(d, x):
    """Enlace desde la página actual a la misma página en el idioma x."""
    return (R() + LANG[x]["dir"] + (dfile(d, x) if d else "")) or "./"

def langs(d):
    links = "".join(
        f'<a href="{lang_href(d, x)}" lang="{x}" hreflang="{x}" title="{LANG[x]["name"]}" aria-label="{LANG[x]["name"]}"{" aria-current=" + chr(34) + "true" + chr(34) if x == L else ""}>{FLAGS[x]}</a>'
        for x in LANGS)
    return f'<div class="langs" role="group" aria-label="{t("lang_aria")}">{links}</div>'

def head(title, desc, url, ld, og_title=None, alt="", root=None):
    root = R() if root is None else root
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
{alt}
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website">
<meta property="og:site_name" content="North Luxury Transfers">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/media/og.jpg">
<meta property="og:locale" content="{LANG[L]['og']}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}media/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@300..700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}css/site.css">
{lds}
</head>"""

LOGO = '<b translate="no">North Luxury</b><span translate="no">Transfers</span>'

def nav(d):
    """Cabecera. d = None en la portada, o el destino de la página."""
    pre = "" if d is None else "index.html"
    return f"""<header class="top" id="nav">
  <a class="logo" href="index.html" aria-label="{t('logo_aria')}">{LOGO}</a>
  <nav aria-label="{t('nav_aria')}">
    <ul id="menu">
      <li><a href="{pre}#servicios">{t('nav_services')}</a></li>
      <li><a href="{pre}#destinos">{t('nav_dests')}</a></li>
      <li><a href="{pre}#vehiculo">{t('nav_vehicle')}</a></li>
      <li><a href="{pre}#nosotros">{t('nav_about')}</a></li>
      <li><a href="#faq">{t('nav_faq')}</a></li>
      <li class="mob"><a href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">WhatsApp: {PHONE_LABEL}</a></li>
      <li class="mob"><a href="mailto:{EMAIL}">{EMAIL}</a></li>
    </ul>
  </nav>
  <div class="tools">
    {langs(d)}
    <div class="acts">
      <a class="btn sm" href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a>
      <a class="btn sm solid" href="#reserva">{t('book')}</a>
    </div>
    <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="menu">{t('menu')}</button>
  </div>
</header>"""

def booking(title, lead):
    return f"""<section class="band routes">
  <div class="wrap">
    <div class="head">
      <h2>{title}</h2>
      <p>{lead}</p>
    </div>
    <div class="grid">
      <form class="quote" id="reserva" novalidate>
        <label class="fld"><span>{t('f_from')}</span><select id="from" name="from"><option value="pmi">{t('opt_pmi')}</option><option value="port">{t('opt_port')}</option></select></label>
        <label class="fld"><span>{t('f_to')}</span><select id="to" name="to"></select></label>
        <div class="row">
          <label class="fld"><span>{t('f_date')}</span><input id="date" name="date" type="date" required></label>
          <label class="fld"><span>{t('f_time')}</span><input id="time" name="time" type="time" value="14:30" required></label>
        </div>
        <div class="row">
          <div class="fld" role="group" aria-labelledby="paxl"><span id="paxl">{t('f_pax')}</span>
            <div class="step"><button type="button" id="pm" aria-label="{t('pax_minus')}">−</button><output id="pax" aria-live="polite">2</output><button type="button" id="pp" aria-label="{t('pax_plus')}">+</button></div></div>
          <label class="fld sw"><span>{t('f_ret')}<small>{t('f_ret_sub', n=int(RETURN_DISCOUNT*100))}</small></span><input type="checkbox" id="ret" name="ret" role="switch"></label>
        </div>
        <div class="total">
          <div><small id="tsub">{t('total_one')}</small><div class="price" id="price" aria-live="polite">—</div></div>
          <div class="veh" id="veh"></div>
        </div>
        <a class="btn send" id="send" href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">{WA_ICON}{t('book_wa')}</a>
        <a class="btn o send" id="mail" href="mailto:{EMAIL}">{t('book_mail')}</a>
        <p class="note">{t('form_note')} <span id="extra"></span></p>
      </form>
      <div class="fig">
        <p class="trip" id="trip" aria-live="polite"></p>
        <svg id="map" class="map" viewBox="0 0 {MAPA['w']} {MAPA['h']}" preserveAspectRatio="xMidYMid meet" role="img" aria-label="{t('map_aria')}"></svg>
        <small class="osm">{t('map_credit')}: <a href="https://www.openstreetmap.org/copyright" rel="noopener">© OpenStreetMap</a></small>
      </div>
    </div>
  </div>
</section>"""

def postcard(d):
    return f"""<a class="tile rv" href="{dfile(d)}"><div class="ph"><img src="{R()}{d['img']}" alt="{e(dn(d))}, Mallorca" loading="lazy" decoding="async"></div><h3>{e(dn(d))}</h3><p>{t('card_p', m=d['m'], p=eur(d['lo']))}</p></a>"""

def all_dests(exclude=None):
    zones = ["Norte", "Oeste", "Palma", "Este", "Sur"]
    items = [d for z in zones for d in DESTS if d["zona"] == z and d["id"] != exclude]
    return '<ul class="alld">' + "".join(f'<li><a href="{dfile(d)}">{t("alld", n=e(dn(d)))}<span>{t("from_p", p=eur(d["lo"]))}</span></a></li>' for d in items) + "</ul>"

def steps():
    return f"""<section class="band" id="como">
  <div class="wrap">
    <div class="head"><h2>{t('steps_title')}</h2></div>
    <ol class="cols3">
      <li><h3>{t('s1_h')}</h3><p>{t('s1_p')}</p></li>
      <li class="rv"><h3>{t('s2_h')}</h3><p>{t('s2_p')}</p></li>
      <li class="rv"><h3>{t('s3_h')}</h3><p>{e(t('s3_p'))}</p></li>
    </ol>
  </div>
</section>"""

def faq_html(items):
    det = "\n".join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(items))
    return f"""<section class="band" id="faq">
  <div class="wrap">
    <div class="head"><h2>{t('faq_title')}</h2></div>
    <div class="faq">
{det}
    </div>
  </div>
</section>"""

def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in items]}

def cta(title):
    return f"""<section class="panel">
  <img src="{R()}media/tramuntana.jpg" alt="" loading="lazy" decoding="async">
  <div class="cap">
    <h2>{e(title)}</h2>
    <p>{t('cta_p')}</p>
    <div class="acts"><a class="btn w" href="#reserva">{t('book_now')}</a><a class="btn ow" href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a><a class="lnk mail" href="mailto:{EMAIL}">{EMAIL}</a></div>
  </div>
</section>"""

def footer(d):
    def col(z):
        return "".join(f'<li><a href="{dfile(x)}">{e(dn(x))}</a></li>' for x in DESTS if x["zona"] in z)
    flangs = "".join(f'<li><a href="{lang_href(d, x)}" lang="{x}" hreflang="{x}"{" aria-current=" + chr(34) + "true" + chr(34) if x == L else ""}>{LANG[x]["name"]}</a></li>' for x in LANGS)
    return f"""<footer>
  <div class="wrap">
    <div>
      <a class="logo" href="index.html">{LOGO}</a>
      <p class="fabout">{t('f_about')}</p>
      <ul><li><a href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">WhatsApp: {PHONE_LABEL}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>
      <ul class="flangs" aria-label="{t('lang_aria')}">{flangs}</ul>
    </div>
    <div><h3>{t('z_north')}</h3><ul>{col(["Norte"])}</ul></div>
    <div><h3>{t('z_west')}</h3><ul>{col(["Oeste","Palma"])}</ul></div>
    <div><h3>{t('z_east')}</h3><ul>{col(["Este","Sur"])}</ul></div>
  </div>
  <div class="legal"><span>© {datetime.date.today().year} North Luxury Transfers · {LICENCIA}</span><span>{t('legal_note')}</span></div>
</footer>
<div class="dock">
  <a class="btn o" href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a>
  <a class="btn" href="#reserva">{t('book')}</a>
</div>"""

def body_open(dest):
    return f'<body data-dest="{dest}">\n<a class="skip" href="#contenido">{t("skip")}</a>'

def scripts():
    r = R()
    return f'<script src="{r}js/lang-{L}.js"></script>\n<script src="{r}js/data.js"></script>\n<script src="{r}js/site.js"></script>\n</body>\n</html>\n'

def offers(d):
    out = []
    for v in VEHICLES:
        out.append(f"""<div class="offer rv">
  <div class="ph"><img src="{R()}media/{v['img']}" alt="{e(t('veh_alt', n=vn(v)))}" loading="lazy" decoding="async"></div>
  <div>
    <h3>{e(vn(v))}</h3>
    <p>{e(vd(v))}</p>
    <div class="amt">{eur(d['p'][v['pi']])}<small>{t('per_vehicle')}</small></div>
    <ul class="incl">
      <li>{t('incl1', pax=v['pax'], bags=v['bags'])}</li>
      <li>{t('incl2')}</li>
      <li>{t('incl3')}</li>
    </ul>
    <a class="btn" href="#reserva" data-pick data-pax="2">{t('book_this')}</a>
  </div>
</div>""")
    return "\n".join(out)

def org():
    return {"@context":"https://schema.org","@type":"LocalBusiness","@id":f"{DOMAIN}/#empresa","name":"North Luxury Transfers",
            "description":t("org_desc"),
            "url":f"{DOMAIN}/","telephone":"+"+PHONE_WA,"email":EMAIL,"image":f"{DOMAIN}/media/og.jpg","priceRange":"€€€",
            "address":{"@type":"PostalAddress","addressLocality":"Alcúdia","addressRegion":"Illes Balears","addressCountry":"ES"},
            "areaServed":{"@type":"Place","name":"Mallorca"},"openingHours":"Mo-Su 00:00-23:59"}

def home_faq():
    return [(t(f"faq{i}_q"), t(f"faq{i}_a")) for i in range(1, 7)]

# foto, clave de sus textos en textos.py (svc1_t, svc1_p…) y si lleva a la reserva (True) o abre WhatsApp con un mensaje (False)
SERVICES = [("aeropuerto.jpg", "svc1", True), ("sa-calobra.jpg", "svc2", False), ("villa.jpg", "svc3", False), ("puerto.jpg", "svc4", False)]

# ------------------------------------------------------------------ PÁGINAS
def home():
    v = VEHICLES[0]
    r = R()
    cards = "\n".join(postcard(byid[k]) for k in HOME_CARDS)
    svcs = "\n".join(
        f'<a class="tile rv" href="{"#reserva" if book else wa(t(k + "_msg"))}"><div class="ph"><img src="{r}media/{f}" alt="{e(t(k + "_alt"))}" loading="lazy" decoding="async"></div><h3>{e(t(k + "_t"))}</h3><p>{e(t(k + "_p"))}</p></a>'
        for f, k, book in SERVICES)
    faq = home_faq()
    return head(t("home_title"), t("home_desc"), purl(None, L), [org(), faq_ld(faq)], alt=alts(None)) + f"""
{body_open('pollenca')}
{nav(None)}

<main id="contenido">
<section class="hero" id="top">
  <!-- Vídeo de portada: en móvil se carga media/hero.mp4 (vertical) y en pantallas grandes media/hero-hd.mp4.
       Mientras carga se ve media/hero.jpg (media/hero-m.jpg en móvil), puesta como fondo en css/site.css. -->
  <video id="hv" muted loop playsinline preload="auto" aria-hidden="true"><source src="{r}media/hero.mp4" type="video/mp4" media="(max-width: 860px)"><source src="{r}media/hero-hd.mp4" type="video/mp4"></video>
  <div class="cap">
    <h1>{t('hero_h1')}</h1>
    <p>{t('hero_p')}</p>
    <div class="acts"><a class="btn w" href="#reserva">{t('book_now')}</a><a class="btn ow" href="{wa(t('wa_msg'))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></div>
  </div>
  <button class="vtoggle" id="vt" type="button" hidden>{t('pause')}</button>
</section>

{booking(t('book_title'), t('book_lead_home'))}

<section class="band" id="servicios" style="padding-top:0">
  <div class="wrap">
    <div class="head"><h2>{t('svc_title')}</h2><p>{t('svc_lead')}</p></div>
    <div class="tiles">
{svcs}
    </div>
  </div>
</section>

<section class="band" id="destinos" style="padding-top:0">
  <div class="wrap">
    <div class="head"><h2>{t('dest_title')}</h2><p>{t('dest_lead')}</p></div>
    <div class="tiles t3">
{cards}
    </div>
    <h3 class="sub3">{t('all_from')}</h3>
    {all_dests()}
  </div>
</section>

<section class="band" id="vehiculo" style="padding-top:0">
  <div class="panel">
    <img src="{r}media/vclass-frontal.jpg" alt="{e(t('veh_front_alt'))}" loading="lazy" decoding="async">
    <div class="cap">
      <h2>{e(vn(v))}</h2>
      <p>{t('veh_p', pax=v['pax'])}</p>
      <a class="lnk" href="#reserva">{t('veh_link')}</a>
    </div>
  </div>
  <div class="wrap">
    <div class="gal">
      <figure><img src="{r}media/interior-asientos.jpg" alt="{e(t('gal1_alt'))}" loading="lazy" decoding="async"><figcaption>{t('gal1')}</figcaption></figure>
      <figure><img src="{r}media/vclass-ruta.jpg" alt="{e(t('gal2_alt'))}" loading="lazy" decoding="async"><figcaption>{t('gal2')}</figcaption></figure>
      <figure><img src="{r}media/vclass-noche.jpg" alt="{e(t('gal3_alt'))}" loading="lazy" decoding="async"><figcaption>{t('gal3')}</figcaption></figure>
      <figure><img src="{r}media/vclass-luces.jpg" alt="{e(t('gal4_alt'))}" loading="lazy" decoding="async"><figcaption>{t('gal4')}</figcaption></figure>
    </div>
    <ul class="specs">
      <li>{t('spec1', pax=v['pax'])}</li>
      <li>{t('spec2', bags=v['bags'])}</li>
      <li>{t('spec3')}</li>
      <li>{t('spec4')}</li>
      <li>{t('spec5')}</li>
      <li>{t('spec6')}</li>
      <li>{t('spec7')}</li>
    </ul>
  </div>
</section>

<!-- Sobre nosotros: texto de partida (us_title, us_lead, us_p y val… en textos.py). Cámbialo por la historia real de la empresa. -->
<section class="band" id="nosotros" style="padding-top:0">
  <div class="wrap us">
    <h2>{t('us_title')}</h2>
    <div>
      <p class="lead">{t('us_lead')}</p>
      <p>{t('us_p')}</p>
      <ul class="vals">
        <li><h3>{t('val1_h')}</h3><p>{t('val1_p')}</p></li>
        <li><h3>{t('val2_h')}</h3><p>{t('val2_p')}</p></li>
        <li><h3>{t('val3_h')}</h3><p>{t('val3_p')}</p></li>
      </ul>
    </div>
  </div>
</section>

{faq_html(faq).replace('class="band" id="faq"', 'class="band" id="faq" style="padding-top:0"')}
{cta(t('cta_home'))}
</main>
{footer(None)}
""" + scripts()

def dest_page(d):
    v = VEHICLES[0]
    n = dn(d)
    pct = int(RETURN_DISCOUNT * 100)
    faq = [
        (t("dfaq1_q", n=n), t("dfaq1_a", p=eur(d["lo"]), v=vn(v), pax=v["pax"])),
        (t("dfaq2_q", n=n), t("dfaq2_a", m=d["m"], km=d["km"])),
        (t("faq2_q"), t("dfaq3_a")),
        (t("dfaq4_q"), t("dfaq4_a")),
        (t("dfaq5_q", n=n), t("dfaq5_a", pct=pct)),
    ]
    url = purl(d, L)
    crumbs = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":t("crumb_home"),"item":purl(None, L)},
        {"@type":"ListItem","position":2,"name":t("crumb_route", n=n),"item":url}]}
    prices = [d["p"][x["pi"]] for x in VEHICLES]
    service = {"@context":"https://schema.org","@type":"Service","name":t("d_h1", n=n),
        "serviceType":t("svc_type"),"provider":{"@id":f"{DOMAIN}/#empresa"},"areaServed":{"@type":"Place","name":f"{n}, Mallorca"},
        "offers":{"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":str(min(prices)),"highPrice":str(max(prices)),"offerCount":str(len(prices))}}
    near = "".join(f"<li>{e(c)}</li>" for c in dtr(d, "cerca"))
    others = [x for x in DESTS if x["id"] != d["id"]]
    others.sort(key=lambda x: (x["zona"] != d["zona"], x["m"]))
    other_cards = "\n".join(postcard(x) for x in others[:3])
    return head(t("d_title", n=n, lo=d["lo"]), t("d_desc", n=n, m=d["m"], p=eur(d["lo"])), url,
                [org(), service, crumbs, faq_ld(faq)], og_title=t("d_og", n=n), alt=alts(d)) + f"""
{body_open(d['id'])}
{nav(d)}

<main id="contenido">
<section class="hero dest" id="top">
  <img src="{R()}{d['img']}" alt="{e(n)}, Mallorca" decoding="async" fetchpriority="high">
  <div class="cap">
    <h1>{e(t('d_h1', n=n))}</h1>
    <p>{t('d_hero_p', m=d['m'], p=eur(d['lo']))}</p>
    <div class="acts"><a class="btn w" href="#reserva">{t('book_now')}</a><a class="btn ow" href="{wa(t('wa_dest', n=n))}" target="_blank" rel="noopener">{WA_ICON}WhatsApp</a></div>
  </div>
</section>

<section class="band" id="precios">
  <div class="wrap">
    <ol class="crumbs"><li><a href="index.html">{t('crumb_home')}</a></li><li><a href="index.html#destinos">{t('crumb_transfers')}</a></li><li aria-current="page">{e(n)}</li></ol>
    <p class="lead">{e(dtr(d, 'intro'))}</p>
    <dl class="cols3" style="margin:44px 0 clamp(60px,9vw,104px)">
      <div class="rv"><dt>{t('dt_time')}</dt><dd>{d['m']} min</dd></div>
      <div class="rv"><dt>{t('dt_km')}</dt><dd>{d['km']} km</dd></div>
      <div class="rv"><dt>{t('dt_price')}</dt><dd>{t('from_p', p=eur(d['lo']))}</dd></div>
    </dl>
{offers(d)}
    <p class="note" style="margin-top:28px">{t('price_note', n=eur(NIGHT))}</p>
  </div>
</section>

{booking(t('book_title'), t('book_lead_dest')).replace('class="band routes"', 'class="band routes" style="padding-top:0"')}

<section class="band" style="padding-top:0">
  <div class="wrap about">
    <div class="txt">
      <h2>{e(t('d_h2', n=n))}</h2>
      <p>{e(dtr(d, 'body'))}</p>
      <p>{t('d_p2')}</p>
      <h3>{t('near')}</h3>
      <ul>{near}</ul>
    </div>
    <aside class="box" aria-label="{t('box_title')}">
      <h3>{t('box_title')}</h3>
      <dl>
        <div><dt>{t('f_from')}</dt><dd>{t('box_from')}</dd></div>
        <div><dt>{t('f_to')}</dt><dd>{e(n)}</dd></div>
        <div><dt>{t('box_route')}</dt><dd>{e(dtr(d, 'ruta'))}</dd></div>
        <div><dt>{t('box_time')}</dt><dd>{t('box_time_v', m=d['m'])}</dd></div>
        <div><dt>{t('box_km')}</dt><dd>{t('box_km_v', km=d['km'])}</dd></div>
        <div><dt>{t('box_wait')}</dt><dd>60 min</dd></div>
      </dl>
    </aside>
  </div>
</section>

{steps().replace('class="band" id="como"', 'class="band" id="como" style="padding-top:0"')}
{faq_html(faq).replace('class="band" id="faq"', 'class="band" id="faq" style="padding-top:0"')}

<section class="band" style="padding-top:0">
  <div class="wrap">
    <div class="head"><h2>{t('others_title')}</h2></div>
    <div class="tiles t3">
{other_cards}
    </div>
    {all_dests(d['id'])}
  </div>
</section>

{cta(t('cta_dest', n=n))}
</main>
{footer(d)}
""" + scripts()

# La página de "no encontrada" es una sola para toda la web: lleva los tres idiomas y enseña el de la dirección (/en/, /de/).
JS404 = "<script>(function(){var m=location.pathname.match(/^\\/(en|de)\\//);if(!m)return;document.documentElement.lang=m[1];document.querySelectorAll('.page404 [lang]').forEach(function(b){b.hidden=b.lang!==m[1]})})()</script>"

def page404():
    blocks = "".join(
        f'<div lang="{x}"{"" if x == "es" else " hidden"}><h1>{T["e404_h"][i]}</h1><p>{T["e404_p"][i]}</p><a class="btn" href="/{LANG[x]["dir"]}">{T["e404_b"][i]}</a></div>'
        for i, x in enumerate(LANGS))
    return head(t("e404_title"), t("e404_p"), f"{DOMAIN}/404.html", [org()], root="/").replace(
        '<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"') + f"""
<body class="plain">
<header class="top"><a class="logo" href="/">{LOGO}</a></header>
<main class="page404"><div class="wrap">{blocks}</div></main>
{JS404}
</body>
</html>
"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#000"/><path d="M22 44V20l20 24V20" fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="square" stroke-linejoin="miter"/></svg>\n'

# ------------------------------------------------------------------ ESCRIBIR
def jpeg_size(path):
    """Ancho y alto de un JPEG leyendo su cabecera (sin dependencias)."""
    b = path.read_bytes(); i = 2
    while i < len(b):
        if b[i] != 0xFF: i += 1; continue
        m = b[i + 1]
        if 0xC0 <= m <= 0xCF and m not in (0xC4, 0xC8, 0xCC):
            return int.from_bytes(b[i + 7:i + 9], "big"), int.from_bytes(b[i + 5:i + 7], "big")
        i += 2 + int.from_bytes(b[i + 2:i + 4], "big")
    return None

def sized(m):
    """Añade width y height a cada <img> para que la página no salte al cargar las fotos."""
    s = jpeg_size(OUT / m.group(1).replace("../", ""))
    return m.group(0) if not s else f'<img src="{m.group(1)}" width="{s[0]}" height="{s[1]}"'

def write(rel, text):
    f = OUT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    if rel.endswith(".html"):
        text = re.sub(r'<img src="((?:\.\./)?media/[^"]+\.jpg)"', sized, text)
    f.write_text(text, encoding="utf-8")

# Datos comunes a los tres idiomas (precios, mapa, contacto).
data = {"wa": PHONE_WA, "phoneLabel": PHONE_LABEL, "email": EMAIL, "night": NIGHT, "returnDiscount": RETURN_DISCOUNT,
        "island": MAPA["path"], "o": {"pmi": MAPA["places"]["pmi"], "port": MAPA["places"]["port"]},
        "vehicles": [{"n": v["n"], "pax": v["pax"], "pi": v["pi"]} for v in VEHICLES],
        "dests": [{k: d[k] for k in ("id", "n", "m", "km", "p", "x", "y", "lx", "ly", "a")} for d in DESTS]}
write("js/data.js", "/* Generado por build.py: no editar a mano */\nwindow.NLT=" + json.dumps(data, ensure_ascii=False) + ";\n")
write("media/favicon.svg", FAVICON)

urls = []
for L in LANGS:
    i = LANGS.index(L)
    # Textos del formulario y del mapa en este idioma.
    lang_js = {"lang": L, "locale": LANG[L]["locale"], "t": {k: v[i] for k, v in JS_T.items()},
               "n": {d["id"]: dn(d) for d in DESTS}, "v": [vn(v) for v in VEHICLES]}
    write(f"js/lang-{L}.js", "/* Generado por build.py: no editar a mano */\nwindow.NLT_L=" + json.dumps(lang_js, ensure_ascii=False) + ";\n")
    write(LANG[L]["dir"] + "index.html", home())
    urls.append(purl(None, L))
    for d in DESTS:
        write(LANG[L]["dir"] + dfile(d), dest_page(d))
        urls.append(purl(d, L))
L = "es"
write("404.html", page404())
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
print(f"OK: {len(urls) + 1} paginas en {OUT} ({', '.join(LANGS)})")
