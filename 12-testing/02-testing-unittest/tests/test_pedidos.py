import shutil
import tempfile
import unittest
from decimal import Decimal
from pathlib import Path

from pedidos import calcular_total, total_semana


class TestPedidos(unittest.TestCase):
    def setUp(self) -> None:
        self.carpeta_tmp = Path(tempfile.mkdtemp())
        self.csv_prueba = self.carpeta_tmp / "ventas.csv"
        self.csv_prueba.write_text(
            "pedido_id,importe\n1,46.62\n2,13.50\n",
            encoding="utf-8",
        )

    def tearDown(self) -> None:
        shutil.rmtree(self.carpeta_tmp)

    def test_envio_en_pedido_pequeno(self) -> None:
        self.assertEqual(calcular_total(Decimal("46.62")), Decimal("51.52"))

    def test_envio_gratis_desde_sesenta(self) -> None:
        for subtotal in (Decimal("60.00"), Decimal("89.70")):
            with self.subTest(subtotal=subtotal):
                self.assertEqual(calcular_total(subtotal), subtotal)

    def test_rechaza_subtotal_negativo(self) -> None:
        with self.assertRaises(ValueError):
            calcular_total(Decimal("-1.00"))

    def test_total_semana_temporal(self) -> None:
        self.assertEqual(total_semana(self.csv_prueba), Decimal("60.12"))

    def test_total_semana_real(self) -> None:
        ruta = Path("datos/ventas_semana.csv")
        self.assertEqual(total_semana(ruta), Decimal("8716.56"))
