import zipfile
from pathlib import Path

destino = Path("entrada")
destino.mkdir()

with zipfile.ZipFile("datos/brujula.zip") as archivo:
    archivo.extractall(destino)

print(len(list(destino.rglob("*.csv"))), "CSV en", destino)
