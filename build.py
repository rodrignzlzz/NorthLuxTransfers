# -*- coding: utf-8 -*-
"""Genera la web estática de North Luxury Transfers en la carpeta site/.

Uso:  python build.py
Cambia los datos de abajo (teléfono, dominio, precios, textos) y vuelve a ejecutarlo.
"""
import json, html, datetime, pathlib

# ------------------------------------------------------------------ AJUSTES
DOMAIN = "https://www.northluxtransfers.com"      # sin barra final
PHONE_WA = "34600123456"                         # WhatsApp sin + ni espacios (EJEMPLO)
PHONE_LABEL = "+34 600 123 456"                   # como se muestra en la web (EJEMPLO)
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
eur = lambda n: f"{n:,}".replace(",", ".") + " €"
byid = {d["id"]: d for d in DESTS}
for d in DESTS:
    d["file"] = d["slug"] + ".html"
    d["url"] = f"{DOMAIN}/{d['file']}"
    d["lo"] = min(d["p"][v["pi"]] for v in VEHICLES)
    d["img"] = f"media/destino-{d['id']}.jpg"
MAXPAX = max(v["pax"] for v in VEHICLES)

# ------------------------------------------------------------------ ICONOS
def ico(path):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'

WA_ICON = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8.6 8.2c.2-.5.5-.5.8-.5h.6c.2 0 .4 0 .5.4l.7 1.7c.1.2 0 .4-.1.6l-.5.6c-.1.1-.2.3 0 .5.6 1 1.4 1.8 2.5 2.4.2.1.4.1.5-.1l.6-.7c.2-.2.3-.2.6-.1l1.6.8c.2.1.4.2.4.4 0 .4-.1 1-.6 1.4-.5.4-1.4.7-2.4.4-2.6-.8-4.6-3-5.3-5.3-.2-.8 0-1.6.1-1.9z" fill="currentColor"/></svg>'
I_ARROW = ico('<path d="M5 12h14M13 6l6 6-6 6"/>')
I_CLOCK = ico('<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>')
I_USER = ico('<circle cx="12" cy="8" r="4"/><path d="M4 21v-1a8 8 0 0 1 16 0v1"/>')
I_TAG = ico('<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1.3"/>')
I_CHECK = ico('<path d="M5 12.5l4.5 4.5L19 7"/>')
I_SEAT = ico('<path d="M7 4v9a2 2 0 0 0 2 2h7v5M7 9h7"/><path d="M5 20h14"/>')
I_BAG = ico('<rect x="5" y="8" width="14" height="12" rx="2"/><path d="M9 8V5h6v3M9 12v4M15 12v4"/>')
I_WIFI = ico('<path d="M3 9a14 14 0 0 1 18 0M6 12.5a9 9 0 0 1 12 0M9 16a4.5 4.5 0 0 1 6 0"/><circle cx="12" cy="19" r=".8"/>')
I_SNOW = ico('<path d="M12 3v18M4.2 7.5l15.6 9M19.8 7.5l-15.6 9"/>')
I_DROP = ico('<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/>')
I_CHILD = ico('<circle cx="12" cy="6" r="3"/><path d="M6 21v-5a6 6 0 0 1 12 0v5M9 21v-4M15 21v-4"/>')
I_PHONE = ico('<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>')

def wa(text=None):
    from urllib.parse import quote
    return f"https://wa.me/{PHONE_WA}" + (f"?text={quote(text)}" if text else "")

# ------------------------------------------------------------------ PIEZAS
def head(title, desc, url, ld, og_title=None):
    lds = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0b0b0c">
