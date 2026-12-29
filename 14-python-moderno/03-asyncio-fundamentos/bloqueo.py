import asyncio
import time


def leer_albaran(pedido_id: int) -> str:
    time.sleep(1)
    return f"Albarán {pedido_id} leído"


async def consultar_con_bloqueo(ids: list[int]) -> list[str]:
    async def tarea(pid: int) -> str:
        time.sleep(1)
        return f"Pedido {pid}: enviado"

    async with asyncio.TaskGroup() as grupo:
        tareas = [grupo.create_task(tarea(pid)) for pid in ids]
    return [t.result() for t in tareas]


async def consultar_en_hilo(ids: list[int]) -> list[str]:
    async with asyncio.TaskGroup() as grupo:
        tareas = [grupo.create_task(asyncio.to_thread(leer_albaran, pid)) for pid in ids]
    return [t.result() for t in tareas]


async def main() -> None:
    ids = [54132, 54133, 54134]
    inicio = time.perf_counter()
    await consultar_con_bloqueo(ids)
    print(f"Con time.sleep (3 pedidos): {time.perf_counter() - inicio:.1f} s")

    inicio = time.perf_counter()
    res = await consultar_en_hilo(ids)
    print(f"Con to_thread (3 pedidos): {time.perf_counter() - inicio:.1f} s")
    print(res)


if __name__ == "__main__":
    asyncio.run(main())
