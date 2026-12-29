import json
import runpy
from pathlib import Path

import requests


TASAS = [
    {"date": f"2025-06-0{dia}", "rate": 0.85 + dia / 100}
    for dia in range(2, 7)
]
SCRIPT = Path(__file__).parents[1] / "api.py"


def respuesta(estado: int, datos: object) -> requests.Response:
    """Construye una respuesta de requests sin salir a la red."""
    resultado = requests.Response()
    resultado.status_code = estado
    resultado.reason = "OK" if estado == 200 else "Unprocessable Entity"
    resultado.url = "https://api.frankfurter.dev/v2/rates"
    resultado.headers["Content-Type"] = "application/json"
    resultado._content = json.dumps(datos).encode("utf-8")
    resultado.request = requests.Request("GET", resultado.url).prepare()
    return resultado


def fake_get(url: str, params: dict | None = None, timeout: float = 10) -> requests.Response:
    """Devuelve las tasas o el error de moneda que enseña la lección."""
    assert url == "https://api.frankfurter.dev/v2/rates"
    assert timeout == 10
    if params and params.get("quotes") == "XYZ":
        return respuesta(422, {"message": "La moneda XYZ no existe"})
    return respuesta(200, TASAS)


def test_leccion_completa_sin_red(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(requests, "get", fake_get)

    runpy.run_path(str(SCRIPT), run_name="__main__")

    salida = capsys.readouterr().out
    assert "False False" in salida
    assert "Error 422 Unprocessable Entity" in salida
    assert "5 tasas guardadas" in salida
    guardado = json.loads((tmp_path / "tasas_gbp.json").read_text(encoding="utf-8"))
    assert guardado == TASAS