<meta property="og:type" content="website">
<meta property="og:site_name" content="North Luxury Transfers">
<meta property="og:title" content="{e(og_title or title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/media/og.jpg">
<meta property="og:locale" content="es_ES">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="media/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
{lds}
</head>"""

LOGO = '<span class="mk" aria-hidden="true">N</span><span><b>NORTH LUXURY</b><small>TRANSFERS · MALLORCA</small></span>'

def nav(home):
    pre = "" if home else "index.html"
    return f"""<nav class="nav" id="nav" aria-label="Principal">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="North Luxury Transfers, inicio">{LOGO}</a>
    <ul id="menu">
      <li><a href="{pre}#servicios">Servicios</a></li>
      <li><a href="{pre}#vehiculo">Clase V</a></li>
      <li><a href="{pre}#destinos">Destinos</a></li>
      <li><a href="#faq">Preguntas</a></li>
      <li><a href="{wa()}">{PHONE_LABEL}</a></li>
    </ul>
    <a class="btn line" href="#reserva">Reservar</a>
    <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menú"><span></span><span></span><span></span></button>
  </div>
</nav>"""

def booking(title, lead, paper=False):
    return f"""<section class="band{' paper' if paper else ''} routes">
  <div class="wrap">
    <div class="head">
      <p class="eyebrow">Reserva</p>
      <h2>{title}</h2>
      <p class="lead">{lead}</p>
    </div>
    <div class="grid">
      <div class="fig"><svg id="map" class="map" viewBox="0 0 1010 800" preserveAspectRatio="xMidYMid meet" role="img" aria-label="Mapa de Mallorca con la ruta al destino elegido"></svg></div>
      <form class="quote" id="reserva" novalidate>
        <div class="row">
          <div class="f"><label for="from">Recogida</label><select id="from"><option value="pmi">Aeropuerto de Palma (PMI)</option><option value="port">Puerto de Palma (cruceros)</option></select></div>
          <div class="f"><label for="to">Destino</label><select id="to"></select></div>
        </div>
        <div class="row">
          <div class="f"><label for="date">Fecha</label><input id="date" type="date" required></div>
          <div class="f"><label for="time">Hora de llegada</label><input id="time" type="time" value="14:30" required></div>
        </div>
        <div class="row">
          <div class="f"><label id="paxl">Pasajeros</label>
            <div class="step" role="group" aria-labelledby="paxl"><button type="button" id="pm" aria-label="Quitar pasajero">−</button><output id="pax" aria-live="polite">2</output><button type="button" id="pp" aria-label="Añadir pasajero">+</button></div></div>
          <div class="f"><label for="flight">Nº de vuelo (opcional)</label><input id="flight" placeholder="Ej. VY3902" autocomplete="off"></div>
        </div>
        <div class="row"><div class="f"><label for="name">Nombre para el cartel</label><input id="name" placeholder="Nombre y apellido" autocomplete="name"></div></div>
        <div class="f"><label for="notes">Comentarios (sillas infantiles, golf, bicis)</label><textarea id="notes" rows="2" placeholder="Ej. una silla para un niño de 3 años"></textarea></div>
        <label class="chk"><input type="checkbox" id="ret"> Añadir vuelta al aeropuerto ({int(RETURN_DISCOUNT*100)} % de descuento)</label>
        <div class="total">
          <div><small id="tsub">Precio total, ida</small><div class="price" id="price">—</div></div>
          <div class="veh" id="veh"></div>
        </div>
        <a class="btn send" id="send" href="{wa()}" target="_blank" rel="noopener">{WA_ICON}Enviar solicitud por WhatsApp</a>
        <p class="note">Se abrirá WhatsApp con tu solicitud ya escrita. Pulsa enviar y te confirmamos la reserva por ese chat. <span id="extra"></span></p>
        <button type="button" class="linkbtn" id="copy">¿No se abre WhatsApp? Copiar el mensaje</button>
      </form>
    </div>
  </div>
