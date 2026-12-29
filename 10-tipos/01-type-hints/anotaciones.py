from collections.abc import Callable
from typing import TypedDict

# Un alias da nombre a un tipo que se repite
type Carrito = dict[str, int]


class Pedido(TypedDict):
    pedido_id: str
    estado: str


def unidades(carrito: Carrito) -> int:
    return sum(carrito.values())


def saludar(nombre: str | None = None) -> None:
    print("Hola,", nombre or "cliente")


def aplicar(precios: list[float], descuento: Callable[[float], float]) -> list[float]:
    return [descuento(precio) for precio in precios]


def primero[T](elementos: list[T]) -> T:
    return elementos[0]


def describir(pedido: Pedido) -> str:
    return f"{pedido['pedido_id']}: {pedido['estado']}"


medidas: tuple[float, float] = (30.5, 21.0)
tallas: set[int] = {40, 41, 42}

print(unidades({"botas": 2, "mochila": 1}))
saludar()
print(aplicar([50.0, 80.0], lambda precio: precio * 0.9))
print(primero(["envío", "cobro"]), primero(sorted(tallas)))
print(medidas)
print(describir({"pedido_id": "P-1001", "estado": "Entregado"}))
