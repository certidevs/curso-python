import pytest


@pytest.fixture(scope="session")
def mensaje_cobro():
    """Se prepara una sola vez para toda la ejecución."""
    print("preparando el mensaje")
    yield "Me habéis cobrado dos veces"
    print("limpiando")
