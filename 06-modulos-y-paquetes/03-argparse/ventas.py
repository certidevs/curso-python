import argparse
import csv
import sys
from datetime import datetime
from pathlib import Path

VENTAS = Path("datos/ventas.csv")


def mes(texto):
    try:
        return datetime.strptime(texto, "%Y-%m").strftime("%Y-%m")
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{texto}' no es un mes: usa AAAA-MM")


def leer_ventas(mes_pedido):
    with VENTAS.open(encoding="utf-8", newline="") as fichero:
        filas = list(csv.DictReader(fichero))
    if mes_pedido is None:
        return filas
    return [fila for fila in filas if fila["fecha"].startswith(mes_pedido)]


def resumen(args):
    filas = leer_ventas(args.mes)
    pedidos = {fila["pedido_id"] for fila in filas}
    total = sum(float(fila["importe"]) for fila in filas)
    print(f"Pedidos: {len(pedidos)}")
    print(f"Líneas: {len(filas)}")
    print(f"Ventas: {total:.2f} €")


def exportar(args):
    filas = leer_ventas(args.mes)
    if not filas:
        sys.exit(f"No hay ventas en {args.mes}: no se crea {args.destino}")
    with args.destino.open("w", encoding="utf-8", newline="") as fichero:
        escritor = csv.DictWriter(fichero, fieldnames=filas[0].keys())
        escritor.writeheader()
        escritor.writerows(filas)
    print(f"{len(filas)} líneas guardadas en {args.destino}")


def main():
    parser = argparse.ArgumentParser(description="Ventas de la tienda Brújula.")
    subordenes = parser.add_subparsers(dest="orden", required=True)

    orden_resumen = subordenes.add_parser("resumen", help="pedidos, líneas y euros")
    orden_resumen.set_defaults(funcion=resumen)

    orden_exportar = subordenes.add_parser("exportar", help="copia las líneas a otro CSV")
    orden_exportar.add_argument("destino", type=Path, help="fichero que se va a crear")
    orden_exportar.set_defaults(funcion=exportar)

    for orden in (orden_resumen, orden_exportar):
        orden.add_argument("--mes", type=mes, metavar="AAAA-MM", help="solo ese mes")

    args = parser.parse_args()
    args.funcion(args)


if __name__ == "__main__":
    main()
