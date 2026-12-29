# Plantillas del módulo 13

Pieza lista para copiar a un proyecto propio de extracción HTML:

- [`cliente_html.py`](cliente_html.py): cliente con `requests.Session`, cabecera `User-Agent`, caché de `robots.txt`, reintentos ante respuestas `5xx` o errores de red y recorrido de páginas con `rel="next"`.

Ejecuta sus autocomprobaciones sin internet con:

```bash
uv run python 13-web-scraping/plantillas/cliente_html.py
```
