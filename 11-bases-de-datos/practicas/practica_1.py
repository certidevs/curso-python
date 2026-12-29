"""Práctica 1: catálogo de Brújula en SQLite.

Crea la tabla `productos` en una conexión SQLite en memoria, carga los 36
artículos de `datos/productos.csv` con `executemany()` y responde a tres
preguntas de compras usando marcadores `?` y `sqlite3.Row`.

Ejecuta:

    uv run python 11-bases-de-datos/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import csv
import sqlite3
from pathlib import Path

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_productos() -> list[dict[str, str]]:
    """Lee `datos/productos.csv` como lista de diccionarios. Ya está hecho."""
    with (DATOS / "productos.csv").open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def crear_y_cargar_productos(conexion: sqlite3.Connection, productos: list[dict[str, str]]) -> int:
    """Crea la tabla `productos`, inserta todas las filas y devuelve cuántas entraron.

    Columnas: producto_id (INTEGER PRIMARY KEY), producto (TEXT),
    categoria (TEXT), precio (REAL) y coste (REAL).
    """
    raise NotImplementedError


def precio_medio_por_categoria(conexion: sqlite3.Connection) -> dict[str, float]:
    """Devuelve `{categoria: precio_medio}` redondeado a dos decimales."""
    raise NotImplementedError


def productos_con_mayor_margen(conexion: sqlite3.Connection, limite: int) -> list[dict[str, float | str]]:
    """Devuelve los `limite` productos con mayor `precio - coste`.

    Cada elemento es un diccionario con las claves `producto` y `margen`
    (redondeado a dos decimales), ordenados de mayor a menor margen.
    Usa `sqlite3.Row` y un marcador `?` para `limite`.
    """
    raise NotImplementedError


def contar_por_categoria_y_tope(conexion: sqlite3.Connection, categoria: str, precio_maximo: float) -> int:
    """Cuenta cuántos productos de `categoria` cuestan `precio_maximo` o menos."""
    raise NotImplementedError


if __name__ == "__main__":
    productos = leer_productos()
    assert len(productos) == 36

    conexion = sqlite3.connect(":memory:", autocommit=False)
    try:
        insertados = crear_y_cargar_productos(conexion, productos)
        assert insertados == 36, f"Esperaba 36 productos y entraron {insertados}"

        medias = precio_medio_por_categoria(conexion)
        assert len(medias) == 6, f"Hay 6 categorías, no {len(medias)}"
        assert medias["Electrónica"] == 164.97, f"Electrónica debe ser 164.97, no {medias['Electrónica']}"
        assert medias["Accesorios"] == 25.1, f"Accesorios debe ser 25.1, no {medias['Accesorios']}"

        top = productos_con_mayor_margen(conexion, 3)
        assert len(top) == 3
        assert top[0] == {"producto": "Tienda Cabrales 4P", "margen": 112.71}
        assert top[1] == {"producto": "Chaqueta de plumas Vallibierna", "margen": 109.5}
        assert top[2] == {"producto": "Chaqueta Posets", "margen": 93.08}

        assert contar_por_categoria_y_tope(conexion, "Calzado", 120.0) == 4
        assert contar_por_categoria_y_tope(conexion, "x' OR '1'='1", 999.0) == 0
    finally:
        conexion.close()

    print("Práctica superada: el catálogo de Brújula en SQLite cuadra")
