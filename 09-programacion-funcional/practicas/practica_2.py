"""Práctica 2: combinar decoradores, aplicación parcial y reducciones.

Implementa `registrar` para crear un decorador que anote el nombre de cada
llamada y conserve los metadatos. Implementa `total_web` para filtrar las ventas
Web con importe positivo, aplicar el descuento y sumar los importes. No modifiques
`FILAS`.

Ejecuta desde la raíz del repositorio:

    uv run python 09-programacion-funcional/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py."""

from decimal import Decimal, ROUND_HALF_UP
from functools import partial, reduce, wraps

FILAS = [
    {"canal": "Web", "importe": "10.00"},
    {"canal": "App", "importe": "20.00"},
    {"canal": "Web", "importe": "0"},
    {"canal": "Web", "importe": "30.00"},
]


def con_descuento(importe, descuento):
    """Aplica un descuento a un importe."""
    return importe * (Decimal("1") - descuento)


def registrar(registro):
    """Devuelve un decorador que anota el nombre de cada llamada."""
    raise NotImplementedError("Completa registrar y vuelve a ejecutar la práctica")


def total_web(filas, descuento):
    """Devuelve el total Web con descuento, redondeado a céntimos."""
    raise NotImplementedError("Completa total_web y vuelve a ejecutar la práctica")


if __name__ == "__main__":
    llamadas = []

    @registrar(llamadas)
    def multiplicar(a, b):
        return a * b

    assert multiplicar(3, 4) == 12, "El decorador debe devolver el resultado"
    assert llamadas == ["multiplicar"], "Debe anotarse cada llamada"
    assert multiplicar.__name__ == "multiplicar", "Debe conservarse el nombre"
    antes = [dict(fila) for fila in FILAS]
    assert total_web(FILAS, Decimal("0.10")) == Decimal("36.00")
    assert FILAS == antes, "Las filas originales no deben cambiar"
    print("Práctica superada: decorador y canalización de importes")
