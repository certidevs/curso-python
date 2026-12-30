"""Práctica 2: pedido web con líneas, envío y JSON.

Implementa las clases siguientes sin cambiar las comprobaciones:

1. `Producto` guarda `nombre` y un `precio` `Decimal` validado. Un precio
   negativo lanza `ValueError("El precio no puede ser negativo")`.
2. `Linea` guarda un `Producto` y unas `unidades` enteras. `importe()` devuelve
   el precio por las unidades.
3. `Pedido` guarda `numero` y `lineas`. Si no recibes líneas, crea una lista
   nueva para cada objeto. Añade `anadir(linea)`, `importe_total()`, `__len__`,
   `__iter__` y `__str__`.
4. `GuardableEnJson` aporta `a_json()`, que serializa `vars(self)` con
   `json.dumps`, `default=str` y `ensure_ascii=False`.
5. `PedidoWeb` hereda de `Pedido` y de `GuardableEnJson`. Recibe `gastos_envio`
   como texto o número y añade `total_cobrado()`, que suma el importe y el envío.

Ejecuta desde la raíz del repositorio:

    uv run python 08-objetos/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py."""

import json
from decimal import Decimal


class Producto:
    def __init__(self, nombre, precio):
        raise NotImplementedError("Completa el constructor de Producto")

    @property
    def precio(self):
        raise NotImplementedError("Completa la propiedad precio")

    @precio.setter
    def precio(self, nuevo_precio):
        raise NotImplementedError("Completa el setter de precio")


class Linea:
    def __init__(self, producto, unidades):
        raise NotImplementedError("Completa el constructor de Linea")

    def importe(self):
        raise NotImplementedError("Completa importe de Linea")


class Pedido:
    def __init__(self, numero, lineas=None):
        raise NotImplementedError("Completa el constructor de Pedido")

    def anadir(self, linea):
        raise NotImplementedError("Completa anadir")

    def importe_total(self):
        raise NotImplementedError("Completa importe_total")

    def __len__(self):
        raise NotImplementedError("Completa __len__")

    def __iter__(self):
        raise NotImplementedError("Completa __iter__")

    def __str__(self):
        raise NotImplementedError("Completa __str__")


class GuardableEnJson:
    def a_json(self):
        raise NotImplementedError("Completa a_json")


class PedidoWeb(Pedido, GuardableEnJson):
    def __init__(self, numero, lineas=None, gastos_envio="0.00"):
        raise NotImplementedError("Completa el constructor de PedidoWeb")

    def total_cobrado(self):
        raise NotImplementedError("Completa total_cobrado")


def comprobar(Producto, Linea, Pedido, GuardableEnJson, PedidoWeb) -> None:
    producto = Producto("Cantimplora Cinca", "18.90")
    linea = Linea(producto, "2")
    assert linea.importe() == Decimal("37.80"), "El importe de la línea es incorrecto"

    pedido = PedidoWeb(7001, [linea], "4.90")
    assert isinstance(pedido, Pedido), "PedidoWeb debe heredar de Pedido"
    assert isinstance(pedido, GuardableEnJson), "Falta el mixin de JSON"
    assert len(pedido) == 1, "len debe contar las líneas"
    assert list(pedido) == [linea], "El iterador debe recorrer las líneas"
    assert pedido.importe_total() == Decimal("37.80"), "El total del pedido es incorrecto"
    assert pedido.total_cobrado() == Decimal("42.70"), "Debe sumar el envío"
    assert str(pedido) == "Pedido 7001: 37.80 EUR", "La representación del pedido es incorrecta"

    datos = json.loads(pedido.a_json())
    assert datos["numero"] == 7001, "El JSON debe incluir el número"
    assert datos["gastos_envio"] == "4.90", "Decimal debe convertirse en texto"
    assert "lineas" in datos, "El JSON debe incluir las líneas"

    primero = Pedido(1)
    segundo = Pedido(2)
    primero.anadir(linea)
    assert len(primero) == 1, "Debe añadirse la línea al primer pedido"
    assert len(segundo) == 0, "Las listas de los pedidos no deben compartir datos"

    try:
        Producto("Producto inválido", "-0.01")
    except ValueError as error:
        assert str(error) == "El precio no puede ser negativo", "El mensaje debe explicar el error"
    else:
        raise AssertionError("Un precio negativo debe ser rechazado")

    print("Práctica superada: pedido web con líneas, envío y JSON")


if __name__ == "__main__":
    comprobar(Producto, Linea, Pedido, GuardableEnJson, PedidoWeb)
