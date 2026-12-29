import gzip
import shutil
from pathlib import Path

origen = Path("datos/ventas.csv")
with origen.open("rb") as entrada, gzip.open("ventas.csv.gz", "wb") as salida:
    shutil.copyfileobj(entrada, salida)

with gzip.open("ventas.csv.gz", "rt", encoding="utf-8") as fichero:
    print(fichero.readline().strip())

print(origen.stat().st_size, "bytes antes")
print(Path("ventas.csv.gz").stat().st_size < origen.stat().st_size / 10)
