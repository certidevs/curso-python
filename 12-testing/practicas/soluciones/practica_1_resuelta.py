"""Solución de la práctica 1: pruebas de una función de descuento."""

import unittest
from decimal import Decimal, ROUND_HALF_UP


def calcular_descuento(importe: Decimal, porcentaje: Decimal) -> Decimal:
    """Devuelve el importe después del descuento."""
    if importe < 0:
        raise ValueError("el importe no puede ser negativo")
    if not Decimal("0") <= porcentaje <= Decimal("1"):
        raise ValueError("el porcentaje debe estar entre 0 y 1")
    total = importe * (Decimal("1") - porcentaje)
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


class TestDescuento(unittest.TestCase):
    def test_casos_comunes(self) -> None:
        casos = [
            (Decimal("10.00"), Decimal("0.10"), Decimal("9.00")),
            (Decimal("20.00"), Decimal("0.25"), Decimal("15.00")),
            (Decimal("13.50"), Decimal("0.10"), Decimal("12.15")),
        ]
        for importe, porcentaje, esperado in casos:
            with self.subTest(importe=importe, porcentaje=porcentaje):
                self.assertEqual(calcular_descuento(importe, porcentaje), esperado)

    def test_rechaza_valores_invalidos(self) -> None:
        with self.assertRaises(ValueError):
            calcular_descuento(Decimal("-1.00"), Decimal("0.10"))
        for porcentaje in (Decimal("-0.01"), Decimal("1.01")):
            with self.subTest(porcentaje=porcentaje):
                with self.assertRaises(ValueError):
                    calcular_descuento(Decimal("10.00"), porcentaje)


if __name__ == "__main__":
    unittest.main()
