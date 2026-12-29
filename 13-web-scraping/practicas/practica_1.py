"""Práctica 1: extraer fichas limpias de un catálogo HTML.

Tienes un fragmento HTML con cuatro productos de Brújula. Uno está agotado,
otro no tiene precio y los enlaces son relativos. Usa Beautiful Soup para
quedarte solo con los productos disponibles, convertir sus precios a `float` y
completar cada dirección con `urljoin()`.

Ejecuta:

    uv run python 13-web-scraping/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

from urllib.parse import urljoin

from bs4 import BeautifulSoup

URL_BASE = "https://tienda.ejemplo/catalogo/index.html"

HTML_CATALOGO = """<!doctype html>
<html lang="es">
<body>
  <section id="catalogo">
    <article class="ficha oferta" data-id="101">
      <h2><a href="../fichas/101.html">Botas Aneto</a></h2>
      <p class="precio">129,90 €</p>
    </article>
    <article class="ficha agotado" data-id="102">
      <h2><a href="../fichas/102.html">Botas Teide</a></h2>
      <p class="precio">164,50 €</p>
    </article>
    <article class="ficha" data-id="103">
      <h2><a href="../fichas/103.html">Zapatillas Cares</a></h2>
    </article>
    <article class="ficha" data-id="108">
      <h2><a href="../fichas/108.html">Chaqueta de plumas Vallibierna</a></h2>
      <p class="precio">1.219,00 €</p>
    </article>
  </section>
</body>
</html>
"""


def limpiar_precio(texto: str | None) -> float | None:
    """Convierte `'1.219,00 €'` en `1219.0`. Devuelve `None` si `texto` es `None` o vacío."""
    raise NotImplementedError


def extraer_disponibles(html: str, url_base: str) -> list[dict]:
    """Devuelve una lista de diccionarios para cada `article.ficha` que no tenga la clase `agotado`.

    Cada diccionario tiene las claves:
    - `producto_id`: entero leído de `data-id`.
    - `producto`: texto limpio del enlace dentro de `h2`.
    - `url`: dirección absoluta construida con `urljoin(url_base, href)`.
    - `precio`: `float` limpio o `None` si falta `.precio`.
    - `en_oferta`: `True` si `"oferta"` está en las clases del `article`.
    """
    raise NotImplementedError


def extraer_siguiente(html: str, url_base: str) -> str | None:
    """Devuelve la URL absoluta del enlace `a[rel='next']`, o `None` si no existe."""
    raise NotImplementedError


if __name__ == "__main__":
    assert limpiar_precio("129,90 €") == 129.9
    assert limpiar_precio("1.219,00 €") == 1219.0
    assert limpiar_precio(None) is None
    assert limpiar_precio("   ") is None

    disponibles = extraer_disponibles(HTML_CATALOGO, URL_BASE)
    assert len(disponibles) == 3, f"Deben quedar 3 disponibles (no agotados), no {len(disponibles)}"

    assert disponibles[0] == {
        "producto_id": 101,
        "producto": "Botas Aneto",
        "url": "https://tienda.ejemplo/fichas/101.html",
        "precio": 129.9,
        "en_oferta": True,
    }
    assert disponibles[1] == {
        "producto_id": 103,
        "producto": "Zapatillas Cares",
        "url": "https://tienda.ejemplo/fichas/103.html",
        "precio": None,
        "en_oferta": False,
    }
    assert disponibles[2]["producto_id"] == 108
    assert disponibles[2]["precio"] == 1219.0
    assert disponibles[2]["en_oferta"] is False

    assert extraer_siguiente(HTML_CATALOGO, URL_BASE) is None
    con_next = '<a rel="next" href="pagina_2.html">Siguiente</a>'
    assert extraer_siguiente(con_next, URL_BASE) == "https://tienda.ejemplo/catalogo/pagina_2.html"

    print("Práctica superada: extracción y limpieza HTML correctas")
