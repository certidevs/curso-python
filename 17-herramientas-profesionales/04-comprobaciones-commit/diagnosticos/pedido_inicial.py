from decimal import Decimal


def importe_linea(precio: Decimal, unidades: int) -> Decimal:
    return precio * unidades
