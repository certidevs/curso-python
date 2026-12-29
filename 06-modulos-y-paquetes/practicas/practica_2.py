"""Práctica 2: programa de terminal con argparse y depuración de márgenes.

Escribe en `construir_parser()` y en las dos funciones de suborden un programa
de terminal que consulta `datos/productos.csv` (36 productos). Admite:

1. `categoria <nombre>`
   Muestra cuántos productos pertenecen a esa categoría (`Productos: N`) y su
   precio medio con dos decimales (`Precio medio: X.XX €`).
   Si la categoría no tiene productos, termina con `sys.exit(...)` (código 1).

2. `margen --minimo <porcentaje>`
   Muestra una línea por producto cuyo margen sobre el precio sea mayor o igual
   que `--minimo`: `<producto>: <margen:.2f> %`.
   Fórmula del margen sobre el precio: `round((precio - coste) / precio * 100, 2)`.
   Cuidado con el error típico de dividir entre `coste` en lugar de `precio`.
   `--minimo` es opcional (por defecto `0.0`) y se valida con una función `type=`
   que solo acepta valores entre 0 y 100 (si no, lanza `ArgumentTypeError`).

La comprobación lanza este mismo fichero con `subprocess` y verifica las
subórdenes, la salida, la ayuda y los códigos de salida 0, 1 y 2.

Ejecuta desde la raíz del repositorio:

    uv run python 06-modulos-y-paquetes/practicas/practica_2.py

La solución está en soluciones/practica_2_resuelta.py.
"""

import argparse
import csv
import os
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
PRODUCTOS = RAIZ / "datos" / "productos.csv"


def leer_productos(ruta: Path = PRODUCTOS) -> list[dict[str, str]]:
    """Lee el catálogo de productos desde el CSV."""
    with ruta.open(encoding="utf-8", newline="") as fichero:
        return list(csv.DictReader(fichero))


def margen_porcentaje(precio: float, coste: float) -> float:
    """Devuelve el margen sobre el precio de venta, redondeado a dos decimales."""
    raise NotImplementedError


def porcentaje(texto: str) -> float:
    """Valida que un texto sea un número entre 0 y 100 para argparse."""
    raise NotImplementedError


def orden_categoria(args: argparse.Namespace) -> None:
    """Imprime el total y el precio medio de la categoría pedida."""
    raise NotImplementedError


def orden_margen(args: argparse.Namespace) -> None:
    """Imprime los productos con margen >= args.minimo."""
    raise NotImplementedError


def construir_parser() -> argparse.ArgumentParser:
    """Construye el analizador de argparse con las subórdenes categoria y margen."""
    raise NotImplementedError


def comprobar_cli(script: Path) -> None:
    # 1. Suborden categoria válida
    r = subprocess.run(
        [sys.executable, str(script), "categoria", "Calzado"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, f"categoria Calzado falló ({r.returncode}): {r.stderr}"
    assert "Productos: 6" in r.stdout, f"Salida inesperada: {r.stdout}"
    assert "Precio medio: 111.21 €" in r.stdout, f"Precio medio incorrecto: {r.stdout}"

    # 2. Suborden categoria inexistente -> código 1
    r = subprocess.run(
        [sys.executable, str(script), "categoria", "Inexistente"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
    )
    assert r.returncode == 1, f"Se esperaba código 1, salió {r.returncode}"

    # 3. Suborden margen con valor alto (comprueba fórmula sobre precio, no sobre coste)
    r = subprocess.run(
        [sys.executable, str(script), "margen", "--minimo", "60"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, f"margen --minimo 60 falló ({r.returncode}): {r.stderr}"
    lineas = [linea for linea in r.stdout.strip().splitlines() if linea.strip()]
    assert len(lineas) == 6, f"Revisa la fórmula del margen (sobre precio, no coste). Líneas: {lineas}"

    # 4. --minimo fuera de rango -> código 2
    r = subprocess.run(
        [sys.executable, str(script), "margen", "--minimo", "120"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
    )
    assert r.returncode == 2, f"Se esperaba código 2 para --minimo 120, salió {r.returncode}"

    # 5. Sin suborden -> código 2
    entorno_cli = {**os.environ, "BRUJULA_MODO_CLI": "1"}
    r = subprocess.run(
        [sys.executable, str(script)],
        cwd=RAIZ,
        env=entorno_cli,
        capture_output=True,
        text=True,
    )
    assert r.returncode == 2, f"Se esperaba código 2 sin suborden, salió {r.returncode}"

    # 6. Ayuda -> código 0
    r = subprocess.run(
        [sys.executable, str(script), "--help"],
        cwd=RAIZ,
        capture_output=True,
        text=True,
    )
    assert r.returncode == 0, f"--help falló ({r.returncode})"
    assert "categoria" in r.stdout and "margen" in r.stdout, "Faltan subórdenes en la ayuda"

    print("Práctica superada: el programa de terminal funciona y valida los argumentos")


def main() -> None:
    parser = construir_parser()
    args = parser.parse_args()
    args.funcion(args)


if __name__ == "__main__":
    if len(sys.argv) > 1 or os.environ.get("BRUJULA_MODO_CLI") == "1":
        main()
    else:
        assert round(margen_porcentaje(100.0, 40.0), 2) == 60.0, (
            "El margen se calcula sobre el precio, no sobre el coste"
        )
        comprobar_cli(Path(__file__).resolve())
