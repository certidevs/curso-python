# Web Scraping para ciencia de datos

`scraping_datos.ipynb`: convierte tablas HTML en `DataFrame` (manual y con `pd.read_html()`), recorre varias páginas de libros, limpia textos y precios y cruza reseñas y temperaturas con los datos de Brújula.

```bash
uv run jupyter nbconvert --to notebook --execute --stdout 13-web-scraping/07-web-scraping-para-ciencia-de-datos/scraping_datos.ipynb > /dev/null
```

Requiere conexión a internet (`books.toscrape.com` y `archive-api.open-meteo.com`) y el paquete `lxml`.
