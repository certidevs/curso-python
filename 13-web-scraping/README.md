# Módulo 13. Web scraping con Beautiful Soup

Extracción ética de datos desde HTML, selectores CSS, paginación, sesiones autenticadas, Selenium y tablas con pandas.

| Lección | Carpeta | Orden para ejecutar |
|---|---|---|
| Instalación de Beautiful Soup 4 | [`01-beautiful-soup-introduccion-e-instalacion`](01-beautiful-soup-introduccion-e-instalacion/) | `uv run python 13-web-scraping/01-beautiful-soup-introduccion-e-instalacion/crear_web.py` y servidor local |
| Sintaxis general de Beautiful Soup | [`02-beautiful-soup-sintaxis-general`](02-beautiful-soup-sintaxis-general/) | `uv run jupyter nbconvert --to notebook --execute --stdout 13-web-scraping/02-beautiful-soup-sintaxis-general/arbol.ipynb > /dev/null` |
| Tipos de selectores | [`03-beautiful-soup-tipos-de-selectores`](03-beautiful-soup-tipos-de-selectores/) | `uv run jupyter nbconvert --to notebook --execute --stdout 13-web-scraping/03-beautiful-soup-tipos-de-selectores/selectores.ipynb > /dev/null` |
| Web Scraping de HTML | [`04-beautiful-soup-web-scraping-de-html`](04-beautiful-soup-web-scraping-de-html/) | `uv run python 13-web-scraping/04-beautiful-soup-web-scraping-de-html/crear_web.py` y servidor local |
| Autenticación y acceso a recursos protegidos | [`05-beautiful-soup-autenticacion-acceso-a-recursos-protegidos`](05-beautiful-soup-autenticacion-acceso-a-recursos-protegidos/) | Requiere internet (`httpbin.org`, `quotes.toscrape.com`, `dummyjson.com`) |
| Combinación de Selenium con Beautiful Soup | [`06-beautiful-soup-combinacion-selenium`](06-beautiful-soup-combinacion-selenium/) | Requiere internet y Google Chrome (salvo `sin_navegador.py` y `api_citas.py`, que solo necesitan red) |
| Web Scraping para ciencia de datos | [`07-web-scraping-para-ciencia-de-datos`](07-web-scraping-para-ciencia-de-datos/) | Requiere internet (`books.toscrape.com` y `archive-api.open-meteo.com`) y `lxml` |

Extras de este módulo:

- [`chuleta.md`](chuleta.md): tabla rápida de Beautiful Soup, selectores CSS, Requests, Selenium y limpieza con pandas.
- [`practicas/`](practicas/): dos prácticas nuevas que funcionan sin internet, con sus soluciones en `practicas/soluciones/`.
- [`plantillas/`](plantillas/): un cliente HTML reutilizable con `robots.txt`, `User-Agent`, reintentos y paginación.