</section>"""

def postcard(d):
    return f"""<a class="pc rv" href="{d['file']}"><img src="{d['img']}" alt="{e(d['n'])}, Mallorca" loading="lazy" decoding="async"><div><h3>{e(d['n'])}</h3><p><span>{d['m']} min desde el aeropuerto</span><b>desde {eur(d['lo'])}</b></p></div></a>"""

def all_dests(exclude=None):
    zones = ["Norte", "Oeste", "Palma", "Este", "Sur"]
    items = [d for z in zones for d in DESTS if d["zona"] == z and d["id"] != exclude]
    return '<ul class="alld">' + "".join(f'<li><a href="{d["file"]}">Aeropuerto → {e(d["n"])}<span>desde {eur(d["lo"])}</span></a></li>' for d in items) + "</ul>"

def steps(paper=True):
    return f"""<section class="band{' paper' if paper else ''}" id="como">
  <div class="wrap">
    <div class="head"><p class="eyebrow">Cómo funciona</p><h2>Reserva en tres pasos</h2></div>
    <ol class="steps">
      <li class="rv"><h3>Envía tu solicitud</h3><p>Elige destino, fecha y pasajeros y pulsa el botón de WhatsApp. El mensaje se escribe solo.</p></li>
      <li class="rv"><h3>Te confirmamos por WhatsApp</h3><p>Revisamos la disponibilidad y te confirmamos la reserva con el nombre y el teléfono de tu chófer.</p></li>
      <li class="rv"><h3>Te recibimos en llegadas</h3><p>Tu chófer te espera con un cartel con tu nombre, se ocupa de las maletas y te lleva directo a tu hotel.</p></li>
    </ol>
  </div>
</section>"""

def faq_html(items, paper=False):
    det = "\n".join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><p>{e(a)}</p></details>' for i, (q, a) in enumerate(items))
    return f"""<section class="band{' paper' if paper else ''}" id="faq">
  <div class="wrap faq">
    <div><p class="eyebrow">Dudas</p><h2>Preguntas frecuentes</h2><p class="note">Condiciones de ejemplo: ajústalas a las de tu empresa.</p></div>
    <div>
{det}
    </div>
  </div>
</section>"""

def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in items]}

def cta(title):
    return f"""<section class="band cta">
  <img src="media/carretera-formentor.jpg" alt="" loading="lazy" decoding="async">
  <div class="wrap">
    <p class="eyebrow">Reserva tu traslado</p>
    <h2>{e(title)}</h2>
    <p>Envía tu solicitud y te confirmamos por WhatsApp en minutos.</p>
    <div class="acts">
      <a class="btn" href="#reserva">Reservar traslado</a>
      <a class="btn ghost" href="{wa()}">{I_PHONE}{PHONE_LABEL}</a>
    </div>
  </div>
</section>"""

def footer():
    def col(z):
        return "".join(f'<li><a href="{d["file"]}">{e(d["n"])}</a></li>' for d in DESTS if d["zona"] in z)
    return f"""<footer>
  <div class="wrap">
    <div>
      <a class="logo" href="index.html">{LOGO}</a>
      <p class="fabout">Traslados privados de lujo en Mercedes Clase V desde el aeropuerto y el puerto de Palma al norte de Mallorca y a toda la isla.</p>
      <ul><li><a href="{wa()}">{PHONE_LABEL}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>WhatsApp 24 h</li></ul>
    </div>
    <div><h3>Norte de Mallorca</h3><ul>{col(["Norte"])}</ul></div>
    <div><h3>Oeste y Palma</h3><ul>{col(["Oeste","Palma"])}</ul></div>
    <div><h3>Este y Sur</h3><ul>{col(["Este","Sur"])}</ul></div>
  </div>
  <div class="legal"><span>© {datetime.date.today().year} North Luxury Transfers · {LICENCIA}</span><span>Teléfono, email, licencia y precios son de ejemplo.</span></div>
</footer>
<a class="fab" href="{wa('Hola, quiero información sobre un traslado en Mallorca.')}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{WA_ICON}</a>"""

def body_open(dest):
    return f'<body data-dest="{dest}">'

def scripts():
    return '<script src="js/data.js"></script>\n<script src="js/site.js"></script>\n</body>\n</html>\n'

