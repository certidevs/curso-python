from informe_tienda.informe import buscar_pedido, importe_total


def test_importe_total() -> None:
    assert importe_total([12.5, 30.0]) == 42.5


def test_buscar_pedido() -> None:
    ventas: list[dict[str, object]] = [{"pedido_id": "54132", "producto": "Mochila"}]
    assert buscar_pedido(ventas, "54132") == ventas[0]
    assert buscar_pedido(ventas, "otro") is None
