"""Solución de la práctica 2: selección, patrones y asyncio."""

import asyncio
import sys
from decimal import Decimal
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import comprobar  # noqa: E402


def seleccionar_pedidos(filas: list[dict[str, str]]) -> list[dict[str, object]]:
    return [
        {
            "tipo": "pedido",
            "id": int(fila["pedido_id"]),
            "canal": fila["canal"],
            "importe": str(importe),
        }
        for fila in filas
        if (importe := Decimal(fila["importe"])) >= Decimal("100")
    ]


def clasificar_pedido(pedido: object) -> str:
    match pedido:
        case {"tipo": "pedido", "id": pid, "importe": importe} if Decimal(importe) >= 100:
            return f"prioritario: {pid}"
        case {"tipo": "pedido", "id": pid}:
            return f"normal: {pid}"
        case {"tipo": "estado", "id": pid, "estado": "enviado" | "entregado" as estado}:
            return f"estado: {pid}: {estado}"
        case {"tipo": "devolucion", "id": pid, "productos": [primero, *_]}:
            return f"devolucion: {pid}: {primero}"
        case {"tipo": "devolucion", "id": pid, "productos": []}:
            return f"devolucion vacia: {pid}"
        case _:
            return "desconocido"


async def consultar_estados(ids: list[int]) -> list[str]:
    async def consultar(pid: int) -> str:
        await asyncio.sleep(0)
        return f"Pedido {pid}: enviado"

    async with asyncio.timeout(1):
        async with asyncio.TaskGroup() as grupo:
            tareas = [grupo.create_task(consultar(pid)) for pid in ids]
    return [tarea.result() for tarea in tareas]


if __name__ == "__main__":
    comprobar(seleccionar_pedidos, clasificar_pedido, consultar_estados)