def offers(d):
    out = []
    for v in VEHICLES:
        out.append(f"""<article class="offer rv">
  <img src="media/{v['img']}" alt="{e(v['n'])} negra con la puerta lateral abierta" loading="lazy" decoding="async">
  <div class="in">
    <p class="eyebrow">Aeropuerto → {e(d['n'])}</p>
    <h3>{e(v['n'])}</h3>
    <p>{e(v['d'])}</p>
    <div class="amt">{eur(d['p'][v['pi']])}<small>por vehículo, solo ida</small></div>
    <ul>
      <li>{I_CHECK}Hasta {v['pax']} pasajeros y {v['bags']} maletas</li>
      <li>{I_CHECK}Peajes y 60 minutos de espera incluidos</li>
      <li>{I_CHECK}Sillas infantiles sin coste</li>
    </ul>
    <a class="btn" href="#reserva" data-pick data-pax="2">Reservar por WhatsApp</a>
  </div>
</article>""")
    return "\n".join(out)

ORG = {"@context":"https://schema.org","@type":"LocalBusiness","@id":f"{DOMAIN}/#empresa","name":"North Luxury Transfers",
       "description":"Traslados privados de lujo con chófer en Mallorca desde el aeropuerto y el puerto de Palma.",
       "url":f"{DOMAIN}/","telephone":"+"+PHONE_WA,"email":EMAIL,"image":f"{DOMAIN}/media/og.jpg","priceRange":"€€€",
       "address":{"@type":"PostalAddress","addressLocality":"Alcúdia","addressRegion":"Illes Balears","addressCountry":"ES"},
       "areaServed":{"@type":"Place","name":"Mallorca"},"openingHours":"Mo-Su 00:00-23:59"}

HOME_FAQ = [
 ("¿Cómo se confirma la reserva?", "Al pulsar \"Enviar solicitud por WhatsApp\" se abre un chat con nosotros con todos los datos del traslado. Revisamos la disponibilidad y te confirmamos la reserva por ese mismo chat, normalmente en pocos minutos."),
 ("¿Qué pasa si mi vuelo se retrasa?", "Con tu número de vuelo seguimos la hora real de aterrizaje y el chófer ajusta la recogida. Los 60 minutos de espera gratis empiezan cuando aterriza el avión."),
 ("¿Dónde me espera el chófer?", "En la salida de llegadas del aeropuerto de Palma, planta 0, con un cartel con tu nombre. Recibirás su teléfono el día anterior."),
 ("¿Puedo cancelar o cambiar la reserva?", "Cancelación gratuita hasta 24 horas antes. Los cambios de hora o vuelo se hacen por WhatsApp sin coste."),
 ("¿Cómo se paga?", "Con tarjeta o en efectivo al chófer, o por enlace de pago al confirmar la reserva. El precio es el mismo."),
 ("¿Hacéis servicios por horas o excursiones?", "Sí. Chófer a disposición para cenas, bodas, golf o rutas por Formentor, Sa Calobra y Valldemossa."),
]

# foto, descripción de la foto, título, texto, enlace (#reserva o un mensaje de WhatsApp)
SERVICES = [
 ("aeropuerto.jpg", "Avión en la pista de un aeropuerto al atardecer", "Traslados al aeropuerto", "Recogida en llegadas con seguimiento de tu vuelo, a cualquier hora.", "#reserva"),
 ("sa-calobra.jpg", "Carretera de curvas de Sa Calobra, en la Serra de Tramuntana", "Excursiones y rutas", "Formentor, Sa Calobra o Valldemossa con chófer y a tu ritmo.", "Hola, quiero información sobre una excursión con chófer en Mallorca."),
 ("villa.jpg", "Villa moderna con palmeras", "Bodas y eventos", "Traslados de invitados a fincas, villas y restaurantes.", "Hola, quiero información sobre traslados para una boda o evento en Mallorca."),
 ("puerto.jpg", "Puerto con veleros y casas en la ladera", "Puertos y cruceros", "Te recogemos en el puerto de Palma, Port d'Andratx o Port de Sóller.", "Hola, quiero información sobre un traslado desde un puerto de Mallorca."),
]

