# Web de North Luxury Transfers

La web lista para subir está en la carpeta **`site/`**. Es una web estática: no necesita base de datos ni servidor especial.

## Qué contiene

- `index.html`: la portada.
- 12 páginas de destino, una por trayecto (por ejemplo `traslado-aeropuerto-palma-pollenca.html`). Cada una tiene su propio título, descripción para Google, precios, texto, preguntas frecuentes y datos estructurados.
- `sitemap.xml` y `robots.txt` para Google.
- `404.html`: la página de "no encontrada".
- `css/`, `js/`: estilos y funcionamiento.
- `media/`: aquí van tus fotos y vídeo (ver abajo).

## Antes de publicar: cambia los datos de ejemplo

Abre `build.py` y cambia las líneas de **AJUSTES** del principio:

- `DOMAIN`: tu dominio, por ejemplo `https://northluxurytransfers.com`.
- `PHONE_WA` y `PHONE_LABEL`: tu número de WhatsApp.
- `EMAIL` y `LICENCIA`.
- Los precios (`p`), los minutos (`m`) y los textos de cada destino, en la lista `DESTS`.

Después ejecuta en una terminal, dentro de esta carpeta:

```
python build.py
```

Así se regeneran todas las páginas con los datos nuevos. No edites los `.html` a mano, porque se sobrescriben.

## Fotos y vídeo

Pon estos archivos en `site/media/` con estos nombres exactos:

| Archivo | Dónde sale |
| --- | --- |
| `hero.mp4` (y opcional `hero.webm`) | Vídeo de la portada. Horizontal, de 10 a 20 segundos, sin sonido, menos de 8 MB. |
| `galeria-1.jpg` a `galeria-5.jpg` | Galería: montaña, interior, llegada al hotel, maletero y aeropuerto. Horizontales, unos 1600 px de ancho. |
| `og.jpg` | La imagen que aparece al compartir la web en WhatsApp o en redes. 1200 x 630 px. |
| `favicon.png` | El icono de la pestaña. 512 x 512 px. |

Mientras falte un archivo, se ve la ilustración en su lugar.

## Cómo se publica (GitHub Pages)

La web se publica sola en GitHub Pages cada vez que subes un cambio a la rama `main`. El archivo `.github/workflows/pages.yml` ejecuta `build.py` y publica la carpeta `site/`.

Configuración inicial, solo una vez, en GitHub:

1. Si tu cuenta es gratuita, el repositorio tiene que ser público: Settings > General > Danger Zone > Change visibility > Public.
2. Settings > Pages > Build and deployment > Source: **GitHub Actions**.
3. Pestaña Actions > "Publicar web" > Run workflow (o sube cualquier cambio).

La web queda en `https://rodrignzlzz.github.io/NorthLuxTransfers/`.

### Usar tu propio dominio

1. En Settings > Pages > Custom domain, escribe tu dominio (por ejemplo `northluxurytransfers.com`) y guarda.
2. En el panel de tu dominio, crea los registros DNS que indica GitHub: cuatro registros A a 185.199.108.153, 185.199.109.153, 185.199.110.153 y 185.199.111.153, y un CNAME de `www` a `rodrignzlzz.github.io`.
3. Cuando GitHub lo verifique, marca "Enforce HTTPS".
4. Comprueba que `DOMAIN` en `build.py` es ese mismo dominio.

## Después de publicar, para el SEO

1. Da de alta el dominio en Google Search Console y envía `https://tu-dominio/sitemap.xml`.
2. Crea o reclama la ficha de Google Business Profile de la empresa, con el mismo nombre, teléfono y dirección que en la web.
3. Pide reseñas a tus clientes en esa ficha.
