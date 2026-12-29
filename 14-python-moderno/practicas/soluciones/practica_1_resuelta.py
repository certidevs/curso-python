"""Solución de la práctica 1: walrus, Decimal y comprensiones."""

import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import comprobar  # noqa: E402


def extraer_lote(texto: str) -> int | None:
    if coincidencia := re.fullmatch(r"Lote [A-Z]{2}-(\d+)", texto):
        return int(coincidencia.group(1))
    return None


def importe_con_descuento(importe: str, descuento: str) -> Decimal:
    bruto = Decimal(importe)
    porcentaje = Decimal(descuento)
    return (bruto * (Decimal("1") - porcentaje)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def filtrar_por_importe(filas: list[dict[str, str]], limite: str) -> list[tuple[str, Decimal]]:
    return [
        (fila["producto"], total)
        for fila in filas
        if (total := importe_con_descuento(fila["importe"], fila["descuento"])) > Decimal(limite)
    ]


if __name__ == "__main__":
    comprobar(extraer_lote, importe_con_descuento, filtrar_por_importe)
