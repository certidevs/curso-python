"""Práctica 1: configuración local con python-dotenv sin pisar el entorno.

Implementa estas cuatro funciones usando `python-dotenv` (`dotenv_values` y
`load_dotenv`) sobre ficheros `.env` reales que crea la comprobación en una
carpeta temporal:

1. `leer_booleano(texto)`: devuelve `True` solo si `texto` (quitando espacios y
   pasando a minúsculas) vale `"true"`, `"1"` o `"si"`. Con `"False"` devuelve
   `False`, no `True`.
2. `variables_faltantes(entorno, obligatorias)`: devuelve una lista con los
   nombres de `obligatorias` que no existen en `entorno` o están vacías (`""`).
   Nunca devuelvas el valor de una clave, solo su nombre.
3. `mezclar_config(ruta_env, entorno)`: lee `ruta_env` con `dotenv_values()`
   sin modificar `entorno` y devuelve un diccionario nuevo donde las claves que
   ya están en `entorno` tienen prioridad sobre las del fichero `.env`.
4. `resumen_desde_env(ruta_env)`: devuelve un diccionario con las claves
   `database_url` (texto), `puerto` (`int`) y `debug` (`bool`) leyendo `ruta_env`
   con `dotenv_values()`.

Ejecuta desde la raíz del repositorio:

    uv run python 07-entornos-y-dependencias/practicas/practica_1.py

La solución está en soluciones/practica_1_resuelta.py.
"""

import os
import subprocess
import sys
import tempfile
from pathlib import Path


def leer_booleano(texto: str) -> bool:
    """Convierte un texto de variable de entorno en bool de forma segura."""
    raise NotImplementedError


def variables_faltantes(entorno: dict[str, str], obligatorias: list[str]) -> list[str]:
    """Devuelve solo los nombres de las variables que faltan o están vacías."""
    raise NotImplementedError


def mezclar_config(ruta_env: Path, entorno: dict[str, str]) -> dict[str, str]:
    """Combina .env y entorno dando prioridad al entorno, sin modificarlo."""
    raise NotImplementedError


def resumen_desde_env(ruta_env: Path) -> dict[str, object]:
    """Lee DATABASE_URL, APP_PUERTO (int) y DEBUG (bool) desde un fichero .env."""
    raise NotImplementedError


def comprobar(fn_bool, fn_faltan, fn_mezclar, fn_resumen) -> None:
    assert fn_bool("False") is False, 'bool("False") en Python es True; hay que comparar el texto'
    assert fn_bool("false") is False
    assert fn_bool(" True ") is True
    assert fn_bool("1") is True
    assert fn_bool("0") is False

    entorno = {"DATABASE_URL": "sqlite:///prod.db", "LOG_LEVEL": ""}
    faltan = fn_faltan(entorno, ["DATABASE_URL", "LOG_LEVEL", "SECRET_KEY"])
    assert faltan == ["LOG_LEVEL", "SECRET_KEY"], f"Faltantes inesperadas: {faltan}"
    assert "prod.db" not in str(faltan), "Nunca incluyas valores en el aviso"

    with tempfile.TemporaryDirectory() as temporal:
        env_file = Path(temporal) / ".env"
        env_file.write_text(
            "DATABASE_URL=sqlite:///brujula.db\nLOG_LEVEL=INFO\nDEBUG=False\nAPP_PUERTO=8080\n",
            encoding="utf-8",
        )
        copia = {"LOG_LEVEL": "DEBUG"}
        mezclado = fn_mezclar(env_file, copia)
        assert copia == {"LOG_LEVEL": "DEBUG"}, "No modifiques el diccionario entorno original"
        assert mezclado["LOG_LEVEL"] == "DEBUG", "El entorno manda sobre .env"
        assert mezclado["DATABASE_URL"] == "sqlite:///brujula.db"
        assert "DATABASE_URL" not in os.environ, "No debes ensuciar os.environ"

        resumen = fn_resumen(env_file)
        assert resumen["database_url"] == "sqlite:///brujula.db"
        assert resumen["puerto"] == 8080 and isinstance(resumen["puerto"], int)
        assert resumen["debug"] is False

        # Comprobación real con dotenv run en un subproceso limpio
        check_env = os.environ.copy()
        for clave in ("DATABASE_URL", "LOG_LEVEL", "DEBUG", "APP_PUERTO"):
            check_env.pop(clave, None)
        proc = subprocess.run(
            [
                sys.executable,
                "-m",
                "dotenv",
                "-f",
                str(env_file),
                "run",
                "--",
                sys.executable,
                "-c",
                "import os; print(os.environ['LOG_LEVEL'], os.environ['APP_PUERTO'])",
            ],
            env=check_env,
            capture_output=True,
            text=True,
        )
        assert proc.returncode == 0, f"dotenv run falló: {proc.stderr}"
        assert proc.stdout.strip() == "INFO 8080", f"Salida inesperada: {proc.stdout}"

    print("Práctica superada: python-dotenv carga y valida sin pisar el entorno")


if __name__ == "__main__":
    comprobar(leer_booleano, variables_faltantes, mezclar_config, resumen_desde_env)
