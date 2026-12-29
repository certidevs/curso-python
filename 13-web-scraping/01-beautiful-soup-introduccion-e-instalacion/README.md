# Instalación de Beautiful Soup

`crear_web.py` genera una web local con `mapa.html` y `robots.txt`; `beautiful_soup.ipynb` lee `robots.txt`, pide la página con Requests, la analiza con Beautiful Soup y comprueba el error al acceder a una etiqueta ausente.

```bash
uv run python 13-web-scraping/01-beautiful-soup-introduccion-e-instalacion/crear_web.py
uv run python -m http.server 8731 --bind 127.0.0.1 --directory 13-web-scraping/01-beautiful-soup-introduccion-e-instalacion/web
```

Con el servidor en marcha en otra terminal, ejecuta el cuaderno:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 13-web-scraping/01-beautiful-soup-introduccion-e-instalacion/beautiful_soup.ipynb > /dev/null
```
