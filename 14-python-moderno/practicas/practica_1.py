"""Práctica 1: extraer un lote y filtrar importes con el operador walrus.

1. Implementa `extraer_lote(texto)`. Debe aceptar textos como `Lote AB-123`,
   devolver el número `123` con `:=` dentro de un `if` y devolver `None` si el
   texto no cumple el formato.
2. Implementa `importe_con_descuento(importe, descuento)` con `Decimal` y
   redondeo `ROUND_HALF_UP` a dos decimales.
3. Implementa `filtrar_por_importe(filas, limite)`. Cada fila tiene `producto`,
   `importe` y `descuento` como texto. Devuelve tuplas `(producto, total)` con
   los importes con descuento mayores que `limite`, calculando cada total una
   sola vez con `:=` en la comprensión.

Ejecuta desde la raíz del repositorio:

    uv run python 14-python-moderno/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import re
from decimal import ROUND_HALF_UP, Decimal


def extraer_lote(texto: str) -> int | None:
    """Devuelve el número de lote o None si el formato no coincide."""
    raise NotImplementedError("Completa extraer_lote con una expresión regular y :=")


def importe_con_descuento(importe: str, descuento: str) -> Decimal:
    """Devuelve el importe con descuento redondeado comercialmente."""
    raise NotImplementedError("Completa el cálculo con Decimal y ROUND_HALF_UP")


def filtrar_por_importe(filas: list[dict[str, str]], limite: str) -> list[tuple[str, Decimal]]:
    """Filtra las filas cuyo total con descuento supera el límite."""
    raise NotImplementedError("Completa la comprensión con := y compara con Decimal")


def comprobar(extraer, calcular, filtrar) -> None:
    assert extraer("Lote AB-123") == 123, "Debe extraer el número del lote"
    assert extraer("Lote AB-123 extra") is None, "Debe rechazar texto adicional"
    assert extraer("lote AB-123") is None, "El prefijo debe ser Lote con mayúscula"
    assert calcular("100.00", "0.10") == Decimal("90.00"), "El descuento es incorrecto"
    assert calcular("10.05", "0.10") == Decimal("9.05"), "Debe redondear hacia arriba en el empate"
    filas = [
        {"producto": "A", "importe": "100.00", "descuento": "0.10"},
        {"producto": "B", "importe": "50.00", "descuento": "0.20"},
        {"producto": "C", "importe": "200.00", "descuento": "0.50"},
    ]
    assert filtrar(filas, "80") == [
        ("A", Decimal("90.00")),
        ("C", Decimal("100.00")),
    ], "El filtro o los totales fallan"
    print("Práctica superada: walrus, Decimal y comprensiones")


if __name__ == "__main__":
    try:
        comprobar(extraer_lote, importe_con_descuento, filtrar_por_importe)
    except NotImplementedError as error:
        raise SystemExit(f"Falta resolver la práctica: {error}") from error
