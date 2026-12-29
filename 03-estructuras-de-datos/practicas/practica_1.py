"""Práctica 1: totales por categoría.

Con diccionarios y un bucle, suma el importe de cada categoría de
la semana con el patrón de get(). La categoría que más factura es
Acampada, con 2.065,85 euros.

Ejecuta:

    uv run python 03-estructuras-de-datos/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def total_por_categoria(ventas: list[dict]) -> dict:
    """Devuelve el importe sumado por categoría, redondeado a 2 decimales."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def mejor_categoria(totales: dict) -> str:
    """Devuelve la categoría que más facturó."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    totales = total_por_categoria(leer_ventas())
    assert len(totales) == 6, f"Hay 6 categorías, no {len(totales)}"
    assert totales["Acampada"] == 2065.85, f"Acampada no cuadra: {totales['Acampada']}"
    assert totales["Electrónica"] == 609.51, "Electrónica es la más baja"
    assert round(sum(totales.values()), 2) == 8716.56, "Las categorías suman el total"
    assert mejor_categoria(totales) == "Acampada", "Acampada es la que más factura"
    print("Práctica superada: totales por categoría")
