"""Práctica 1: corregir un módulo para Ruff, ty y pytest.

Implementa `codigo_corregido()` y devuelve el texto completo de `app.py` con:

- Una función `total_con_iva(precios, extras=None)` que suma las listas y aplica
  el 21 % de IVA, redondeando a dos decimales.
- Anotaciones de tipo correctas y ningún valor mutable como valor por defecto.
- Formato válido para `ruff check` y `ruff format --check`.
- Una comprobación que pase `ty check`, pytest y las aserciones de comportamiento.

La ejecución inicial muestra los avisos de Ruff, ty y pytest. Después, la
comprobación usa las herramientas reales en una carpeta temporal. Ejecuta desde
la raíz del repositorio:

    uv run python 17-herramientas-profesionales/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def codigo_inicial() -> str:
    """Devuelve el módulo con los avisos que debes corregir."""
    return """import json


def total_con_iva(precios, extras=None):
    return sum(precios) + sum(extras)


total: str = total_con_iva([100])
print( "Total:",total )
"""


def codigo_corregido() -> str:
    """Devuelve el módulo corregido con anotaciones y formato válido."""
    raise NotImplementedError("Devuelve el módulo corregido con anotaciones y formato válido")


def herramienta(nombre: str) -> str:
    encontrados = shutil.which(nombre)
    if encontrados:
        return encontrados
    candidata = Path(sys.executable).parent / nombre
    if candidata.exists():
        return str(candidata)
    raise SystemExit(f"Falta la herramienta {nombre} en el entorno")


def preparar(raiz: Path, codigo: str) -> list[tuple[str, list[str]]]:
    app = raiz / "app.py"
    app.write_text(codigo, encoding="utf-8")
    (raiz / "test_app.py").write_text(
        """from app import total_con_iva


def test_total_con_iva() -> None:
    assert total_con_iva([100, 50]) == 181.5
    assert total_con_iva([100], [50]) == 181.5
    assert total_con_iva([100]) == 121.0
""",
        encoding="utf-8",
    )
    (raiz / "pyproject.toml").write_text(
        '[project]\nname = "practica-tipos"\nversion = "0.1.0"\nrequires-python = ">=3.12"\ndependencies = []\n\n[tool.pytest]\ntestpaths = ["."]\n',
        encoding="utf-8",
    )
    return [
        ("Ruff", [herramienta("ruff"), "check", str(app)]),
        ("formato", [herramienta("ruff"), "format", "--check", str(app)]),
        ("ty", [herramienta("ty"), "check", "--output-format", "concise", str(app)]),
        ("pytest", [sys.executable, "-m", "pytest", "-p", "no:asyncio", "test_app.py"]),
        (
            "comportamiento",
            [
                sys.executable,
                "-c",
                "import app; assert app.total_con_iva([100, 50]) == 181.5; assert app.total_con_iva([100], [50]) == 181.5; assert app.total_con_iva([100]) == 121.0",
            ],
        ),
    ]


def ejecutar(raiz: Path, nombre: str, orden: list[str], mostrar: bool = False) -> None:
    hecho = subprocess.run(orden, cwd=raiz, capture_output=True, text=True)
    if mostrar:
        salida = hecho.stdout + hecho.stderr
        if salida.strip():
            print(f"{nombre}:\n{salida}")
    assert hecho.returncode == 0 or mostrar, f"{nombre} falló:\n{hecho.stdout}{hecho.stderr}"


def comprobar(fn_codigo) -> None:
    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)
        for nombre, orden in preparar(raiz, fn_codigo()):
            ejecutar(raiz, nombre, orden)
    print("Práctica superada: Ruff, ty, pytest y comportamiento")


def mostrar_inicial() -> None:
    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)
        for nombre, orden in preparar(raiz, codigo_inicial()):
            ejecutar(raiz, nombre, orden, mostrar=True)
    raise SystemExit("Falta resolver la práctica: corrige los avisos de Ruff, ty y pytest")


if __name__ == "__main__":
    try:
        comprobar(codigo_corregido)
    except NotImplementedError:
        mostrar_inicial()
