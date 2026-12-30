"""Solución de la práctica 2: pedido web con líneas, envío y JSON."""

import json
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import comprobar


class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self._precio = Decimal("0")
        self.precio = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, nuevo_precio):
        nuevo = Decimal(str(nuevo_precio))
        if nuevo < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = nuevo


class Linea:
    def __init__(self, producto, unidades):
        self.producto = producto
        self.unidades = int(unidades)

    def importe(self):
        return self.producto.precio * self.unidades


class Pedido:
    def __init__(self, numero, lineas=None):
        self.numero = numero
        self.lineas = [] if lineas is None else lineas

    def anadir(self, linea):
        self.lineas.append(linea)

    def importe_total(self):
        return sum((linea.importe() for linea in self.lineas), Decimal("0"))

    def __len__(self):
        return len(self.lineas)

    def __iter__(self):
        return iter(self.lineas)

    def __str__(self):
        return f"Pedido {self.numero}: {self.importe_total()} EUR"


class GuardableEnJson:
    def a_json(self):
        return json.dumps(vars(self), default=str, ensure_ascii=False)


class PedidoWeb(Pedido, GuardableEnJson):
    def __init__(self, numero, lineas=None, gastos_envio="0.00"):
        super().__init__(numero, lineas)
        self.gastos_envio = Decimal(str(gastos_envio))

    def total_cobrado(self):
        return self.importe_total() + self.gastos_envio


if __name__ == "__main__":
    comprobar(Producto, Linea, Pedido, GuardableEnJson, PedidoWeb)
