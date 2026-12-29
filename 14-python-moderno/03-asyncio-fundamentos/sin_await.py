import asyncio


async def consultar_estado(pedido_id: int) -> str:
    await asyncio.sleep(1)
    return f"Pedido {pedido_id}: enviado"


async def main() -> None:
    resultado = consultar_estado(54132)
    print("Resultado:", resultado)


asyncio.run(main())
