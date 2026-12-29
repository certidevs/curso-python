"""Práctica 1 (inicial): escritura atómica y lectura opcional.

Enunciado:
Usa `with`, `contextlib.suppress`, `tempfile.NamedTemporaryFile` y `Path.replace`
para evitar informes a medias:

1. `leer_opcional(ruta: Path, por_defecto: str = "") -> str`
   Devuelve el contenido UTF-8 de `ruta` sin espacios de cierre (`strip()`).
   Si el fichero no existe, devuelve `por_defecto` usando `suppress(FileNotFoundError)`.

2. `escribir_atomico(ruta: Path, lineas: list[str]) -> None`
   Escribe cada elemento de `lineas` en un fichero temporal creado en
   `ruta.parent` con `delete_on_close=False`, añadiendo un salto de línea al
   final. Comprueba que cada elemento es `str` (si no, lanza `TypeError` antes
   de reemplazar). Solo cuando todo se ha escrito, cierra el temporal y lo
   renombra sobre `ruta` con `Path(temporal.name).replace(ruta)`.

Ejecuta este fichero desde la raíz del repositorio:

    uv run python 05-entrada-y-salida/practicas/practica_1.py
"""

import tempfile
from contextlib import suppress
from pathlib import Path


def leer_opcional(ruta: Path, por_defecto: str = "") -> str:
    """Lee un fichero UTF-8 o devuelve por_defecto si no existe."""
    raise NotImplementedError("Implementa leer_opcional")


def escribir_atomico(ruta: Path, lineas: list[str]) -> None:
    """Escribe líneas en un temporal junto a ruta y reemplaza al terminar."""
    raise NotImplementedError("Implementa escribir_atomico")


def comprobar() -> None:
    with tempfile.TemporaryDirectory() as carpeta:
        base = Path(carpeta)
        destino = base / "resumen.txt"

        assert leer_opcional(destino, "sin datos") == "sin datos"

        escribir_atomico(destino, ["Web: 100.00", "App: 50.00"])
        assert leer_opcional(destino) == "Web: 100.00\nApp: 50.00"

        try:
            escribir_atomico(destino, ["Web: 200.00", 123])  # type: ignore[list-item]
        except TypeError:
            pass
        else:
            raise AssertionError("Debía lanzar TypeError con un elemento que no es str")

        assert destino.read_text(encoding="utf-8") == "Web: 100.00\nApp: 50.00\n", (
            "El fichero original no debe cambiar ni quedar vacío si falla la escritura"
        )
        sueltos = [p.name for p in base.iterdir() if p.name != "resumen.txt"]
        assert not sueltos, f"Han quedado ficheros temporales sin borrar: {sueltos}"

    print("Práctica 1 superada.")


if __name__ == "__main__":
    comprobar()
