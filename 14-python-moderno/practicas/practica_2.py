"""Práctica 2: seleccionar pedidos, clasificarlos y consultar sus estados.

1. Implementa `seleccionar_pedidos(filas)`. Selecciona las filas con un importe
   de 100 euros o más y crea diccionarios con `tipo`, `id`, `canal` e `importe`.
   Usa `:=` en el filtro para no convertir dos veces el importe.
2. Implementa `clasificar_pedido(pedido)` con `match` y `case`:
   - Pedido de 100 euros o más: `prioritario: <id>`.
   - Otro pedido: `normal: <id>`.
   - Estado `enviado` o `entregado`: `estado: <id>: <estado>`.
   - Devolución con productos: `devolucion: <id>: <primer producto>`.
   - Devolución sin productos: `devolucion vacia: <id>`.
   - Cualquier otra forma: `desconocido`.
3. Implementa `consultar_estados(ids)` como una corrutina asíncrona. Usa
   `asyncio.TaskGroup` y `asyncio.timeout(1)` para consultar los identificadores
   a la vez y devuelve los textos `Pedido <id>: enviado` en el orden recibido.

Ejecuta desde la raíz del repositorio:

    uv run python 14-python-moderno/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import asyncio
from decimal import Decimal


def seleccionar_pedidos(filas: list[dict[str, str]]) -> list[dict[str, object]]:
    """Selecciona y transforma las filas de pedidos de importe alto."""
    raise NotImplementedError("Completa el filtro con := y la transformación de cada fila")


def clasificar_pedido(pedido: object) -> str:
    """Clasifica la forma del pedido con patrones estructurales."""
    raise NotImplementedError("Completa los casos de match para cada forma")


async def consultar_estados(ids: list[int]) -> list[str]:
    """Consulta los estados a la vez y conserva el orden de ids."""
    raise NotImplementedError("Crea las tareas con TaskGroup dentro de asyncio.timeout")


def comprobar(seleccionar, clasificar, consultar) -> None:
    filas = [
        {"pedido_id": "54132", "canal": "Tienda", "importe": "46.62"},
        {"pedido_id": "54133", "canal": "Web", "importe": "153.30"},
        {"pedido_id": "54134", "canal": "App", "importe": "100.00"},
    ]
    seleccionados = seleccionar(filas)
    assert [pedido["id"] for pedido in seleccionados] == [54133, 54134], (
        "Deben seleccionarse los importes desde 100 euros"
    )
    assert clasificar(seleccionados[0]) == "prioritario: 54133", "La guarda de prioridad falla"
    assert clasificar({"tipo": "pedido", "id": 1, "canal": "Tienda", "importe": "99.99"}) == "normal: 1", (
        "El pedido normal falla"
    )
    assert clasificar({"tipo": "estado", "id": 2, "estado": "enviado"}) == "estado: 2: enviado", "El estado falla"
    assert clasificar({"tipo": "devolucion", "id": 3, "productos": ["Botas", "Gorro"]}) == "devolucion: 3: Botas", (
        "La devolución con productos falla"
    )
    assert clasificar({"tipo": "devolucion", "id": 4, "productos": []}) == "devolucion vacia: 4", (
        "La devolución vacía falla"
    )
    assert clasificar({"tipo": "alerta"}) == "desconocido", "El caso por defecto falla"
    assert asyncio.run(consultar([54132, 54133])) == [
        "Pedido 54132: enviado",
        "Pedido 54133: enviado",
    ], "Las consultas asíncronas fallan"
    print("Práctica superada: selección, patrones y asyncio")


if __name__ == "__main__":
    try:
        comprobar(seleccionar_pedidos, clasificar_pedido, consultar_estados)
    except NotImplementedError as error:
        raise SystemExit(f"Falta resolver la práctica: {error}") from error
