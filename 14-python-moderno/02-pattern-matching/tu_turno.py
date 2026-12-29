"""Añade el estado cancelado y comprueba también un estado desconocido."""

from dataclasses import dataclass
from decimal import Decimal


@dataclass
class AvisoUrgente:
    pedido_id: int
    motivo: str


def atender_aviso(aviso: object) -> str:
    match aviso:
        case {"tipo": "pedido", "id": pid, "importe": importe} if Decimal(importe) >= 100:
            return f"Pedido prioritario {pid}: {importe} €"
        case {"tipo": "pedido", "id": pid, "canal": canal}:
            return f"Pedido {pid} por {canal}"
        case {"tipo": "estado", "id": pid, "estado": "enviado" | "entregado" as estado}:
            return f"Pedido {pid} pasa a {estado}"
        case {"tipo": "devolucion", "id": pid, "productos": [primero, *resto]}:
            return f"Devolución {pid}: {primero} (+{len(resto)} más)"
        case {"tipo": "devolucion", "id": pid, "productos": []}:
            return f"Devolución {pid} sin productos"
        case AvisoUrgente(pedido_id=pid, motivo=motivo):
            return f"Urgente {pid}: {motivo}"
        case {"tipo": "estado", "id": pid, "estado": "cancelado"}:
            return f"Pedido {pid} cancelado"
        case _:
            return f"Aviso sin reconocer: {aviso}"


for aviso in [
    {"tipo": "estado", "id": 54137, "estado": "cancelado"},
    {"tipo": "estado", "id": 54138, "estado": "pendiente"},
]:
    print(atender_aviso(aviso))