# ------------------------------------------------------------------ PÁGINAS
def home():
    v = VEHICLES[0]
    cards = "\n".join(postcard(byid[k]) for k in HOME_CARDS)
    lo = min(d["lo"] for d in DESTS)
    svcs = "\n".join(
        f'<a class="svc rv" href="{h if h.startswith("#") else wa(h)}"><img src="media/{f}" alt="{e(alt)}" loading="lazy" decoding="async"><span class="arr">{I_ARROW}</span><div><h3>{e(t)}</h3><p>{e(p)}</p></div></a>'
        for f, alt, t, p, h in SERVICES)
    return head("Traslados privados de lujo en Mallorca | North Luxury Transfers",
                "Traslados privados de lujo en Mallorca: chófer y Mercedes Clase V desde el aeropuerto de Palma a Pollença, Alcúdia, Formentor y toda la isla. Precio cerrado y reserva por WhatsApp.",
                f"{DOMAIN}/", [ORG, faq_ld(HOME_FAQ)]) + f"""
{body_open('pollenca')}
{nav(True)}

<header class="hero" id="top">
  <!-- Vídeo de portada: media/hero.mp4. La imagen media/hero.jpg se ve mientras carga. -->
  <video id="hv" muted loop playsinline preload="auto" poster="media/hero.jpg" aria-hidden="true"><source src="media/hero.mp4" type="video/mp4"></video>
  <div class="shade"></div>
  <div class="wrap htext">
    <p class="eyebrow">Traslados privados en Mallorca</p>
    <h1>Tu chófer privado en <em>Mercedes Clase V</em></h1>
    <p class="sub">Te esperamos en el aeropuerto de Palma y te llevamos a Pollença, Alcúdia, Formentor o cualquier punto de la isla. Precio cerrado, sin colas y sin compartir vehículo.</p>
    <div class="acts">
      <a class="btn" href="#reserva">Reservar traslado</a>
      <a class="btn ghost" href="{wa()}">{WA_ICON}Escribir por WhatsApp</a>
    </div>
    <ul class="ticks"><li>Precio cerrado por vehículo</li><li>Seguimiento de tu vuelo</li><li>60 min de espera incluidos</li></ul>
  </div>
</header>

<div class="bar">
  <form id="mini">
    <div><label for="mto">¿A dónde vas?</label><select id="mto"></select></div>
    <div><label for="mdate">Fecha de llegada</label><input id="mdate" type="date"></div>
    <div><label for="mpax">Pasajeros</label><select id="mpax"></select></div>
    <button class="btn" type="submit">Ver precio y reservar</button>
    <p class="from" id="mfrom"></p>
  </form>
</div>

<section class="stats" aria-label="El servicio en cifras">
  <div class="wrap">
    <ul>
      <li><b><em data-count="{len(DESTS)}">{len(DESTS)}</em></b><span>destinos en toda la isla</span></li>
      <li><b><em data-count="{v['pax']}">{v['pax']}</em></b><span>pasajeros con su equipaje</span></li>
      <li><b><em data-count="60">60</em><i>min</i></b><span>de espera incluidos</span></li>
      <li><b><em data-count="24">24</em><i>h</i></b><span>todos los días del año</span></li>
    </ul>
  </div>
</section>

<section class="band" id="porque">
  <div class="wrap">
    <div class="head">
      <p class="eyebrow">Por qué elegirnos</p>
      <h2>Llegar a Mallorca sin preocuparte de nada</h2>
    </div>
    <div class="trio">
      <article class="feat rv"><div class="ic">{I_CLOCK}</div><h3>Puntualidad</h3><p>Seguimos tu vuelo en tiempo real. Si se adelanta o se retrasa, ajustamos la recogida sin coste.</p></article>
      <article class="feat rv"><div class="ic">{I_USER}</div><h3>Chófer profesional</h3><p>Te espera en llegadas con un cartel con tu nombre, se ocupa de las maletas y habla tu idioma.</p></article>
      <article class="feat rv"><div class="ic">{I_TAG}</div><h3>Precio cerrado</h3><p>Pagas por vehículo, no por persona. Peajes, equipaje y sillas infantiles están incluidos.</p></article>
    </div>
  </div>
</section>

<section class="band paper" id="servicios">
  <div class="wrap">
    <div class="head">
      <p class="eyebrow">Servicios</p>
      <h2>Todo lo que necesitas para moverte por la isla</h2>
    </div>
    <div class="svcs">
{svcs}
    </div>
  </div>
</section>

<section class="band dark" id="vehiculo">
  <div class="wrap">
    <div class="veh2">
      <div class="pic rv"><img src="media/vclass-frontal.jpg" alt="Frontal de una Mercedes negra con los faros encendidos al anochecer" loading="lazy" decoding="async"></div>
      <div>
        <p class="eyebrow">Nuestro vehículo</p>
        <h2>{e(v['n'])}</h2>
        <p class="lead" style="margin-top:16px">Un salón privado sobre ruedas: viajas con los tuyos, con espacio de sobra y sin paradas hasta la puerta de tu hotel.</p>
        <ul class="specs">
          <li>{I_USER}Hasta {v['pax']} pasajeros</li>
          <li>{I_BAG}{v['bags']} maletas grandes</li>
          <li>{I_SEAT}Asientos de piel</li>
          <li>{I_SNOW}Climatización por zonas</li>
          <li>{I_WIFI}Wifi y cargadores USB</li>
          <li>{I_DROP}Agua fría a bordo</li>
          <li>{I_CHILD}Sillas infantiles sin coste</li>
          <li>{I_CHECK}Revisada antes de cada servicio</li>
        </ul>
        <div class="tag">
          <p>Traslados desde<b>{eur(lo)}</b></p>
          <a class="btn" href="#reserva">Ver precio de mi traslado</a>
        </div>
      </div>
    </div>
    <div class="gal">
      <figure class="rv"><img src="media/vclass-luces.jpg" alt="Frontal de una Mercedes Clase V con las luces encendidas" loading="lazy" decoding="async"><figcaption>Recogidas a cualquier hora</figcaption></figure>
      <figure class="rv"><img src="media/interior-asientos.jpg" alt="Asientos de piel negra en el interior de una Mercedes Clase V" loading="lazy" decoding="async"><figcaption>Interior de piel</figcaption></figure>
      <figure class="rv"><img src="media/vclass-lateral.jpg" alt="Mercedes negra con la puerta lateral abierta" loading="lazy" decoding="async"><figcaption>Puerta lateral amplia</figcaption></figure>
      <figure class="rv"><img src="media/vclass-puerta.jpg" alt="Parte trasera de una Mercedes negra" loading="lazy" decoding="async"><figcaption>Maletero para todo el equipaje</figcaption></figure>
    </div>
  </div>
</section>

<section class="band" id="destinos">
  <div class="wrap">
    <div class="head">
      <p class="eyebrow">Destinos</p>
      <h2>El norte de la isla, a la puerta de tu hotel</h2>
      <p class="lead">Precio cerrado por vehículo desde el aeropuerto de Palma.</p>
    </div>
    <div class="cards">
{cards}
    </div>
    <h3 class="sub3">Todos los traslados desde el aeropuerto</h3>
    {all_dests()}
  </div>
</section>

{steps()}
{booking("Calcula tu traslado", "Precio por trayecto y vehículo, no por persona. Toca un destino en el mapa o elígelo en la lista.")}
{faq_html(HOME_FAQ, paper=True)}
{cta("Empieza las vacaciones en la puerta de llegadas")}
{footer()}
""" + scripts()

