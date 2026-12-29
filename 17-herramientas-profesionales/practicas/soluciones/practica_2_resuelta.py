"""Solución de la práctica 2: un proyecto comprobado con uv."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import comprobar  # noqa: E402


def archivos_proyecto() -> dict[str, str]:
    return {
        "pyproject.toml": """[project]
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
""",
        "src/brujula_informe/__init__.py": '"""Paquete de Brújula."""\n',
        "src/brujula_informe/pedido.py": """from decimal import Decimal


def importe_linea(precio: Decimal, unidades: int) -> Decimal:
    return (precio * unidades).quantize(Decimal("0.01"))
""",
        "tests/test_pedido.py": """from decimal import Decimal

from brujula_informe.pedido import importe_linea


def test_importe_linea() -> None:
    assert importe_linea(Decimal("18.90"), 2) == Decimal("37.80")


def test_importe_cero_unidades() -> None:
    assert importe_linea(Decimal("18.90"), 0) == Decimal("0.00")
""",
    }


if __name__ == "__main__":
    comprobar(archivos_proyecto)
