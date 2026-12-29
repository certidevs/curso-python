"""Solución de la práctica 2: programa de terminal con argparse y márgenes.

uv run python 06-modulos-y-paquetes/practicas/soluciones/practica_2_resuelta.py
"""

import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from practica_2 import comprobar_cli, leer_productos


def margen_porcentaje(precio: float, coste: float) -> float:
    return round((precio - coste) / precio * 100, 2)


def porcentaje(texto: str) -> float:
    try:
        valor = float(texto)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{texto}' no es un número válido")
    if not 0.0 <= valor <= 100.0:
        raise argparse.ArgumentTypeError("el porcentaje debe estar entre 0 y 100")
    return valor


def orden_categoria(args: argparse.Namespace) -> None:
    productos = [p for p in leer_productos() if p["categoria"] == args.nombre]
    if not productos:
        sys.exit(f"No hay productos en la categoría {args.nombre}")
    media = sum(float(p["precio"]) for p in productos) / len(productos)
    print(f"Productos: {len(productos)}")
    print(f"Precio medio: {media:.2f} €")


def orden_margen(args: argparse.Namespace) -> None:
    for producto in leer_productos():
        margen = margen_porcentaje(float(producto["precio"]), float(producto["coste"]))
        if margen >= args.minimo:
            print(f"{producto['producto']}: {margen:.2f} %")


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Consulta del catálogo de Brújula.")
    subordenes = parser.add_subparsers(dest="orden", required=True)

    p_cat = subordenes.add_parser("categoria", help="cuenta y precio medio de una categoría")
    p_cat.add_argument("nombre", help="nombre exacto de la categoría")
    p_cat.set_defaults(funcion=orden_categoria)

    p_margen = subordenes.add_parser("margen", help="lista productos por margen sobre precio")
    p_margen.add_argument(
        "--minimo",
        type=porcentaje,
        default=0.0,
        metavar="PCT",
        help="margen mínimo entre 0 y 100",
    )
    p_margen.set_defaults(funcion=orden_margen)
    return parser


def main() -> None:
    parser = construir_parser()
    args = parser.parse_args()
    args.funcion(args)


if __name__ == "__main__":
    if len(sys.argv) > 1 or os.environ.get("BRUJULA_MODO_CLI") == "1":
        main()
    else:
        assert round(margen_porcentaje(100.0, 40.0), 2) == 60.0
        comprobar_cli(Path(__file__).resolve())
