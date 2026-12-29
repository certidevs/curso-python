from buzon.clasificador import clasificar


def test_uno(mensaje_cobro):
    assert clasificar(mensaje_cobro) == "cobro"


def test_dos(mensaje_cobro):
    assert "cobrado" in mensaje_cobro
