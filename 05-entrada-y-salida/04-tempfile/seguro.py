import tempfile
from pathlib import Path


def guardar(ruta, ventas):
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", dir=Path(ruta).parent, delete_on_close=False
    ) as temporal:
        for categoria, unidades in ventas:
            temporal.write(f"{categoria}: {int(unidades)}\n")
        temporal.close()
        Path(temporal.name).replace(ruta)


informe = Path("informe.txt")
informe.write_text("Informe anterior\n", encoding="utf-8")

try:
    guardar(informe, [("Calzado", "3"), ("Ropa", "5"), ("Accesorios", "dos")])
except ValueError as error:
    print("Fallo:", error)

print(informe.read_text(encoding="utf-8"), end="")
print([p.name for p in Path(".").glob("tmp*")])
