import csv
from decimal import Decimal
from pathlib import Path

filas = list(csv.DictReader(Path("datos/ventas_semana.csv").open(encoding="utf-8")))
total = sum(Decimal(fila["importe"]) for fila in filas)
print(f"Filas: {len(filas)}")
print(f"Pedidos: {len({fila['pedido_id'] for fila in filas})}")
print(f"Total: {total} €")

plantilla = t"Total de la semana: {total}"
print(plantilla.strings, plantilla.interpolations[0].value)
