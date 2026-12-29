"""Solución de la práctica 1: escritura atómica y lectura opcional."""

import tempfile
from contextlib import suppress
from pathlib import Path


def leer_opcional(ruta: Path, por_defecto: str = "") -> str:
    """Lee un fichero UTF-8 o devuelve por_defecto si no existe."""
    contenido = por_defecto
    with suppress(FileNotFoundError):
        with open(ruta, "r", encoding="utf-8") as fichero:
            contenido = fichero.read().strip()
    return contenido


def escribir_atomico(ruta: Path, lineas: list[str]) -> None:
    """Escribe líneas en un temporal junto a ruta y reemplaza al terminar."""
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=ruta.parent, delete_on_close=False) as temporal:
        for linea in lineas:
            if not isinstance(linea, str):
                raise TypeError(f"Se esperaba str y llegó {type(linea).__name__}")
            temporal.write(f"{linea}\n")
        temporal.close()
        Path(temporal.name).replace(ruta)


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
