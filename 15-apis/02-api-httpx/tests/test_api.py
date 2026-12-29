import runpy
from pathlib import Path

import httpx2
import pytest


CARPETA = Path(__file__).parents[1]
FECHAS = {"2025-12-20": 0.7, "2025-12-21": 21.0, "2025-12-22": 2.87}


def respuesta_falsa(peticion: httpx2.Request) -> httpx2.Response:
    """Simula el archivo de Open-Meteo con respuestas escritas a mano."""
    params = peticion.url.params
    if params.get("daily") == "nieve":
        return httpx2.Response(400, json={"error": "La medida nieve no existe"})
    if params.get("daily") == "snowfall_sum":
        dia = params["start_date"]
        return httpx2.Response(200, json={"daily": {"snowfall_sum": [FECHAS[dia]]}})
    if params.get("start_date") == params.get("end_date") == "2025-12-21":
        diario = {"temperature_2m_min": [-8.9], "snowfall_sum": [21.0]}
    else:
        diario = {
            "temperature_2m_min": [-3.2, -8.9, -1.4],
            "snowfall_sum": [0.7, 21.0, 2.87],
        }
    return httpx2.Response(200, json={"daily": diario, "elevation": 2488})


@pytest.fixture
def transporte_falso(monkeypatch):
    """Sustituye las peticiones por un MockTransport, sin usar internet."""
    transporte = httpx2.MockTransport(respuesta_falsa)
    cliente = httpx2.Client(transport=transporte)
    cliente_real = httpx2.Client

    def crear_cliente(*args, **kwargs):
        kwargs["transport"] = transporte
        return cliente_real(*args, **kwargs)

    monkeypatch.setattr(httpx2, "get", cliente.get)
    monkeypatch.setattr(httpx2, "Client", crear_cliente)
    yield
    cliente.close()


def ejecutar(nombre: str) -> None:
    runpy.run_path(str(CARPETA / nombre), run_name="__main__")


def test_ruta_y_ordesa_con_transporte_falso(transporte_falso, capsys):
    ejecutar("ruta.py")
    ejecutar("ordesa.py")
    salida = capsys.readouterr().out
    assert "Estado: 200" in salida
    assert "snowfall_sum [0.7, 21.0, 2.87]" in salida
    assert "Ordesa, 21 de diciembre: -8.9" in salida


def test_errores_de_la_api_con_transporte_falso(transporte_falso):
    with pytest.raises(KeyError):
        ejecutar("nieve.py")
    with pytest.raises(httpx2.HTTPStatusError) as error:
        ejecutar("nieve_comprobada.py")
    assert error.value.response.status_code == 400


def test_varios_dias_con_transporte_falso(transporte_falso, capsys):
    ejecutar("varios_dias.py")
    salida = capsys.readouterr().out
    assert "2025-12-20 0.7 cm" in salida
    assert "2025-12-21 21.0 cm" in salida
    assert "2025-12-22 2.87 cm" in salida


def test_validacion_y_peticion_post(capsys):
    ejecutar("respuesta_recortada.py")
    ejecutar("aviso.py")
    salida = capsys.readouterr().out
    assert "daily.snowfall_sum" in salida
    assert "POST" in salida
    assert '"pedido_id":"56266"' in salida
