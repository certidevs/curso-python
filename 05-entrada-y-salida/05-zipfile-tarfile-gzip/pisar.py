import zipfile
from pathlib import Path

nota = Path("brujula/LEEME.txt")
nota.parent.mkdir(exist_ok=True)
nota.write_text("Mis notas de la reunión\n", encoding="utf-8")
print("Antes:  ", nota.read_text(encoding="utf-8").splitlines()[0])

with zipfile.ZipFile("datos/brujula.zip") as archivo:
    archivo.extractall()

print("Después:", nota.read_text(encoding="utf-8").splitlines()[0])
