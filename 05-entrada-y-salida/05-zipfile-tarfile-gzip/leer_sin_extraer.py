import csv
import zipfile

with zipfile.ZipFile("datos/brujula.zip") as archivo:
    ruta = zipfile.Path(archivo, "brujula/datos/productos.csv")
    with ruta.open(encoding="utf-8", newline="") as fichero:
        productos = list(csv.DictReader(fichero))

print(len(productos), "productos")
print(productos[0]["producto"], productos[0]["precio"])
