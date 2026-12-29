import asyncio


async def consultar_estado(pedido_id: int) -> str:
    if pedido_id == 54135:
        raise ValueError("sin conexión")
    await asyncio.sleep(0.5)
    return f"Pedido {pedido_id}: enviado"


async def main() -> None:
    ids = list(range(54132, 54142))
    tareas = []
    try:
        async with asyncio.TaskGroup() as grupo:
            tareas = [grupo.create_task(consultar_estado(pid)) for pid in ids]
    except* ValueError as grupo_errores:
        for error in grupo_errores.exceptions:
            print("Error capturado:", error)
    print(sum(tarea.cancelled() for tarea in tareas), "canceladas")


if __name__ == "__main__":
    asyncio.run(main())
