from decimal import Decimal


def importe_de(texto: str) -> Decimal:
    importe = Decimal(0)
    try:
        importe = Decimal(texto)
    finally:
        return importe


print("Importe:", importe_de("46.62"))
print("Importe:", importe_de("sin precio"))
