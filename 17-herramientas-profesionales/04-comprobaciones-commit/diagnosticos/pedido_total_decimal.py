from decimal import Decimal


def importe_linea(precio: Decimal, unidades: int) -> Decimal:
    return precio * unidades


total: Decimal = importe_linea(Decimal("18.90"), 2)
print("Total:", total)
