from decimal import Decimal

from brujula_informe.pedido import importe_linea


def test_importe_linea() -> None:
    assert importe_linea(Decimal("18.90"), 2) == Decimal("37.80")


def test_importe_cero_unidades() -> None:
    assert importe_linea(Decimal("18.90"), 0) == Decimal("18.90")
