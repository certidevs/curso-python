import csv


def importe_linea(unidades, precio, descuento):
    importe = unidades * precio - precio * descuento
    return importe


def total_semana(ruta):
    total = 0.0
    with open(ruta, encoding="utf-8", newline="") as fichero:
        for fila in csv.DictReader(fichero):
            unidades = int(fila["unidades"])
            precio = float(fila["precio"])
            descuento = float(fila["descuento"])
            total += importe_linea(unidades, precio, descuento)
    return total


total = total_semana("datos/ventas_semana.csv")
print(f"Total de la semana: {total:.2f} €")
