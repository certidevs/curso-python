from pathlib import Path

informe = Path("informe.txt")
informe.write_text("Informe anterior\n", encoding="utf-8")

ventas = [("Calzado", "3"), ("Ropa", "5"), ("Accesorios", "dos")]
try:
    with open(informe, "w", encoding="utf-8") as salida:
        for categoria, unidades in ventas:
            salida.write(f"{categoria}: {int(unidades)}\n")
except ValueError as error:
    print("Fallo:", error)

print(informe.read_text(encoding="utf-8"), end="")
