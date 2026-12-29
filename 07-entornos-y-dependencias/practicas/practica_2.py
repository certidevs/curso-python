"""Práctica 2: pyproject.toml, entorno aislado con venv y limpieza con Ruff.

La comprobación escribe tus dos textos en una carpeta temporal y los verifica
con herramientas reales: `tomllib`, `ruff check`, `ruff format --check` y un
entorno virtual creado con `python -m venv`.

1. `pyproject_valido()`: devuelve el texto TOML de un proyecto `brujula-cli` con:
   - `[project]` con `name = "brujula-cli"`, `version = "0.1.0"`,
     `requires-python = ">=3.12"` y `dependencies = ["requests>=2"]`.
   - `[dependency-groups]` con un grupo `dev` que incluya `"ruff"`.
   - `[project.scripts]` con `brujula-cli = "brujula_cli:main"`.
   - `[tool.ruff.lint]` que use `extend-select` con `"E501"` (no `select`,
     para no perder las reglas por defecto).

2. `codigo_corregido()`: corrige este código para que pase `ruff check` y
   `ruff format --check` sin avisos y devuelva la suma con IVA correcta en dos
   llamadas seguidas:

       import os
       import sys

       def  total_con_iva( precios, extras=[] ):
           acumulado = sum(precios) + sum(extras)
           resultado = acumulado * 1.21
           return acumulado

   Pista: usa `extras=None`, devuelve el importe con IVA y borra las
   importaciones que sobran.

Ejecuta desde la raíz del repositorio:

    uv run python 07-entornos-y-dependencias/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path


def pyproject_valido() -> str:
    """Devuelve un pyproject.toml válido según el enunciado."""
    raise NotImplementedError


def codigo_corregido() -> str:
    """Devuelve el código de app.py corregido y formateado para Ruff."""
    raise NotImplementedError


def comprobar(fn_pyproject, fn_codigo) -> None:
    ruff = shutil.which("ruff") or str(Path(sys.executable).parent / "ruff")
    assert Path(ruff).exists(), "Ruff debe estar instalado en el entorno"

    with tempfile.TemporaryDirectory() as temporal:
        raiz = Path(temporal)
        pyproject_path = raiz / "pyproject.toml"
        pyproject_path.write_text(fn_pyproject(), encoding="utf-8")

        datos = tomllib.loads(pyproject_path.read_text(encoding="utf-8"))
        assert datos["project"]["name"] == "brujula-cli"
        assert "requests>=2" in datos["project"]["dependencies"]
        assert "ruff" in datos["dependency-groups"]["dev"]
        assert datos["project"]["scripts"]["brujula-cli"] == "brujula_cli:main"
        reglas = datos["tool"]["ruff"]["lint"]
        assert "select" not in reglas, "Usa extend-select para no sustituir las reglas por defecto"
        assert "E501" in reglas.get("extend-select", [])

        app_path = raiz / "app.py"
        app_path.write_text(fn_codigo(), encoding="utf-8")

        # 1. ruff check real usando el pyproject.toml del proyecto
        r_check = subprocess.run(
            [ruff, "check", "--config", str(pyproject_path), str(app_path)],
            capture_output=True,
            text=True,
        )
        assert r_check.returncode == 0, f"ruff check encontró avisos:\n{r_check.stdout}"

        # 2. ruff format --check real
        r_fmt = subprocess.run(
            [ruff, "format", "--check", "--config", str(pyproject_path), str(app_path)],
            capture_output=True,
            text=True,
        )
        assert r_fmt.returncode == 0, f"ruff format --check falló:\n{r_fmt.stdout}"

        # 3. Comprobar comportamiento real de total_con_iva
        r_run = subprocess.run(
            [
                sys.executable,
                "-c",
                (
                    "import app; "
                    "assert round(app.total_con_iva([100, 50]), 2) == 181.5; "
                    "assert round(app.total_con_iva([100], [50]), 2) == 181.5; "
                    "assert round(app.total_con_iva([100]), 2) == 121.0"
                ),
            ],
            cwd=raiz,
            capture_output=True,
            text=True,
        )
        assert r_run.returncode == 0, f"La función falla: {r_run.stderr}"

        # 4. Crear y verificar un entorno virtual real con venv
        venv_dir = raiz / ".venv"
        r_venv = subprocess.run(
            [sys.executable, "-m", "venv", "--without-pip", str(venv_dir)],
            capture_output=True,
            text=True,
        )
        assert r_venv.returncode == 0, f"No se pudo crear el venv: {r_venv.stderr}"
        venv_py = venv_dir / "Scripts" / "python.exe" if sys.platform == "win32" else venv_dir / "bin" / "python"
        r_iso = subprocess.run(
            [str(venv_py), "-c", "import sys; print(sys.prefix != sys.base_prefix)"],
            capture_output=True,
            text=True,
        )
        assert r_iso.stdout.strip() == "True", "El entorno virtual no quedó aislado"

    print("Práctica superada: pyproject.toml, Ruff y venv verificados")


if __name__ == "__main__":
    comprobar(pyproject_valido, codigo_corregido)
