import json


def importe_total(ventas: list[float]) -> float:
    return sum(ventas)


ventas = [13.5, 46.62]

total: str = importe_total(ventas)
print( "Total:",total )
