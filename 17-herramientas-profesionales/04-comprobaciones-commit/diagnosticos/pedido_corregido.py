from decimal import Decimal


def importe_linea(precio: Decimal, unidades: int) -> Decimal:
    return (precio * unidades).quantize(Decimal("0.01"))


total: Decimal = importe_linea(Decimal("18.90"), 2)
print("Total:", total)
