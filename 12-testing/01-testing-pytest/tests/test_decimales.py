import pytest


def test_suma_de_decimales():
    assert 0.1 + 0.2 == pytest.approx(0.3)
