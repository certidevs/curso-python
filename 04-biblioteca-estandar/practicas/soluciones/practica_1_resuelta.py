"""Solución de la práctica 1: inventario de productos y resumen de opiniones."""

import csv
import json
from collections import Counter
from pathlib import Path

DATOS = Path("datos")


def contar_por_categoria(ruta_csv: Path) -> dict[str, int]:
    """Devuelve cuántos productos hay en cada categoría, ordenados por nombre."""
    with open(ruta_csv, encoding="utf-8", newline="") as fichero:
        cuenta = Counter(fila["categoria"] for fila in csv.DictReader(fichero))
    return dict(sorted(cuenta.items()))


def resumen_opiniones(ruta_csv: Path) -> dict:
    """Devuelve total, recuento por puntuación (claves int) y media redondeada."""
    with open(ruta_csv, encoding="utf-8", newline="") as fichero:
        puntuaciones = [int(fila["puntuacion"]) for fila in csv.DictReader(fichero)]
    cuenta = Counter(puntuaciones)
    media = round(sum(puntuaciones) / len(puntuaciones), 2)
    return {
        "total": len(puntuaciones),
        "por_puntuacion": dict(sorted(cuenta.items())),
        "media": media,
    }


def a_json_legible(datos: dict) -> str:
    """Serializa el diccionario a JSON con indent=2, sort_keys y sin ASCII forzado."""
    return json.dumps(datos, indent=2, sort_keys=True, ensure_ascii=False)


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
