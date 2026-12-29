"""Práctica 2: probar un resumen y un aviso sin enviar correos.

Implementa `resumen_tienda` para filtrar las ventas de Tienda con importe
positivo, aplicar el descuento y devolver el total redondeado. Implementa
`confirmar_pedido` para calcular ese total, llamar a `enviar_aviso` y devolverlo.
Las pruebas sustituyen el correo con `patch`.

Ejecuta desde la raíz del repositorio:

    uv run python 12-testing/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py."""

import unittest
from decimal import Decimal, ROUND_HALF_UP
from functools import partial, reduce
from unittest.mock import patch

FILAS = [
    {"canal": "Tienda", "importe": "20.00"},
    {"canal": "Web", "importe": "50.00"},
    {"canal": "Tienda", "importe": "0"},
    {"canal": "Tienda", "importe": "30.00"},
]


def enviar_aviso(destino: str, asunto: str, cuerpo: str) -> None:
    """Simula un servidor de correo que no está disponible en las pruebas."""
    raise ConnectionError("servidor de correo no disponible en pruebas")


def resumen_tienda(filas, descuento: Decimal) -> Decimal:
    """Devuelve el total de Tienda después del descuento."""
    raise NotImplementedError("Completa resumen_tienda y vuelve a ejecutar la práctica")


def confirmar_pedido(destino: str, filas, descuento: Decimal) -> Decimal:
    """Calcula el resumen y envía un aviso con el total."""
    raise NotImplementedError("Completa confirmar_pedido y vuelve a ejecutar la práctica")


class TestResumenTienda(unittest.TestCase):
    def test_filtra_aplica_descuento_y_no_muta(self) -> None:
        antes = [dict(fila) for fila in FILAS]
        casos = [(Decimal("0"), Decimal("50.00")), (Decimal("0.05"), Decimal("47.50"))]
        for descuento, esperado in casos:
            with self.subTest(descuento=descuento):
                self.assertEqual(resumen_tienda(FILAS, descuento), esperado)
        self.assertEqual(FILAS, antes)

    @patch(f"{__name__}.enviar_aviso")
    def test_confirmar_envia_el_resumen(self, aviso_falso) -> None:
        total = confirmar_pedido("ana@ejemplo.com", FILAS, Decimal("0.05"))
        self.assertEqual(total, Decimal("47.50"))
        aviso_falso.assert_called_once_with(
            "ana@ejemplo.com",
            "Resumen Tienda",
            "Total: 47.50 €",
        )


if __name__ == "__main__":
    unittest.main()
