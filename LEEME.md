# Web de North Luxury Transfers

La web lista para subir está en la carpeta **`site/`**. Es una web estática: no necesita base de datos ni servidor especial.

## Qué contiene

- `index.html`: la portada.
- `en/` y `de/`: la misma web en inglés y en alemán. Se cambia de idioma con las banderas de arriba.
- 12 páginas de destino, una por trayecto (por ejemplo `traslado-aeropuerto-palma-pollenca.html`). Cada una tiene su propio título, descripción para Google, precios, texto, preguntas frecuentes y datos estructurados.
- `sitemap.xml` y `robots.txt` para Google.
- `404.html`: la página de "no encontrada".
- `css/`, `js/`: estilos y funcionamiento.
- `media/`: aquí van tus fotos y vídeo (ver abajo).

## Antes de publicar: cambia los datos de ejemplo

Abre `build.py` y cambia las líneas de **AJUSTES** del principio:

- `DOMAIN`: tu dominio, por ejemplo `https://www.northluxtransfers.com`.
- `PHONE_WA` y `PHONE_LABEL`: tu número de WhatsApp (ya es el real).
- `EMAIL` y `LICENCIA`.
- Los precios (`p`), los minutos (`m`) y los textos en español de cada destino, en la lista `DESTS`.

Los demás textos de la web están en **`textos.py`**, cada frase en español, inglés y alemán, una al lado de otra. Si cambias una frase en español, cambia también su traducción. Las traducciones de los textos de cada destino están al final de ese archivo (`DEST_TR`).

Después ejecuta en una terminal, dentro de esta carpeta:

```
python build.py
```

Así se regeneran todas las páginas con los datos nuevos. No edites los `.html` a mano, porque se sobrescriben.

## Fotos y vídeo

Están en `site/media/`. Ahora son fotos y un vídeo de bancos de imágenes gratuitos (Unsplash y Pexels, de uso libre también comercial). Para poner los tuyos, guarda tu archivo con el mismo nombre y se cambia solo en la web.

| Archivo | Dónde sale |
| --- | --- |
| `hero.mp4`, `hero-hd.mp4` y `hero.jpg` | Vídeo de la portada (versión ligera para móvil y versión HD para pantallas grandes) y la imagen que se ve mientras carga. Horizontal y sin sonido. |
| `vclass-frontal.jpg` | Foto grande de la sección "Nuestro vehículo". |
| `vclass-luces.jpg`, `interior-asientos.jpg`, `vclass-lateral.jpg`, `vclass-puerta.jpg` | Las cuatro fotos pequeñas del vehículo. `vclass-lateral.jpg` sale también en las páginas de destino. |
| `aeropuerto.jpg`, `sa-calobra.jpg`, `villa.jpg`, `puerto.jpg` | Las cuatro tarjetas de servicios. |
| `destino-…jpg` | Una foto por destino (tarjetas y cabecera de cada página). |
| `tramuntana.jpg` | Fondo del bloque final de la portada (olivar con la Serra de Tramuntana). |
| `og.jpg` | La imagen que aparece al compartir la web en WhatsApp o en redes. 1200 x 630 px. |

Las fotos del vehículo son de una Mercedes parecida, no de la tuya: conviene cambiarlas por fotos reales en cuanto las tengas.

## El mapa y el texto "Sobre nosotros"

- El contorno de Mallorca y la posición de cada pueblo están en `mapa.json`. El contorno viene de OpenStreetMap, por eso debajo del mapa aparece el crédito "Mapa: © OpenStreetMap": hay que mantenerlo.
- El texto de la sección "Sobre nosotros" de la portada es un borrador neutro. Cámbialo por vuestra historia real en `textos.py` (busca `us_lead`), en los tres idiomas.

## Cómo se publica (GitHub Pages)

La web se publica sola en GitHub Pages cada vez que subes un cambio a la rama `main`. El archivo `.github/workflows/pages.yml` ejecuta `build.py` y publica la carpeta `site/`.

Configuración inicial, solo una vez, en GitHub:

1. Si tu cuenta es gratuita, el repositorio tiene que ser público: Settings > General > Danger Zone > Change visibility > Public.
2. Settings > Pages > Build and deployment > Source: **GitHub Actions**.
3. Pestaña Actions > "Publicar web" > Run workflow (o sube cualquier cambio).

La web queda en `https://rodrignzlzz.github.io/NorthLuxTransfers/`.

### Usar tu propio dominio

1. En Settings > Pages > Custom domain, escribe tu dominio (`www.northluxtransfers.com`) y guarda.
2. En el panel de tu dominio, crea los registros DNS que indica GitHub: cuatro registros A a 185.199.108.153, 185.199.109.153, 185.199.110.153 y 185.199.111.153, y un CNAME de `www` a `rodrignzlzz.github.io`.
3. Cuando GitHub lo verifique, marca "Enforce HTTPS".
4. Comprueba que `DOMAIN` en `build.py` es ese mismo dominio.

## Después de publicar, para el SEO

1. Da de alta el dominio en Google Search Console y envía `https://tu-dominio/sitemap.xml`.
2. Crea o reclama la ficha de Google Business Profile de la empresa, con el mismo nombre, teléfono y dirección que en la web.
3. Pide reseñas a tus clientes en esa ficha.
