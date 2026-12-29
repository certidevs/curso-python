from decimal import Decimal


def importe_linea(precio: Decimal, unidades: int) -> Decimal:
    from brujula_informe.redondeo import a_centimos

    return a_centimos(precio * unidades)
