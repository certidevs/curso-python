"""Práctica 1: el envío y el tamaño de una venta.

Con if, elif y else, decide dos cosas de cada venta: si el envío es
gratis (recogida en tienda o importe de 60 euros o más) y cómo de
grande es (100 euros o más es grande, 50 o más es media y lo demás,
pequeña).

Ejecuta:

    uv run python 02-sintaxis/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py."""


def coste_envio(canal: str, importe: float) -> float:
    """Devuelve 0 si la recogida es en tienda o el importe es de 60 euros
    o más; en caso contrario, 4.95."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


def tamano_venta(importe: float) -> str:
    """Devuelve "grande" desde 100 euros, "media" desde 50 y "pequeña"
    por debajo."""
    raise NotImplementedError("Completa esta función y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    assert coste_envio("Tienda", 10) == 0, "La tienda siempre es gratis"
    assert coste_envio("Web", 60) == 0, "Desde 60 euros, gratis"
    assert coste_envio("App", 59.99) == 4.95, "Por debajo de 60 se cobra"
    assert coste_envio("Web", 13.5) == 4.95, "Una venta pequeña lleva envío"
    assert tamano_venta(100) == "grande" and tamano_venta(99.99) == "media"
    assert tamano_venta(50) == "media" and tamano_venta(49.99) == "pequeña"
    print("Práctica superada: el envío y el tamaño de una venta")
