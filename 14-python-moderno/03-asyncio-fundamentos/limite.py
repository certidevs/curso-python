import asyncio


async def consulta_lenta(pedido_id: int) -> str:
    await asyncio.sleep(5)
    return f"Pedido {pedido_id}: enviado"


async def main() -> None:
    try:
        async with asyncio.timeout(1.0):
            print(await consulta_lenta(54132))
    except TimeoutError:
        print("Tiempo agotado para el pedido 54132")


if __name__ == "__main__":
    asyncio.run(main())
