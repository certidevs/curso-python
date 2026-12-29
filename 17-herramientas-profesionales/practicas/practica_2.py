"""Práctica 2: preparar un proyecto con uv, Ruff, ty y pytest.

Implementa `archivos_proyecto()` y devuelve un diccionario con estos ficheros:

- `pyproject.toml`: proyecto `brujula-proyecto`, Python mínimo 3.12, grupo de
  desarrollo con `ruff`, `ty` y `pytest`, empaquetado Hatchling y `testpaths`.
- `src/brujula_informe/__init__.py` y `src/brujula_informe/pedido.py`: el segundo
  define `importe_linea(precio, unidades)` con `Decimal` y redondeo a céntimos.
- `tests/test_pedido.py`: comprueba 37.80 para dos unidades de 18.90 y 0.00 para
  cero unidades.

La ejecución inicial muestra los avisos de Ruff, ty y pytest. Después, la
comprobación crea el proyecto en temporal, genera y bloquea su entorno con uv,
y ejecuta las herramientas reales. Ejecuta desde la raíz del repositorio:

    uv run python 17-herramientas-profesionales/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import os
import subprocess
import tempfile
import tomllib
from pathlib import Path

PYPROJECT_INICIAL = """[project]
name = "brujula-proyecto"
version = "0.1.0"
description = "Proyecto de prácticas de Brújula"
requires-python = ">=3.12"
dependencies = []

[dependency-groups]
dev = [
    "pytest>=9.0",
    "ruff>=0.8",
    "ty>=0.0.1",
]

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/brujula_informe"]

[tool.pytest]
testpaths = ["tests"]
"""


def archivos_iniciales() -> dict[str, str]:
    """Devuelve el proyecto con los avisos que debes corregir."""
    return {
        "pyproject.toml": PYPROJECT_INICIAL,
        "src/brujula_informe/__init__.py": '"""Paquete de Brújula."""\n',
        "src/brujula_informe/pedido.py": """import json
from decimal import Decimal


def importe_linea(precio: Decimal, unidades: int) -> Decimal:
    return precio * unidades


total: str = importe_linea(Decimal("18.90"), 2)
print( "Total:",total )
""",
        "tests/test_pedido.py": """from decimal import Decimal

from brujula_informe.pedido import importe_linea


def test_importe_linea() -> None:
    assert importe_linea(Decimal("18.90"), 2) == Decimal("37.80")


def test_importe_cero_unidades() -> None:
    assert importe_linea(Decimal("18.90"), 0) == Decimal("18.90")
""",
    }


def archivos_proyecto() -> dict[str, str]:
    """Devuelve los ficheros del proyecto solicitado."""
    raise NotImplementedError("Devuelve pyproject.toml, el paquete y las pruebas")


def escribir(raiz: Path, archivos: dict[str, str]) -> None:
    for nombre, contenido in archivos.items():
        destino = raiz / nombre
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(contenido, encoding="utf-8")


def ejecutar(raiz: Path, orden: list[str], mostrar: bool = False) -> None:
    # Sin VIRTUAL_ENV, uv usa el entorno del proyecto nuevo y no avisa del que está abierto
    entorno = {clave: valor for clave, valor in os.environ.items() if clave != "VIRTUAL_ENV"}
    hecho = subprocess.run(orden, cwd=raiz, env=entorno, capture_output=True, text=True, timeout=180)
    if mostrar:
        salida = hecho.stdout + hecho.stderr
        if salida.strip():
            print(f"{' '.join(orden)}:\n{salida}")
    assert hecho.returncode == 0 or mostrar, f"Falla {' '.join(orden)}:\n{hecho.stdout}{hecho.stderr}"


def comprobar(fn_archivos) -> None:
    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)
        archivos = fn_archivos()
        escribir(raiz, archivos)

        datos = tomllib.loads((raiz / "pyproject.toml").read_text(encoding="utf-8"))
        assert datos["project"]["name"] == "brujula-proyecto", "El nombre del proyecto es incorrecto"
        assert datos["project"]["requires-python"] == ">=3.12", "Falta el requisito de Python"
        assert {"ruff", "ty", "pytest"} <= {
            dependencia.split(">=")[0].split("==")[0] for dependencia in datos["dependency-groups"]["dev"]
        }, "Faltan herramientas de desarrollo"
        assert datos["tool"]["pytest"]["testpaths"] == ["tests"], "Falta testpaths"

        ejecutar(raiz, ["uv", "lock"])
        ejecutar(raiz, ["uv", "sync", "--locked"])
        ejecutar(raiz, ["uv", "run", "ruff", "check"])
        ejecutar(raiz, ["uv", "run", "ruff", "format", "--check"])
        ejecutar(raiz, ["uv", "run", "ty", "check"])
        ejecutar(raiz, ["uv", "run", "pytest"])
    print("Práctica superada: uv, Ruff, ty y pytest")


def mostrar_inicial() -> None:
    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)
        escribir(raiz, archivos_iniciales())
        for orden in [
            ["uv", "lock"],
            ["uv", "sync", "--locked"],
            ["uv", "run", "ruff", "check"],
            ["uv", "run", "ruff", "format", "--check"],
            ["uv", "run", "ty", "check"],
            ["uv", "run", "pytest"],
        ]:
            ejecutar(raiz, orden, mostrar=True)
    raise SystemExit("Falta resolver la práctica: corrige los avisos de Ruff, ty y pytest")


if __name__ == "__main__":
    try:
        comprobar(archivos_proyecto)
    except NotImplementedError:
        mostrar_inicial()
