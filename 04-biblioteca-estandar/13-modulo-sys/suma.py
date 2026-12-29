import csv
import sys

ruta = sys.argv[1]
total = 0.0
filas = 0

with open(ruta, encoding="utf-8", newline="") as fichero:
    for fila in csv.DictReader(fichero):
        total += float(fila["importe"])
        filas += 1

print(f"Filas: {filas}")
print(f"Total: {total:.2f} €")
