"""Práctica 2 (integradora): auditar la exportación de pedidos.

Enunciado:
La exportación `datos/exportacion_pedidos.csv` tiene marca BOM, separador `;`,
un espacio al final del nombre de columna `Fecha `, fechas en dos formatos e
importes en texto con coma decimal y símbolo `€` opcional.

Implementa estas cuatro funciones usando csv, re, Decimal, datetime,
statistics y random:

1. `parsear_importe(texto: str) -> Decimal`
   Limpia el texto con `re.sub` para conservar solo dígitos y coma decimal,
   cambia la coma por punto, crea un `Decimal` desde texto y lo redondea a
   céntimos con `ROUND_HALF_UP`.

2. `parsear_fecha(texto: str) -> date`
   Admite `%d/%m/%Y` y `%Y-%m-%d` (quita espacios extremos antes de leer).

3. `auditar_exportacion(ruta_csv: Path) -> dict`
   Lee el CSV con `utf-8-sig` y `delimiter=";"`, y devuelve un diccionario con:
   - `"filas"`: número de filas.
   - `"pedidos_unicos"`: número de valores distintos en `"Nº Pedido"`.
   - `"total"`: suma exacta (`Decimal`) de los importes de cada fila.
   - `"mediana"`: mediana (`float`) de los importes por fila.
   - `"fecha_min"` y `"fecha_max"`: fechas mínima y máxima (`date`).
   - `"atipicos"`: número de filas cuyo importe supera `Q3 + 1.5 * (Q3 - Q1)`
     calculado con `statistics.quantiles(..., n=4)`.

4. `muestra_pedidos(pedidos: list[str], k: int, semilla: int) -> list[str]`
   Fija la semilla justo antes de llamar a `random.sample` y devuelve `k`
   identificadores sin repetir. No debe mutar la lista original.

Ejecuta este fichero desde la raíz del repositorio:

    uv run python 04-biblioteca-estandar/practicas/practica_2.py
"""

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
    raise NotImplementedError("Implementa parsear_importe")


def parsear_fecha(texto: str) -> date:
    """Convierte una fecha en formato %d/%m/%Y o %Y-%m-%d a date."""
    raise NotImplementedError("Implementa parsear_fecha")


def auditar_exportacion(ruta_csv: Path) -> dict:
    """Devuelve las métricas básicas de la exportación de pedidos."""
    raise NotImplementedError("Implementa auditar_exportacion")


def muestra_pedidos(pedidos: list[str], k: int, semilla: int) -> list[str]:
    """Devuelve una muestra repetible de k pedidos sin modificar la entrada."""
    raise NotImplementedError("Implementa muestra_pedidos")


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
