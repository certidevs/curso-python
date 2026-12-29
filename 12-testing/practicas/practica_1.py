"""Práctica 1: escribir pruebas de una función de descuento.

Implementa `calcular_descuento`. Debe validar que el importe no sea negativo y
que el porcentaje esté entre 0 y 1, y redondear el resultado a céntimos con
`ROUND_HALF_UP`. Las pruebas de `unittest` están al final.

Ejecuta desde la raíz del repositorio:

    uv run python 12-testing/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py."""

import unittest
from decimal import Decimal, ROUND_HALF_UP


def calcular_descuento(importe: Decimal, porcentaje: Decimal) -> Decimal:
    """Devuelve el importe después del descuento."""
    raise NotImplementedError("Completa calcular_descuento y vuelve a ejecutar la práctica")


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
