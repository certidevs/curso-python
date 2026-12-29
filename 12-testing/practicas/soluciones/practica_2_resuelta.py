"""Solución de la práctica 2: resumen y aviso probados con un doble falso."""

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


def aplicar_descuento(importe: Decimal, descuento: Decimal) -> Decimal:
    """Aplica un descuento a un importe."""
    return importe * (Decimal("1") - descuento)


def resumen_tienda(filas, descuento: Decimal) -> Decimal:
    """Devuelve el total de Tienda después del descuento."""
    validas = filter(
        lambda fila: fila["canal"] == "Tienda" and Decimal(fila["importe"]) > 0,
        filas,
    )
    importes = map(lambda fila: Decimal(fila["importe"]), validas)
    aplicar = partial(aplicar_descuento, descuento=descuento)
    total = reduce(
        lambda acumulado, importe: acumulado + aplicar(importe),
        importes,
        Decimal("0"),
    )
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def confirmar_pedido(destino: str, filas, descuento: Decimal) -> Decimal:
    """Calcula el resumen y envía un aviso con el total."""
    total = resumen_tienda(filas, descuento)
    enviar_aviso(destino, "Resumen Tienda", f"Total: {total:.2f} €")
    return total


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
