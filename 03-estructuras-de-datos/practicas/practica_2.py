"""Práctica 2: claves de tupla, ciudades y productos caros.

Junta tuplas, conjuntos y comprensiones. Agrupa el importe por la
pareja canal y categoría, cuenta las ciudades distintas de cada
canal y lista los productos de la app con importe mayor de 50
euros. La pareja Web y Acampada factura 1.874,94 euros.

Ejecuta:

    uv run python 03-estructuras-de-datos/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def importe_por_clave(ventas: list[dict]) -> dict:
    """Devuelve el importe sumado por la tupla (canal, categoria),
    redondeado a 2 decimales."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def ciudades_por_canal(ventas: list[dict]) -> dict:
    """Devuelve, por canal, el conjunto de ciudades distintas."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def productos_app_caros(ventas: list[dict]) -> list:
    """Con una comprensión: los productos de la app con importe mayor de
    50 euros, en el orden en que aparecen."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    ventas = leer_ventas()
    importes = importe_por_clave(ventas)
    assert len(importes) == 16, f"Hay 16 parejas canal-categoría, no {len(importes)}"
    assert importes[("Web", "Acampada")] == 1874.94, "La pareja estrella"
    assert importes[("Tienda", "Mochilas")] == 59.9

    ciudades = ciudades_por_canal(ventas)
    assert len(ciudades["Web"]) == 10 and len(ciudades["App"]) == 5
    assert len(ciudades["Tienda"]) == 3, "La tienda vende en pocas ciudades"

    caros = productos_app_caros(ventas)
    assert len(caros) == 13, f"Son 13 productos, no {len(caros)}"
    assert caros[0] == "Forro polar Gredos", f"El primero es {caros[0]}"
    print("Práctica superada: claves de tupla, ciudades y productos caros")
