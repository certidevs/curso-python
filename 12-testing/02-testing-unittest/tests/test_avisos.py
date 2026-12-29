import unittest
from decimal import Decimal
from unittest.mock import patch

from avisos import confirmar_pedido


class TestAvisos(unittest.TestCase):
    @patch("avisos.enviar_correo")
    def test_confirma_pedido_y_envia_correo(self, correo_falso) -> None:
        total = confirmar_pedido("ana@ejemplo.com", 54132, Decimal("89.70"))

        self.assertEqual(total, Decimal("89.70"))
        correo_falso.assert_called_once_with(
            "ana@ejemplo.com",
            "Pedido 54132",
            "Total: 89.70 €",
        )
