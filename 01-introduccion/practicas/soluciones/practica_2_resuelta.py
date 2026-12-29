"""Solución de la práctica 2: la semana por canal."""

from pathlib import Path

import pandas as pd

DATOS = Path(__file__).resolve().parents[3] / "datos"


def leer_ventas() -> pd.DataFrame:
    """Lee las ventas de la semana."""
    return pd.read_csv(DATOS / "ventas_semana.csv")


def resumen_canales(ventas: pd.DataFrame) -> dict:
    """Devuelve, por canal, pedidos distintos, importe, gasto medio por
    pedido y porcentaje del total, cada cifra redondeada a 2 decimales."""
    agrupado = ventas.groupby("canal").agg(
        pedidos=("pedido_id", "nunique"),
        importe=("importe", "sum"),
    )
    total = agrupado["importe"].sum()
    resumen = {}
    for canal, fila in agrupado.iterrows():
        resumen[canal] = {
            "pedidos": int(fila["pedidos"]),
            "importe": round(fila["importe"], 2),
            "por_pedido": round(fila["importe"] / fila["pedidos"], 2),
            "porcentaje": round(fila["importe"] / total * 100, 2),
        }
    return resumen


def canal_estrella(resumen: dict) -> str:
    """Devuelve el canal que más facturó."""
    return max(resumen, key=lambda canal: resumen[canal]["importe"])


if __name__ == "__main__":
    resumen = resumen_canales(leer_ventas())
    assert resumen["Web"] == {"pedidos": 50, "importe": 6773.89, "por_pedido": 135.48, "porcentaje": 77.71}, (
        f"La web no cuadra: {resumen['Web']}"
    )
    assert resumen["App"]["pedidos"] == 16 and resumen["App"]["importe"] == 1608.58
    assert resumen["Tienda"]["pedidos"] == 5 and resumen["Tienda"]["porcentaje"] == 3.83
    assert canal_estrella(resumen) == "Web", "La web es el canal grande"
    print("Práctica superada: la semana por canal")
