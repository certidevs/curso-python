from decimal import ROUND_HALF_UP, Decimal


def a_centimos(valor: Decimal) -> Decimal:
    return valor.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
