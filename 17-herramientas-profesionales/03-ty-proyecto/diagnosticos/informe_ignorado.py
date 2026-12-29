def importe_total(ventas: list[float]) -> float:
    return sum(ventas)


def buscar_pedido(ventas: list[dict[str, object]], pedido_id: str) -> dict[str, object] | None:
    for venta in ventas:
        if venta["pedido_id"] == pedido_id:
            return venta
    return None


def resumen(ventas: list[dict[str, object]], pedido_id: str) -> None:
    total: str = importe_total([12.5, 30.0])  # ty: ignore[invalid-assignment]
    pedido = buscar_pedido(ventas, pedido_id)
    if pedido is None:
        print("Pedido no encontrado")
        return
    print(pedido["producto"])
    print(total)
