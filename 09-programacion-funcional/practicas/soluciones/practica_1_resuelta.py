"""Solución de la práctica 1: ordenar un catálogo sin alterarlo."""

from decimal import Decimal

CATALOGO = [
    ("Botas Teide", Decimal("164.50")),
    ("Mapa Pirineos", Decimal("13.50")),
    ("Gorro Abantos", Decimal("17.95")),
    ("Chaqueta Posets", Decimal("179.00")),
]


def por_precio(productos):
    """Devuelve los productos ordenados por importe ascendente."""
    return sorted(productos, key=lambda producto: producto[1])


def mas_barato(productos):
    """Devuelve la tupla más barata o None si no hay productos."""
    return min(productos, key=lambda producto: producto[1], default=None)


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
