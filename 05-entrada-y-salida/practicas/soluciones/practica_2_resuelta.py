"""Solución de la práctica 2: inspección segura de ZIP, gzip y captura de salida."""

import contextlib
import gzip
import io
import shutil
import tempfile
import zipfile
from pathlib import Path, PurePosixPath


def revisar_y_extraer(ruta_zip: Path, destino: Path, max_bytes: int) -> list[str]:
    """Valida rutas y tamaño total de un ZIP y lo extrae en una carpeta nueva."""
    with zipfile.ZipFile(ruta_zip) as archivo:
        miembros = archivo.infolist()
        total = sum(m.file_size for m in miembros)
        if total > max_bytes:
            raise ValueError(f"El contenido supera el límite ({total} > {max_bytes} bytes)")
        for miembro in miembros:
            ruta = PurePosixPath(miembro.filename)
            if ruta.is_absolute() or ".." in ruta.parts:
                raise ValueError(f"Ruta sospechosa en el ZIP: {miembro.filename}")
        destino.mkdir()
        archivo.extractall(destino)
        return sorted(m.filename for m in miembros)


def comprimir_a_gzip(origen: Path, destino: Path) -> int:
    """Comprime origen en destino con gzip y devuelve el tamaño resultante."""
    with origen.open("rb") as entrada, gzip.open(destino, "wb") as salida:
        shutil.copyfileobj(entrada, salida)
    return destino.stat().st_size


def informe_en_texto(ruta_gz: Path) -> None:
    """Imprime el nombre del fichero gzip y cuántas líneas contiene."""
    with gzip.open(ruta_gz, "rt", encoding="utf-8") as fichero:
        lineas = sum(1 for _ in fichero)
    print(f"{ruta_gz.name}: {lineas} líneas")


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
