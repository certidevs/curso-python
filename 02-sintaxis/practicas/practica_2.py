"""Práctica 2: totales por canal con función y errores apartados.

Junta funciones, bucles y excepciones. Escribe una función que
calcule el importe con descuento y que levante ValueError si el
descuento no está entre 0 y 1. Después recorre las ventas de la
semana con un bucle: redondea cada importe a 2 decimales antes de
sumarlo, suma por canal y aparta las filas cuyo descuento no sea
válido, contándolas aparte. En la semana real no hay ninguna
apartada.

Ejecuta:

    uv run python 02-sintaxis/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def importe_con_descuento(unidades: int, precio: float, descuento: float) -> float:
    """Devuelve `unidades * precio * (1 - descuento)`. Levanta ValueError
    si el descuento no está entre 0 y 1."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def totales_por_canal(ventas: list[dict]) -> tuple[dict, int]:
    """Devuelve el importe por canal, redondeando cada fila a 2 decimales
    antes de sumarla, y el número de filas apartadas por descuento no
    válido."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    assert round(importe_con_descuento(2, 25.9, 0.1), 2) == 46.62
    try:
        importe_con_descuento(1, 10, 1.5)
    except ValueError:
        pass
    else:
        raise AssertionError("Un descuento de 1,5 debería apartar la fila")

    totales, apartadas = totales_por_canal(leer_ventas())
    assert totales == {"Web": 6773.89, "App": 1608.58, "Tienda": 334.09}, totales
    assert apartadas == 0, f"En la semana real no hay apartadas, hay {apartadas}"

    falsas = [
        {"canal": "Web", "unidades": 1, "precio": 10, "descuento": 2, "importe": 10},
        {"canal": "Web", "unidades": 1, "precio": 10, "descuento": 0, "importe": 10},
    ]
    totales, apartadas = totales_por_canal(falsas)
    assert totales == {"Web": 10} and apartadas == 1, (totales, apartadas)
    print("Práctica superada: totales por canal con errores apartados")
