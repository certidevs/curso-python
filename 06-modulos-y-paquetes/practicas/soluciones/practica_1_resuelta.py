"""Solución de la práctica 1: paquete catalogo con __init__.py y __main__.py.

uv run python 06-modulos-y-paquetes/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import comprobar


def codigo_init() -> str:
    return '''"""Catálogo de productos de Brújula."""

from .calculos import contar_por_categoria
from .datos import leer_productos

__all__ = ["contar_por_categoria", "leer_productos"]
'''


def codigo_datos() -> str:
    return '''"""Lectura del catálogo de productos."""

import csv


def leer_productos(ruta):
    """Devuelve las filas del catálogo como lista de diccionarios."""
    with open(ruta, encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))
'''


def codigo_calculos() -> str:
    return '''"""Cálculos sobre el catálogo."""


def contar_por_categoria(productos):
    """Cuenta cuántos productos hay en cada categoría."""
    conteo = {}
    for producto in productos:
        categoria = producto["categoria"]
        conteo[categoria] = conteo.get(categoria, 0) + 1
    return conteo
'''


def codigo_main() -> str:
    return '''"""Enseña el número de productos por categoría."""

from .calculos import contar_por_categoria
from .datos import leer_productos


def main():
    productos = leer_productos("datos/productos.csv")
    conteo = contar_por_categoria(productos)
    for categoria in sorted(conteo):
        print(f"{categoria}: {conteo[categoria]}")


if __name__ == "__main__":
    main()
'''


if __name__ == "__main__":
    comprobar(codigo_init, codigo_datos, codigo_calculos, codigo_main)
