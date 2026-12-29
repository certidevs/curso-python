import asyncio


async def consultar_estado(pedido_id: int) -> str:
    await asyncio.sleep(0.5)
    if pedido_id == 54133:
        raise ValueError(f"Pedido {pedido_id} sin respuesta")
    return f"Pedido {pedido_id}: enviado"


async def main() -> None:
    ids = [54132, 54133, 54134]
    try:
        async with asyncio.TaskGroup() as grupo:
            for pid in ids:
                grupo.create_task(consultar_estado(pid))
    except* ValueError as grupo_errores:
        for error in grupo_errores.exceptions:
            print("Error capturado:", error)


if __name__ == "__main__":
    asyncio.run(main())
