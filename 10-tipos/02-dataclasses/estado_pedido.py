from dataclasses import dataclass
from enum import StrEnum


class Estado(StrEnum):
    PENDIENTE = "pendiente"
    ENVIADO = "enviado"
    ENTREGADO = "entregado"


@dataclass(frozen=True)
class Pedido:
    pedido_id: int
    estado: Estado


print("Correcto:", Pedido(54132, Estado("enviado")).estado)
print("Sin comprobar:", Pedido(54133, "enviad"))
try:
    Estado("enviad")
except ValueError as error:
    print("ValueError:", error)
