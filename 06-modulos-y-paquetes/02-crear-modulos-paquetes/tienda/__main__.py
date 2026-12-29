"""Muestra las cinco líneas de venta de mayor importe."""

from decimal import Decimal

from rich.console import Console
from rich.table import Table

from tienda.datos import leer_ventas
from tienda.reglas import ordenar_por_importe


def main():
    ventas = leer_ventas()
    tabla = Table(title=f"Cinco importes mayores de {len(ventas)} líneas")
    tabla.add_column("Pedido")
    tabla.add_column("Producto")
    tabla.add_column("Importe", justify="right")

    for venta in ordenar_por_importe(ventas)[:5]:
        importe = Decimal(venta["importe"])
        tabla.add_row(venta["pedido_id"], venta["producto"], f"{importe:.2f} €")

    Console().print(tabla)


if __name__ == "__main__":
    main()
