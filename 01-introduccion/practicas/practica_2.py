"""Práctica 2: la semana por canal.

Junta lo del módulo: leer el CSV, agrupar por canal y responder con
números. Para cada canal quieres los pedidos distintos, el importe,
el gasto medio por pedido y el porcentaje del total. La web es el
canal grande: 50 pedidos y 6.773,89 euros.

Ejecuta:

    uv run python 01-introduccion/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[2] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Lee las ventas de la semana."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def resumen_canales(ventas: pd.DataFrame) -> dict:
    """Devuelve, por canal, pedidos distintos, importe, gasto medio por
    pedido y porcentaje del total, cada cifra redondeada a 2 decimales."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def canal_estrella(resumen: dict) -> str:
    """Devuelve el canal que más facturó."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    resumen = resumen_canales(leer_ventas())
    assert resumen["Web"] == {"pedidos": 50, "importe": 6773.89, "por_pedido": 135.48, "porcentaje": 77.71}, (
        f"La web no cuadra: {resumen['Web']}"
    )
    assert resumen["App"]["pedidos"] == 16 and resumen["App"]["importe"] == 1608.58
    assert resumen["Tienda"]["pedidos"] == 5 and resumen["Tienda"]["porcentaje"] == 3.83
    assert canal_estrella(resumen) == "Web", "La web es el canal grande"
    print("Práctica superada: la semana por canal")
