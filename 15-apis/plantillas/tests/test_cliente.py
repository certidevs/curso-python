import logging

import httpx2
import pytest

from cliente import ClienteApi


def transporte_con(*secuencia):
    """Devuelve las respuestas en orden o lanza las excepciones recibidas."""
    cola = list(secuencia)

    def manejar(peticion: httpx2.Request) -> httpx2.Response:
        siguiente = cola.pop(0)
        if isinstance(siguiente, Exception):
            raise siguiente
        return siguiente

    return httpx2.MockTransport(manejar)


def cliente_de_prueba(*secuencia, intentos=4, timeout=10):
    esperas: list[float] = []
    cliente = ClienteApi(
        "http://api.local",
        transporte=transporte_con(*secuencia),
        timeout=timeout,
        intentos=intentos,
        esperar=esperas.append,
        azar=lambda: 0.0,
    )
    return cliente, esperas


def test_devuelve_el_json_a_la_primera():
    cliente, esperas = cliente_de_prueba(httpx2.Response(200, json={"estado": "En camino"}))
    with cliente:
        assert cliente.get_json("/pedidos/1") == {"estado": "En camino"}
    assert esperas == []


def test_repite_un_503_y_despues_contesta():
    cliente, esperas = cliente_de_prueba(httpx2.Response(503), httpx2.Response(200, json={"ok": 1}))
    with cliente:
        assert cliente.get_json("/x") == {"ok": 1}
    assert esperas == [1.0]


def test_cada_espera_es_mas_larga():
    cliente, esperas = cliente_de_prueba(
        httpx2.Response(503),
        httpx2.Response(503),
        httpx2.Response(503),
        httpx2.Response(200, json={}),
    )
    with cliente:
        cliente.get_json("/x")
    assert esperas == [1.0, 2.0, 4.0]


def test_hace_caso_a_retry_after():
    cliente, esperas = cliente_de_prueba(
        httpx2.Response(429, headers={"Retry-After": "7"}),
        httpx2.Response(200, json={}),
    )
    with cliente:
        cliente.get_json("/x")
    assert esperas == [7.0]


def test_un_corte_de_red_tambien_se_repite():
    cliente, esperas = cliente_de_prueba(httpx2.ReadTimeout("sin respuesta"), httpx2.Response(200, json={"ok": 1}))
    with cliente:
        assert cliente.get_json("/x") == {"ok": 1}
    assert len(esperas) == 1


def test_se_rinde_y_deja_el_ultimo_error():
    cliente, esperas = cliente_de_prueba(httpx2.Response(503), httpx2.Response(503), intentos=2)
    with cliente:
        with pytest.raises(httpx2.HTTPStatusError, match="503"):
            cliente.get_json("/x")
    assert len(esperas) == 1


def test_un_404_no_se_repite():
    cliente, esperas = cliente_de_prueba(httpx2.Response(404), httpx2.Response(200, json={}))
    with cliente:
        with pytest.raises(httpx2.HTTPStatusError, match="404"):
            cliente.get_json("/x")
    assert esperas == []


def test_apunta_cada_reintento_en_el_registro(caplog):
    caplog.set_level(logging.WARNING, logger="cliente")
    cliente, _ = cliente_de_prueba(httpx2.Response(503), httpx2.Response(200, json={}))
    with cliente:
        cliente.get_json("/pedidos/7")
    avisos = [r.getMessage() for r in caplog.records if r.levelno == logging.WARNING]
    assert len(avisos) == 1
    assert avisos[0].startswith("/pedidos/7: intento 1 fallido")


def test_guarda_el_tiempo_de_espera_y_valida_intentos():
    cliente, _ = cliente_de_prueba(httpx2.Response(200, json={}), timeout=3)
    with cliente:
        assert cliente.timeout == 3
    with pytest.raises(ValueError, match="intentos"):
        ClienteApi("http://api.local", intentos=0)
