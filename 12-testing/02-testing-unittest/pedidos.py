import csv
from decimal import Decimal
from pathlib import Path

ENVIO_GRATIS_DESDE = Decimal("60.00")
COSTE_ENVIO = Decimal("4.90")


def calcular_total(subtotal: Decimal) -> Decimal:
    if subtotal < 0:
        raise ValueError("el subtotal no puede ser negativo")
    if subtotal >= ENVIO_GRATIS_DESDE:
        return subtotal
    return subtotal + COSTE_ENVIO


def total_semana(ruta: Path) -> Decimal:
    with ruta.open(encoding="utf-8", newline="") as fichero:
        filas = csv.DictReader(fichero)
        return sum((Decimal(fila["importe"]) for fila in filas), Decimal("0"))
