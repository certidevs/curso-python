"""Solución de la práctica 2: auditar la exportación de pedidos."""

import csv
import random
import re
import statistics
from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

DATOS = Path("datos")


def parsear_importe(texto: str) -> Decimal:
    """Convierte un texto de importe europeo en Decimal redondeado a céntimos."""
    limpio = re.sub(r"[^0-9,]", "", texto).replace(",", ".")
    return Decimal(limpio).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def parsear_fecha(texto: str) -> date:
    """Convierte una fecha en formato %d/%m/%Y o %Y-%m-%d a date."""
    limpio = texto.strip()
    try:
        return datetime.strptime(limpio, "%d/%m/%Y").date()
    except ValueError:
        return datetime.strptime(limpio, "%Y-%m-%d").date()


def auditar_exportacion(ruta_csv: Path) -> dict:
    """Devuelve las métricas básicas de la exportación de pedidos."""
    with open(ruta_csv, encoding="utf-8-sig", newline="") as fichero:
        filas = list(csv.DictReader(fichero, delimiter=";"))

    importes = [parsear_importe(f["Importe (EUR)"]) for f in filas]
    fechas = [parsear_fecha(f["Fecha "]) for f in filas]
    pedidos = {f["Nº Pedido"] for f in filas}

    importes_float = [float(x) for x in importes]
    q1, _q2, q3 = statistics.quantiles(importes_float, n=4)
    limite = q3 + 1.5 * (q3 - q1)
    atipicos = sum(1 for x in importes_float if x > limite)

    return {
        "filas": len(filas),
        "pedidos_unicos": len(pedidos),
        "total": sum(importes, Decimal("0.00")),
        "mediana": statistics.median(importes_float),
        "fecha_min": min(fechas),
        "fecha_max": max(fechas),
        "atipicos": atipicos,
    }


def muestra_pedidos(pedidos: list[str], k: int, semilla: int) -> list[str]:
    """Devuelve una muestra repetible de k pedidos sin modificar la entrada."""
    random.seed(semilla)
    return random.sample(pedidos, k=k)


def comprobar() -> None:
    assert parsear_importe("18,90 €") == Decimal("18.90")
    assert parsear_importe("1.234,50 €") == Decimal("1234.50")
    assert parsear_importe("11,655") == Decimal("11.66"), "Usa ROUND_HALF_UP desde Decimal"

    assert parsear_fecha("08/09/2025") == date(2025, 9, 8)
    assert parsear_fecha(" 2025-12-18 ") == date(2025, 12, 18)

    informe = auditar_exportacion(DATOS / "exportacion_pedidos.csv")
    assert informe["filas"] == 1545, f"Se esperaban 1545 filas, hay {informe['filas']}"
    assert isinstance(informe["total"], Decimal), "total debe ser Decimal"
    assert informe["pedidos_unicos"] <= informe["filas"]
    assert isinstance(informe["fecha_min"], date) and isinstance(informe["fecha_max"], date)
    assert informe["fecha_min"] < informe["fecha_max"]
    assert isinstance(informe["mediana"], float) and informe["mediana"] > 0
    assert isinstance(informe["atipicos"], int) and informe["atipicos"] >= 0

    base = ["50001", "50002", "50003", "50004", "50005", "50006"]
    copia = list(base)
    m1 = muestra_pedidos(base, 3, semilla=99)
    m2 = muestra_pedidos(base, 3, semilla=99)
    assert m1 == m2, "La misma semilla debe producir la misma muestra"
    assert len(set(m1)) == 3, "La muestra no debe repetir elementos"
    assert base == copia, "No modifiques la lista original"

    print("Práctica 2 superada:")
    for clave, valor in informe.items():
        print(f"  {clave}: {valor}")
    print(f"  muestra(99): {m1}")


if __name__ == "__main__":
    comprobar()
