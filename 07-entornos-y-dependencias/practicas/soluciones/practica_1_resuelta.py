"""Solución de la práctica 1: configuración local con python-dotenv.

uv run python 07-entornos-y-dependencias/practicas/soluciones/practica_1_resuelta.py
"""

import sys
from pathlib import Path

from dotenv import dotenv_values

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_1 import comprobar


def leer_booleano(texto: str) -> bool:
    return texto.strip().lower() in {"true", "1", "si"}


def variables_faltantes(entorno: dict[str, str], obligatorias: list[str]) -> list[str]:
    return [nombre for nombre in obligatorias if not entorno.get(nombre)]


def mezclar_config(ruta_env: Path, entorno: dict[str, str]) -> dict[str, str]:
    desde_env = {k: v for k, v in dotenv_values(ruta_env, encoding="utf-8").items() if v is not None}
    return {**desde_env, **entorno}


def resumen_desde_env(ruta_env: Path) -> dict[str, object]:
    valores = dotenv_values(ruta_env, encoding="utf-8")
    return {
        "database_url": valores["DATABASE_URL"] or "",
        "puerto": int(valores["APP_PUERTO"] or "0"),
        "debug": leer_booleano(valores["DEBUG"] or "False"),
    }


if __name__ == "__main__":
    comprobar(leer_booleano, variables_faltantes, mezclar_config, resumen_desde_env)
