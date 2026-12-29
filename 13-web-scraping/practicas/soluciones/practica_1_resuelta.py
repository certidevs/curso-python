"""Solución de la práctica 1: extraer fichas limpias de un catálogo HTML.

uv run python 13-web-scraping/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path
from urllib.parse import urljoin

from bs4 import BeautifulSoup

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from practica_1 import HTML_CATALOGO, URL_BASE


def limpiar_precio(texto: str | None) -> float | None:
    if texto is None:
        return None
    limpio = texto.replace("€", "").strip()
    if not limpio:
        return None
    return float(limpio.replace(".", "").replace(",", "."))


def extraer_disponibles(html: str, url_base: str) -> list[dict]:
    soup = BeautifulSoup(html, "html.parser")
    resultado = []
    for ficha in soup.select("article.ficha:not(.agotado)"):
        enlace = ficha.select_one("h2 a")
        etiqueta_precio = ficha.select_one(".precio")
        resultado.append(
            {
                "producto_id": int(ficha["data-id"]),
                "producto": enlace.get_text(strip=True),
                "url": urljoin(url_base, enlace["href"]),
                "precio": limpiar_precio(etiqueta_precio.get_text(strip=True) if etiqueta_precio else None),
                "en_oferta": "oferta" in ficha.get("class", []),
            }
        )
    return resultado


def extraer_siguiente(html: str, url_base: str) -> str | None:
    soup = BeautifulSoup(html, "html.parser")
    enlace = soup.select_one("a[rel='next']")
    if enlace is None or not enlace.get("href"):
        return None
    return urljoin(url_base, enlace["href"])


if __name__ == "__main__":
    assert limpiar_precio("129,90 €") == 129.9
    assert limpiar_precio("1.219,00 €") == 1219.0
    assert limpiar_precio(None) is None
    assert limpiar_precio("   ") is None

    disponibles = extraer_disponibles(HTML_CATALOGO, URL_BASE)
    assert len(disponibles) == 3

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
