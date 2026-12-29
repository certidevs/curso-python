import pytest

from buzon.clasificador import clasificar


@pytest.mark.xfail(reason="el clasificador aún no conoce la palabra reembolso")
def test_reembolso():
    assert clasificar("Quiero un reembolso") == "devolucion"


@pytest.mark.skip(reason="falta decidir a qué equipo van las quejas")
def test_queja():
    assert clasificar("No estoy nada contento") == "producto"


@pytest.mark.lento
def test_muchos_mensajes():
    assert [clasificar("Me habéis cobrado de más") for _ in range(10_000)][0] == "cobro"
