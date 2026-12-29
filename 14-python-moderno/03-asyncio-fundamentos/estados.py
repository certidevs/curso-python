import asyncio
import time


async def consultar_estado(pedido_id: int) -> str:
    await asyncio.sleep(1)
    return f"Pedido {pedido_id}: enviado"


async def consultar_en_grupo(ids: list[int]) -> list[str]:
    async with asyncio.TaskGroup() as grupo:
        tareas = [grupo.create_task(consultar_estado(pid)) for pid in ids]
    return [tarea.result() for tarea in tareas]


async def consultar_en_serie(ids: list[int]) -> list[str]:
    return [await consultar_estado(pid) for pid in ids]


async def main() -> None:
    ids = list(range(54132, 54152))

    inicio = time.perf_counter()
    resultados = await consultar_en_grupo(ids)
    print(f"TaskGroup ({len(resultados)} pedidos): {time.perf_counter() - inicio:.1f} s")
    print("Primero:", resultados[0])
    print("Último:", resultados[-1])

    inicio = time.perf_counter()
    resultados = await consultar_en_serie(ids)
    print(f"En serie ({len(resultados)} pedidos): {time.perf_counter() - inicio:.1f} s")


if __name__ == "__main__":
    asyncio.run(main())
