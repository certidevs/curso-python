from decimal import Decimal

from tienda.datos import leer_ventas
from tienda.reglas import por_categoria

ventas = leer_ventas()
accesorios = por_categoria(ventas, "Accesorios")
mayor = accesorios[0]
importe = Decimal(mayor["importe"])
print(f"{len(accesorios)} filas; mayor importe: {mayor['producto']} ({importe:.2f} €)")
