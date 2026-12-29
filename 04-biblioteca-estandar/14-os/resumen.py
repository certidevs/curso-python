import csv
import os
import sys

try:
    with open(sys.argv[1], encoding="utf-8", newline="") as fichero:
        filas = list(csv.DictReader(fichero))
except FileNotFoundError:
    print(f"No existe el fichero {sys.argv[1]}", file=sys.stderr)
    sys.exit(1)

canal = os.environ.get("CANAL")
if canal:
    filas = [fila for fila in filas if fila["canal"] == canal]

total = sum([float(fila["importe"]) for fila in filas])
print(f"Total: {total:.2f} €")
