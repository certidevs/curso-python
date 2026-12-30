"""Solución de la práctica 1: ficha de producto con precio validado."""

import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import comprobar


class ProductoFicha:
    categoria = "General"

    def __init__(self, nombre, precio):
        self._nombre = nombre
        self._precio = Decimal("0")
        self.precio = precio

    @property
    def nombre(self):
        return self._nombre

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        nuevo = Decimal(str(nuevo_precio))
        if nuevo < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = nuevo

    def con_iva(self, porcentaje):
        return self.precio * (Decimal("1") + Decimal(str(porcentaje)))


if __name__ == "__main__":
    comprobar(ProductoFicha)
