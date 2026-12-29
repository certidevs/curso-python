"""Solución de la práctica 1: type hints, Protocol y ty check.

uv run python 10-tipos/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import Canal, ResumenLinea, Tarifario, comprobar


class TarifarioEstandar:
    def descuento(self, canal: Canal) -> float:
        if canal == "App":
            return 0.05
        if canal == "Tienda":
            return 0.10
        return 0.0


def calcular_resumen(
    producto: str,
    canal: Canal,
    precio: float,
    unidades: int,
    tarifario: Tarifario,
) -> ResumenLinea:
    bruto = precio * unidades
    neto = round(bruto * (1 - tarifario.descuento(canal)), 2)
    return {"producto": producto, "canal": canal, "importe": neto}


if __name__ == "__main__":
    comprobar(TarifarioEstandar(), calcular_resumen, Path(__file__).resolve())
