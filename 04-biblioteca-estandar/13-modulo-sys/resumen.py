import csv
import sys
from pathlib import Path

if len(sys.argv) != 2:
    print("Uso: python resumen.py <fichero.csv>", file=sys.stderr)
    sys.exit(2)

ruta = Path(sys.argv[1])
if not ruta.is_file():
    print(f"No existe el fichero {ruta}", file=sys.stderr)
    sys.exit(1)

total = 0.0
filas = 0

with open(ruta, encoding="utf-8", newline="") as fichero:
    for fila in csv.DictReader(fichero):
        total += float(fila["importe"])
        filas += 1

print(f"Filas: {filas}")
print(f"Total: {total:.2f} €")
