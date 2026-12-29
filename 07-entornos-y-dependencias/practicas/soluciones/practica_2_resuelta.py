"""Solución de la práctica 2: pyproject.toml, Ruff y entorno venv.

uv run python 07-entornos-y-dependencias/practicas/soluciones/practica_2_resuelta.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import comprobar


def pyproject_valido() -> str:
    return """[project]
name = "brujula-cli"
version = "0.1.0"
requires-python = ">=3.12"
dependencies = ["requests>=2"]

[dependency-groups]
dev = ["ruff"]

[project.scripts]
brujula-cli = "brujula_cli:main"

[tool.ruff.lint]
extend-select = ["E501"]
"""


def codigo_corregido() -> str:
    return """def total_con_iva(precios, extras=None):
    if extras is None:
        extras = []
    acumulado = sum(precios) + sum(extras)
    return acumulado * 1.21
"""


if __name__ == "__main__":
    comprobar(pyproject_valido, codigo_corregido)
