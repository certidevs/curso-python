"""Solución de la práctica 2: decorador y canalización de importes."""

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

    def decorador(funcion):
        @wraps(funcion)
        def envoltura(*args, **kwargs):
            registro.append(funcion.__name__)
            return funcion(*args, **kwargs)

        return envoltura

    return decorador


def total_web(filas, descuento):
    """Devuelve el total Web con descuento, redondeado a céntimos."""
    validas = filter(
        lambda fila: fila["canal"] == "Web" and Decimal(fila["importe"]) > 0,
        filas,
    )
    importes = map(lambda fila: Decimal(fila["importe"]), validas)
    aplicar = partial(con_descuento, descuento=descuento)
    total = reduce(
        lambda acumulado, importe: acumulado + aplicar(importe),
        importes,
        Decimal("0"),
    )
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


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
