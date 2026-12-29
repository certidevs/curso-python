"""Práctica 2 (integradora): inspección segura de ZIP, gzip y captura de salida.

Enunciado:
Implementa tres funciones combinando zipfile, PurePosixPath, gzip y
contextlib.redirect_stdout:

1. `revisar_y_extraer(ruta_zip: Path, destino: Path, max_bytes: int) -> list[str]`
   Abre `ruta_zip` sin extraer todavía y comprueba:
   - Ningún miembro tiene ruta absoluta ni `..` en sus `parts` (usa `PurePosixPath`).
   - La suma de `file_size` no supera `max_bytes`.
   Si alguna comprobación falla, lanza `ValueError` sin crear `destino`.
   Si todo es correcto, crea `destino` con `mkdir()` (sin `exist_ok=True`),
   extrae el ZIP en `destino` y devuelve la lista ordenada de nombres (`filename`).

2. `comprimir_a_gzip(origen: Path, destino: Path) -> int`
   Copia `origen` en `destino` usando `gzip.open(..., "wb")` y
   `shutil.copyfileobj`. Devuelve el tamaño en bytes del fichero comprimido.

3. `informe_en_texto(ruta_gz: Path) -> str`
   Abre `ruta_gz` en modo texto UTF-8, cuenta sus líneas e imprime en stdout
   exactamente `f"{ruta_gz.name}: {num_lineas} líneas"`. Las comprobaciones
   capturan esa salida con `contextlib.redirect_stdout`.

Ejecuta este fichero desde la raíz del repositorio:

    uv run python 05-entrada-y-salida/practicas/practica_2.py
"""

import contextlib
import gzip
import io
import shutil
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


def revisar_y_extraer(ruta_zip: Path, destino: Path, max_bytes: int) -> list[str]:
    """Valida rutas y tamaño total de un ZIP y lo extrae en una carpeta nueva."""
    raise NotImplementedError("Implementa revisar_y_extraer")


def comprimir_a_gzip(origen: Path, destino: Path) -> int:
    """Comprime origen en destino con gzip y devuelve el tamaño resultante."""
    raise NotImplementedError("Implementa comprimir_a_gzip")


def informe_en_texto(ruta_gz: Path) -> None:
    """Imprime el nombre del fichero gzip y cuántas líneas contiene."""
    raise NotImplementedError("Implementa informe_en_texto")


def comprobar() -> None:
    with tempfile.TemporaryDirectory() as carpeta:
        base = Path(carpeta)

        # ZIP seguro
        bueno = base / "bueno.zip"
        with zipfile.ZipFile(bueno, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("datos/a.csv", "col\n1\n2\n")
            zf.writestr("datos/b.csv", "col\n3\n")

        destino = base / "salida"
        nombres = revisar_y_extraer(bueno, destino, max_bytes=1024)
        assert nombres == ["datos/a.csv", "datos/b.csv"], f"Lista inesperada: {nombres}"
        assert (destino / "datos/a.csv").is_file()

        # ZIP con salto de carpeta
        malo_ruta = base / "ruta.zip"
        with zipfile.ZipFile(malo_ruta, "w") as zf:
            zf.writestr("../fuera.txt", "hola")
        destino_malo = base / "salida_ruta"
        try:
            revisar_y_extraer(malo_ruta, destino_malo, max_bytes=1024)
        except ValueError:
            assert not destino_malo.exists(), "No debe crear destino si el ZIP es sospechoso"
        else:
            raise AssertionError("Debía rechazar un ZIP con '..'")

        # ZIP demasiado grande al extraer
        malo_tam = base / "grande.zip"
        with zipfile.ZipFile(malo_tam, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            zf.writestr("enorme.txt", "x" * 5000)
        destino_grande = base / "salida_grande"
        try:
            revisar_y_extraer(malo_tam, destino_grande, max_bytes=1000)
        except ValueError:
            assert not destino_grande.exists(), "No debe crear destino si supera max_bytes"
        else:
            raise AssertionError("Debía rechazar un ZIP que supera max_bytes")

        # Compresión gzip y captura de salida estándar
        origen = Path("datos/ventas.csv")
        gz = base / "ventas.csv.gz"
        tam_gz = comprimir_a_gzip(origen, gz)
        assert tam_gz == gz.stat().st_size and tam_gz < origen.stat().st_size / 5

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            informe_en_texto(gz)
        salida = buf.getvalue().strip()
        assert salida == "ventas.csv.gz: 12639 líneas", f"Salida inesperada: {salida!r}"

    print("Práctica 2 superada.")


if __name__ == "__main__":
    comprobar()
