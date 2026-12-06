# North Luxury Transfers: guía para Claude

Web de una empresa de traslados privados en Mallorca (aeropuerto de Palma a hoteles y pueblos de la isla). Es una web estática en español, inglés y alemán, publicada con GitHub Pages en `https://www.northluxtransfers.com`.

El dueño del repositorio no es técnico: pide los cambios en lenguaje normal. Respóndele en español, sin jerga, y dile siempre qué has cambiado y dónde se ve.

## Cómo funciona

Las páginas no se escriben a mano: las genera `build.py` a partir de los datos y textos del propio repositorio.

```
python build.py
```

Solo necesita Python 3 (sin instalar nada más). Regenera las 40 páginas dentro de `site/`.

Para verla en local:

```
python -m http.server 8765 --directory site
```

y abrir `http://localhost:8765`.

## Estructura

| Ruta | Qué es |
| --- | --- |
| `build.py` | Generador. Al principio están los AJUSTES (dominio, WhatsApp, email, licencia), el vehículo (`VEHICLES`) y los destinos con precios y textos en español (`DESTS`). Más abajo, las plantillas HTML. |
| `textos.py` | Todos los textos de la web, cada uno como `(español, inglés, alemán)`. Al final, `VEH_TR` y `DEST_TR`: traducciones del vehículo y de cada destino. |
| `mapa.json` | Contorno de Mallorca y posición de los pueblos para el mapa de la portada. |
| `site/` | Lo que se publica. |
| `site/css/site.css` | Todos los estilos. Se edita a mano. |
| `site/js/site.js` | Funcionamiento (calculadora de precio, menú, vídeo). Se edita a mano. |
| `site/media/` | Fotos y vídeos. Se cambian a mano. |
| `site/*.html`, `site/en/`, `site/de/`, `site/404.html`, `site/sitemap.xml`, `site/robots.txt`, `site/js/data.js`, `site/js/lang-*.js`, `site/media/favicon.svg` | **Generados por `build.py`. No editarlos a mano: se sobrescriben.** |
| `.github/workflows/pages.yml` | Publicación automática. No tocar. |
| `LEEME.md` | Guía para personas (qué foto es cada archivo, alta en Google, etc.). |

## Dónde se cambia cada cosa

**Textos.** En `textos.py`. Cada clave tiene tres frases: español, inglés y alemán. Si cambias una, cambia las tres. Las palabras entre llaves (`{n}`, `{p}`, `{pax}`…) se rellenan solas: no las borres. Los textos largos de cada destino en español (`intro`, `body`…) están en `DESTS`, dentro de `build.py`, y sus traducciones en `DEST_TR`, al final de `textos.py`.

**Precios, teléfono, email, vehículo.** En `build.py`, bloque AJUSTES, `VEHICLES` y `DESTS`. En cada destino, `p` es una lista de tres precios y la web usa el que indica `pi` del vehículo. `m` son los minutos y `km` los kilómetros.

**Imágenes y vídeo.** En `site/media/`. Para cambiar una foto, guarda la nueva con el mismo nombre y tamaño parecido. La tabla de qué archivo sale en cada sitio está en `LEEME.md`. Si cambias el nombre de un archivo, cambia también su referencia en `build.py` y el texto alternativo (`*_alt`) en `textos.py`. El vídeo de portada son dos archivos, `hero-hd.mp4` (horizontal, ordenador) y `hero.mp4` (vertical, móvil), con sus imágenes de carga `hero.jpg` y `hero-m.jpg`.

**Colores y tipografía.** En `site/css/site.css`, bloque `:root` del principio: `--ink` (negro de títulos y botones), `--text`, `--mute` (gris de textos secundarios), `--line` (líneas), `--soft` (fondos claros), `--font` (tipografía, Hanken Grotesk de Google Fonts) y los radios de las esquinas. El diseño es blanco y negro, minimalista: cambia los valores ahí en vez de añadir colores sueltos por el archivo.

**Estructura de las páginas** (añadir o quitar una sección). En las plantillas de `build.py`: `home()` es la portada y `dest_page()` las páginas de destino.

Después de cualquier cambio en `build.py`, `textos.py` o `mapa.json`: ejecuta `python build.py`, revisa el resultado en local (ordenador y móvil, y al menos una página en inglés y otra en alemán) y sube juntos los archivos fuente y los generados.

## Cómo se publica

Un `git push` a la rama `main` publica la web sola, en uno o dos minutos. GitHub Actions ejecuta `python build.py` y sube la carpeta `site/`. No hay más pasos ni otra rama.

Para comprobar que ha salido: pestaña Actions del repositorio (flujo "Publicar web") y luego abrir la web.

## Qué no tocar

- **La configuración de Pages** (Settings > Pages): el origen es "GitHub Actions" y el dominio personalizado es `www.northluxtransfers.com`. Si se cambia, la web deja de verse en su dominio.
- **El archivo `CNAME`**: no existe y no hay que crearlo. Con este tipo de publicación el dominio se guarda en la configuración de Pages, no en un archivo. Si algún día aparece uno, no lo edites ni lo borres sin que el dueño lo pida.
- **`.github/workflows/pages.yml`** y **`site/.nojekyll`**: son los que hacen que la publicación funcione.
- **`DOMAIN` en `build.py`**: tiene que coincidir con el dominio real; de él salen el sitemap y las direcciones para Google.
- **Los nombres de las páginas** (`slug` de cada destino): son las direcciones que conoce Google. Cambiarlos rompe enlaces.
- **El crédito "Mapa: © OpenStreetMap"** bajo el mapa: es obligatorio por la licencia del contorno.
- **Los registros DNS del dominio**: se gestionan fuera de este repositorio, en el proveedor del dominio.

## A tener en cuenta

- El número de WhatsApp es real. Al probar la web, comprueba los enlaces mirando su dirección, sin abrir el chat ni enviar mensajes.
- Siguen siendo datos de ejemplo, marcados con `(EJEMPLO)` en `build.py`: el email, la licencia y los precios. El texto de "Sobre nosotros" (`us_lead` en `textos.py`) es un borrador.
- Las fotos del vehículo y el vídeo de portada son de banco de imágenes, no de la furgoneta real.
- No inventes reseñas, cifras ni datos de la empresa. Si falta un dato, pregúntalo.
- El repositorio es público: no subas claves, contraseñas ni datos personales.