def dest_page(d):
    v = VEHICLES[0]
    faq = [
        (f"¿Cuánto cuesta un traslado del aeropuerto de Palma a {d['n']}?",
         f"El precio es por vehículo y trayecto: {eur(d['lo'])} en {v['n']}, para hasta {v['pax']} personas. Incluye equipaje, peajes y 60 minutos de espera."),
        (f"¿Cuánto se tarda del aeropuerto a {d['n']}?",
         f"Unos {d['m']} minutos para aproximadamente {d['km']} km, según el tráfico. Vamos directos, sin paradas ni otros pasajeros."),
        ("¿Qué pasa si mi vuelo se retrasa?",
         "Con tu número de vuelo seguimos la hora real de aterrizaje. Los 60 minutos de espera gratis empiezan cuando aterriza el avión."),
        ("¿Cómo reservo?",
         "Rellena el formulario y pulsa \"Enviar solicitud por WhatsApp\". Te confirmamos la reserva por ese mismo chat, normalmente en pocos minutos."),
        (f"¿Hacéis el trayecto de vuelta de {d['n']} al aeropuerto?",
         f"Sí, con el mismo precio. Si reservas ida y vuelta tienes un {int(RETURN_DISCOUNT*100)} % de descuento."),
    ]
    crumbs = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Inicio","item":f"{DOMAIN}/"},
        {"@type":"ListItem","position":2,"name":f"Aeropuerto de Palma a {d['n']}","item":d["url"]}]}
    prices = [d["p"][x["pi"]] for x in VEHICLES]
    service = {"@context":"https://schema.org","@type":"Service","name":f"Traslado privado del aeropuerto de Palma a {d['n']}",
        "serviceType":"Traslado privado con chófer","provider":{"@id":f"{DOMAIN}/#empresa"},"areaServed":{"@type":"Place","name":f"{d['n']}, Mallorca"},
        "offers":{"@type":"AggregateOffer","priceCurrency":"EUR","lowPrice":str(min(prices)),"highPrice":str(max(prices)),"offerCount":str(len(prices))}}
    title = f"Traslado aeropuerto de Palma a {d['n']} desde {d['lo']} € | North Luxury Transfers"
    desc = f"Traslado privado de lujo del aeropuerto de Palma a {d['n']} en Mercedes Clase V con chófer: unos {d['m']} minutos, precio cerrado desde {eur(d['lo'])} por vehículo. Reserva por WhatsApp."
    near = "".join(f"<li>{e(c)}</li>" for c in d["cerca"])
    others = [x for x in DESTS if x["id"] != d["id"]]
    others.sort(key=lambda x: (x["zona"] != d["zona"], x["m"]))
    other_cards = "\n".join(postcard(x) for x in others[:3])
    zona = "Palma de Mallorca" if d["zona"] == "Palma" else f"{d['zona']} de Mallorca"
    return head(title, desc, d["url"], [ORG, service, crumbs, faq_ld(faq)], og_title=f"Traslado aeropuerto de Palma a {d['n']}") + f"""
{body_open(d['id'])}
{nav(False)}

<header class="dhero" id="top">
  <img src="{d['img']}" alt="" decoding="async" fetchpriority="high">
  <div class="shade"></div>
  <div class="wrap in">
    <ol class="crumbs"><li><a href="index.html">Inicio</a></li><li><a href="index.html#destinos">Traslados</a></li><li aria-current="page">{e(d['n'])}</li></ol>
    <p class="eyebrow">Traslado privado · {e(zona)}</p>
    <h1>Del aeropuerto de Palma a <em>{e(d['n'])}</em></h1>
    <p class="sub">{e(d['intro'])}</p>
    <div class="acts">
      <a class="btn" href="#reserva">Reservar por WhatsApp</a>
      <a class="btn ghost" href="#precios">Ver precio</a>
    </div>
    <dl class="facts">
      <div><dt>Duración aproximada</dt><dd>{d['m']} min</dd></div>
      <div><dt>Distancia aproximada</dt><dd>{d['km']} km</dd></div>
      <div><dt>Precio por vehículo</dt><dd>desde {eur(d['lo'])}</dd></div>
    </dl>
  </div>
</header>

<section class="band" id="precios">
  <div class="wrap">
    <div class="head">
      <p class="eyebrow">Tarifa</p>
      <h2>Precio del aeropuerto a {e(d['n'])}</h2>
      <p class="lead">Precio cerrado por vehículo, no por persona. Suplemento nocturno de 22:00 a 06:00: +{NIGHT} €. Precios de ejemplo.</p>
    </div>
{offers(d)}
  </div>
</section>

{booking("Solicita tu traslado", "El destino ya está elegido. Completa la fecha, la hora y los pasajeros y envíanos la solicitud por WhatsApp.", paper=True)}

<section class="band">
  <div class="wrap about">
    <div class="txt">
      <p class="eyebrow">El trayecto</p>
      <h2>Del aeropuerto de Palma a {e(d['n'])}</h2>
      <p>{e(d['intro'])}</p>
      <p>{e(d['body'])}</p>
      <p>Tu chófer te espera en la salida de llegadas con un cartel con tu nombre, sigue tu vuelo por si se retrasa y te ayuda con el equipaje hasta la puerta.</p>
      <h3>Qué ver cerca</h3>
      <ul>{near}</ul>
    </div>
    <aside class="box" aria-label="Datos del trayecto">
      <h3>Datos del trayecto</h3>
      <dl>
        <div><dt>Recogida</dt><dd>Llegadas, aeropuerto PMI</dd></div>
        <div><dt>Destino</dt><dd>{e(d['n'])}</dd></div>
        <div><dt>Ruta habitual</dt><dd>{e(d['ruta'])}</dd></div>
        <div><dt>Duración</dt><dd>unos {d['m']} min</dd></div>
        <div><dt>Distancia</dt><dd>unos {d['km']} km</dd></div>
        <div><dt>Espera incluida</dt><dd>60 min</dd></div>
      </dl>
    </aside>
  </div>
</section>

{steps()}
{faq_html(faq)}

<section class="band paper">
  <div class="wrap">
    <div class="head"><p class="eyebrow">Más destinos</p><h2>Otros traslados desde el aeropuerto</h2></div>
    <div class="cards">
{other_cards}
    </div>
    {all_dests(d['id'])}
  </div>
</section>

{cta(f"Tu chófer a {d['n']} te espera al aterrizar")}
{footer()}
""" + scripts()

