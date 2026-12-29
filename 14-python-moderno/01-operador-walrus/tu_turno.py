"""Cambia el límite de la comprensión y cuenta las líneas seleccionadas."""

import csv
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

with open(Path("datos/ventas_semana.csv"), encoding="utf-8") as fichero:
    ventas = list(csv.DictReader(fichero))


def con_iva(fila: dict[str, str]) -> Decimal:
    bruto = Decimal(fila["importe"])
    return (bruto * Decimal("1.21")).quantize(Decimal("0.01"), ROUND_HALF_UP)


caros = [(fila["producto"], total) for fila in ventas if (total := con_iva(fila)) > Decimal("200")]
for producto, total in caros:
    print(f"{producto}: {total} €")
print("Total de líneas:", len(caros))
