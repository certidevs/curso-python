# Prácticas del módulo 13

Dos prácticas nuevas que funcionan sin internet:

| Práctica | Qué resuelve |
|---|---|
| `practica_1.py` | Analizar un catálogo HTML con Beautiful Soup: selectores CSS, clases múltiples, exclusión de agotados, enlaces relativos con `urljoin()`, precios con formato europeo y etiquetas ausentes |
| `practica_2.py` | Comprobar `robots.txt`, recorrer un catálogo paginado servido en HTTP local con `requests.Session` y `User-Agent`, extraer sus datos con Beautiful Soup y cruzarlos con `datos/productos.csv` en pandas |

El enunciado está al principio de cada fichero y las comprobaciones, al final. Rellena las funciones donde pone `raise NotImplementedError` y ejecuta:

```bash
uv run python 13-web-scraping/practicas/practica_1.py
uv run python 13-web-scraping/practicas/practica_2.py
```

Las soluciones están en `soluciones/`.
