"""Funciones públicas del paquete tienda."""

from .datos import leer_ventas
from .reglas import ordenar_por_importe

__all__ = ["leer_ventas", "ordenar_por_importe"]