def page404():
    return head("Página no encontrada | North Luxury Transfers", "La página que buscas no existe.", f"{DOMAIN}/404.html", [ORG]).replace(
        '<link rel="canonical"', '<meta name="robots" content="noindex">\n<link rel="canonical"') + """
<body>
<main class="page404"><div class="wrap"><p class="eyebrow" style="color:var(--gold)">Error 404</p><h1>Esta página no existe</h1><p>Puede que el enlace haya cambiado. Vuelve al inicio o escríbenos por WhatsApp.</p><a class="btn" href="index.html">Ir al inicio</a></div></main>
</body>
</html>
"""

FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#0b0b0c"/><circle cx="32" cy="32" r="21" fill="none" stroke="#c9973f" stroke-width="3"/><path d="M24 42V22l16 20V22" fill="none" stroke="#c9973f" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></svg>\n'

# ------------------------------------------------------------------ ESCRIBIR
def write(rel, text):
    f = OUT / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text, encoding="utf-8")

data = {"wa": PHONE_WA, "phoneLabel": PHONE_LABEL, "night": NIGHT, "returnDiscount": RETURN_DISCOUNT,
        "vehicles": [{"n": v["n"], "pax": v["pax"], "pi": v["pi"]} for v in VEHICLES],
        "dests": [{k: d[k] for k in ("id", "n", "m", "p", "x", "y", "lx", "ly", "a")} | {"slug": d["file"]} for d in DESTS]}
write("js/data.js", "/* Generado por build.py: no editar a mano */\nwindow.NLT=" + json.dumps(data, ensure_ascii=False) + ";\n")
write("media/favicon.svg", FAVICON)
write("index.html", home())
for d in DESTS:
    write(d["file"], dest_page(d))
write("404.html", page404())
urls = [f"{DOMAIN}/"] + [d["url"] for d in DESTS]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
print(f"OK: {2 + len(DESTS)} paginas en {OUT}")
