"""Solución de la práctica 2: consulta concurrente con informe JSON."""

import asyncio
import json

import httpx2


async def consultar(cliente: httpx2.AsyncClient, ids: list[str], limite: int = 2) -> list[dict]:
    """Devuelve un resultado por id, en el mismo orden que los recibió."""
    if limite < 1:
        raise ValueError("limite tiene que ser 1 o más")
    turno = asyncio.Semaphore(limite)

    async def una_consulta(pedido_id: str) -> dict:
        async with turno:
            try:
                respuesta = await cliente.get(f"/pedidos/{pedido_id}")
                respuesta.raise_for_status()
                return {"id": pedido_id, "estado": respuesta.json()["estado"], "error": None}
            except httpx2.HTTPError as error:
                return {"id": pedido_id, "estado": None, "error": type(error).__name__}

    return await asyncio.gather(*(una_consulta(pedido_id) for pedido_id in ids))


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
