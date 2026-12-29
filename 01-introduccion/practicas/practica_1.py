"""Práctica 1: la semana en cifras.

La semana del 2 al 8 de junio deja 141 ventas y 8.716,56 euros. Con
pandas, como en la lección de la respuesta, devuelve el número de
filas, el importe total y la media por fila.

Ejecuta:

    uv run python 01-introduccion/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Lee las ventas de la semana."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def filas_y_total(ventas: pd.DataFrame) -> tuple[int, float]:
    """Devuelve el número de filas y el importe total redondeado a 2 decimales."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def media_por_fila(ventas: pd.DataFrame) -> float:
    """Devuelve el importe medio por fila redondeado a 2 decimales."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    ventas = leer_ventas()
    filas, total = filas_y_total(ventas)
    assert filas == 141, f"Deberían ser 141 filas, no {filas}"
    assert total == 8716.56, f"El total no cuadra: {total}"
    assert media_por_fila(ventas) == 61.82, "Revisa la media por fila"
    print("Práctica superada: la semana en cifras")
