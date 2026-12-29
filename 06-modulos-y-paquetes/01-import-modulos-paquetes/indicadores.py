"""Cálculos de las ventas de Brújula."""

from decimal import Decimal


def importe_venta(unidades: int, precio: Decimal, descuento: Decimal) -> Decimal:
    base = Decimal(unidades) * precio
    importe = base * (Decimal("1") - descuento)
    return importe.quantize(Decimal("0.01"))


def coste_envio(
    importe: Decimal,
    umbral: Decimal = Decimal("60"),
    tarifa: Decimal = Decimal("4.95"),
) -> Decimal:
    if importe >= umbral:
        return Decimal("0.00")
    return tarifa


if __name__ == "__main__":
    importe = importe_venta(2, Decimal("25.90"), Decimal("0.10"))
    print(importe)
    print(coste_envio(importe))
