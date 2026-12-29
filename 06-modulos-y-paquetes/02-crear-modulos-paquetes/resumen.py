from decimal import Decimal

from tienda.datos import leer_ventas

ventas = leer_ventas()
total = sum((Decimal(venta["importe"]) for venta in ventas), Decimal("0"))
print(f"{len(ventas)} líneas; importe total: {total:.2f} €")
