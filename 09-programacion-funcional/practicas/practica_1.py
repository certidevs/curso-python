"""Práctica 1: ordenar un catálogo sin alterarlo.

Implementa `por_precio` para devolver una lista nueva ordenada de menor a mayor
importe y `mas_barato` para devolver la primera tupla más barata o `None` si la
lista está vacía. No modifiques `CATALOGO`.

Ejecuta desde la raíz del repositorio:

    uv run python 09-programacion-funcional/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py."""

from decimal import Decimal

CATALOGO = [
    ("Botas Teide", Decimal("164.50")),
    ("Mapa Pirineos", Decimal("13.50")),
    ("Gorro Abantos", Decimal("17.95")),
    ("Chaqueta Posets", Decimal("179.00")),
]


def por_precio(productos):
    """Devuelve los productos ordenados por importe ascendente."""
    raise NotImplementedError("Completa por_precio y vuelve a ejecutar la práctica")


def mas_barato(productos):
    """Devuelve la tupla más barata o None si no hay productos."""
    raise NotImplementedError("Completa mas_barato y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    antes = list(CATALOGO)
    assert por_precio(CATALOGO) == [
        ("Mapa Pirineos", Decimal("13.50")),
        ("Gorro Abantos", Decimal("17.95")),
        ("Botas Teide", Decimal("164.50")),
        ("Chaqueta Posets", Decimal("179.00")),
    ], "El catálogo debe ordenarse por importe"
    assert CATALOGO == antes, "La lista original no debe cambiar"
    assert mas_barato(CATALOGO) == ("Mapa Pirineos", Decimal("13.50"))
    assert mas_barato([]) is None, "Una lista vacía no tiene producto más barato"
    print("Práctica superada: ordenación sin mutar el catálogo")
