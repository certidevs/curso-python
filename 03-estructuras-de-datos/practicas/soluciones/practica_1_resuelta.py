"""Solución de la práctica 1: totales por categoría."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def total_por_categoria(ventas: list[dict]) -> dict:
    """Devuelve el importe sumado por categoría, redondeado a 2 decimales."""
    totales = {}
    for venta in ventas:
        categoria = venta["categoria"]
        totales[categoria] = totales.get(categoria, 0) + venta["importe"]
    return {categoria: round(importe, 2) for categoria, importe in totales.items()}


def mejor_categoria(totales: dict) -> str:
    """Devuelve la categoría que más facturó."""
    return max(totales, key=totales.get)


if __name__ == "__main__":
    totales = total_por_categoria(leer_ventas())
    assert len(totales) == 6, f"Hay 6 categorías, no {len(totales)}"
    assert totales["Acampada"] == 2065.85, f"Acampada no cuadra: {totales['Acampada']}"
    assert totales["Electrónica"] == 609.51, "Electrónica es la más baja"
    assert round(sum(totales.values()), 2) == 8716.56, "Las categorías suman el total"
    assert mejor_categoria(totales) == "Acampada", "Acampada es la que más factura"
    print("Práctica superada: totales por categoría")
