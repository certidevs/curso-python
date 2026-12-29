"""Reglas para ordenar y filtrar ventas."""

from decimal import Decimal


def ordenar_por_importe(ventas):
    """Devuelve primero las ventas de mayor importe."""
    return sorted(
        ventas,
        key=lambda venta: (-Decimal(venta["importe"]), venta["fecha"]),
    )


def por_categoria(ventas, categoria):
    """Filtra una categoría y ordena sus ventas por importe."""
    seleccionadas = [venta for venta in ventas if venta["categoria"] == categoria]
    return ordenar_por_importe(seleccionadas)
