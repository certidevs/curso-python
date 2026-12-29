"""Solución de la práctica 1: código limpio para Ruff y ty."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import comprobar  # noqa: E402


def codigo_corregido() -> str:
    return """def total_con_iva(precios: list[float], extras: list[float] | None = None) -> float:
    if extras is None:
        extras = []
    return round((sum(precios) + sum(extras)) * 1.21, 2)
"""


if __name__ == "__main__":
    comprobar(codigo_corregido)
