"""Solución de la práctica 1: la semana en cifras."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Lee las ventas de la semana."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def filas_y_total(ventas: pd.DataFrame) -> tuple[int, float]:
    """Devuelve el número de filas y el importe total redondeado a 2 decimales."""
    return len(ventas), round(ventas["importe"].sum(), 2)


def media_por_fila(ventas: pd.DataFrame) -> float:
    """Devuelve el importe medio por fila redondeado a 2 decimales."""
    return round(ventas["importe"].sum() / len(ventas), 2)


if __name__ == "__main__":
    ventas = leer_ventas()
    filas, total = filas_y_total(ventas)
    assert filas == 141, f"Deberían ser 141 filas, no {filas}"
    assert total == 8716.56, f"El total no cuadra: {total}"
    assert media_por_fila(ventas) == 61.82, "Revisa la media por fila"
    print("Práctica superada: la semana en cifras")
