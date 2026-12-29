# Web Scraping de HTML

`crear_web.py` genera un catálogo paginado desde `datos/productos.csv` y un `robots.txt`; `catalogo.ipynb` recorre todas las páginas siguiendo `rel="next"` y guarda `catalogo.csv`.

```bash
uv run python 13-web-scraping/04-beautiful-soup-web-scraping-de-html/crear_web.py
uv run python -m http.server 8731 --bind 127.0.0.1 --directory 13-web-scraping/04-beautiful-soup-web-scraping-de-html/web
```

Con el servidor en marcha en otra terminal, ejecuta el cuaderno:

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 13-web-scraping/04-beautiful-soup-web-scraping-de-html/catalogo.ipynb > /dev/null
```
