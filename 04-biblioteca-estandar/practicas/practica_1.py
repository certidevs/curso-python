"""Práctica 1 (inicial): inventario de productos y resumen de opiniones.

Enunciado:
Usa pathlib, csv, collections.Counter y json para resumir los datos de Brújula
desde la carpeta `datos/`:

1. `contar_por_categoria(ruta_csv: Path) -> dict[str, int]`
   Lee `datos/productos.csv` y devuelve un diccionario ordenado por clave con
   cuántos productos hay en cada `categoria`.

2. `resumen_opiniones(ruta_csv: Path) -> dict`
   Lee `datos/opiniones.csv` y devuelve un diccionario con:
   - `"total"`: número entero de opiniones.
   - `"por_puntuacion"`: diccionario con claves enteras (de 1 a 5) y cuántas
     opiniones hay de cada una, usando `Counter`.
   - `"media"`: puntuación media redondeada a dos decimales (`float`).

3. `a_json_legible(datos: dict) -> str`
   Convierte el diccionario a texto JSON con sangría de 2 espacios, claves
   ordenadas y `ensure_ascii=False`.

Ejecuta este fichero desde la raíz del repositorio:

    uv run python 04-biblioteca-estandar/practicas/practica_1.py
"""

import csv
import json
from collections import Counter
from pathlib import Path

DATOS = Path("datos")


def contar_por_categoria(ruta_csv: Path) -> dict[str, int]:
    """Devuelve cuántos productos hay en cada categoría, ordenados por nombre."""
    raise NotImplementedError("Implementa contar_por_categoria")


def resumen_opiniones(ruta_csv: Path) -> dict:
    """Devuelve total, recuento por puntuación (claves int) y media redondeada."""
    raise NotImplementedError("Implementa resumen_opiniones")


def a_json_legible(datos: dict) -> str:
    """Serializa el diccionario a JSON con indent=2, sort_keys y sin ASCII forzado."""
    raise NotImplementedError("Implementa a_json_legible")


def comprobar() -> None:
    categorias = contar_por_categoria(DATOS / "productos.csv")
    assert isinstance(categorias, dict), "Debe devolver un diccionario"
    assert sum(categorias.values()) == 36, f"Se esperaban 36 productos, hay {sum(categorias.values())}"
    assert list(categorias.keys()) == sorted(categorias.keys()), "Las claves deben ir ordenadas"

    resumen = resumen_opiniones(DATOS / "opiniones.csv")
    assert isinstance(resumen["total"], int) and resumen["total"] > 0, "total debe ser entero positivo"
    assert all(isinstance(k, int) for k in resumen["por_puntuacion"]), "Las claves deben ser enteros"
    assert sum(resumen["por_puntuacion"].values()) == resumen["total"], "La suma no coincide con total"
    assert isinstance(resumen["media"], float) and 1.0 <= resumen["media"] <= 5.0, "Media fuera de rango"

    texto = a_json_legible({"categoria": "Montaña", "cantidad": categorias[next(iter(categorias))]})
    assert "\n" in texto, "Falta indent=2"
    assert "Montaña" in texto, "Falta ensure_ascii=False"
    assert json.loads(texto)["categoria"] == "Montaña", "El JSON generado no es válido"

    print("Práctica 1 superada:")
    print(a_json_legible({"categorias": categorias, "opiniones": resumen}))


if __name__ == "__main__":
    comprobar()
