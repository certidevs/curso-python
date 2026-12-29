"""Solución de la práctica 2: totales por canal con función y errores apartados."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def leer_ventas() -> list[dict]:
    """Devuelve las ventas de la semana, una fila del fichero por diccionario."""
    return pd.read_csv(DATOS / "ventas_semana.csv").to_dict("records")


def importe_con_descuento(unidades: int, precio: float, descuento: float) -> float:
    """Devuelve `unidades * precio * (1 - descuento)`. Levanta ValueError
    si el descuento no está entre 0 y 1."""
    if not 0 <= descuento <= 1:
        raise ValueError("El descuento debe estar entre 0 y 1")
    return unidades * precio * (1 - descuento)


def totales_por_canal(ventas: list[dict]) -> tuple[dict, int]:
    """Devuelve el importe por canal, redondeando cada fila a 2 decimales
    antes de sumarla, y el número de filas apartadas por descuento no
    válido."""
    totales = {}
    apartadas = 0
    for venta in ventas:
        try:
            importe = importe_con_descuento(int(venta["unidades"]), float(venta["precio"]), float(venta["descuento"]))
        except ValueError:
            apartadas += 1
            continue
        totales[venta["canal"]] = totales.get(venta["canal"], 0) + round(importe, 2)
    return {canal: round(total, 2) for canal, total in totales.items()}, apartadas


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
