"""Práctica 2: consulta varios pedidos y prepara un informe JSON.

Enunciado: completa `consultar(cliente, ids, limite)` para pedir cada id con
`await cliente.get()` y `raise_for_status()`. Usa un semáforo para que haya
como máximo `limite` peticiones a la vez y `asyncio.gather` para conservar el
orden de `ids`. Cada resultado debe ser un diccionario con `id`, `estado` y
`error`: si falla la petición, `estado` vale None y `error` guarda el tipo de
excepción. No repitas peticiones. Las comprobaciones usan MockTransport.

Ejecuta `uv run python 15-apis/practicas/practica_2.py` desde la raíz.
La solución está en `soluciones/practica_2_resuelta.py`."""

import asyncio
import json

import httpx2


async def consultar(cliente: httpx2.AsyncClient, ids: list[str], limite: int = 2) -> list[dict]:
    """Devuelve un resultado por id, en el mismo orden que los recibió."""
    raise NotImplementedError("Completa consultar y vuelve a ejecutar la práctica")


async def principal() -> None:
    activas = 0
    maximo = 0

    async def almacen(peticion: httpx2.Request) -> httpx2.Response:
        nonlocal activas, maximo
        activas += 1
        maximo = max(maximo, activas)
        await asyncio.sleep(0.01)
        activas -= 1
        pedido_id = peticion.url.path.rsplit("/", 1)[-1]
        if pedido_id == "404":
            return httpx2.Response(404, json={"error": "No existe"})
        estado = "En camino" if pedido_id == "1" else "Entregado"
        return httpx2.Response(200, json={"estado": estado})

    transporte = httpx2.MockTransport(almacen)
    async with httpx2.AsyncClient(base_url="http://almacen", transport=transporte) as cliente:
        resultados = await consultar(cliente, ["1", "404", "2"], limite=2)

    assert resultados == [
        {"id": "1", "estado": "En camino", "error": None},
        {"id": "404", "estado": None, "error": "HTTPStatusError"},
        {"id": "2", "estado": "Entregado", "error": None},
    ]
    assert maximo == 2, "El semáforo debe dejar dos peticiones a la vez"
    print(json.dumps(resultados, ensure_ascii=False))


if __name__ == "__main__":
    asyncio.run(principal())
