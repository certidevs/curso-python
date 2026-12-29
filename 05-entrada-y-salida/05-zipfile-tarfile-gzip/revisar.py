import zipfile
from pathlib import Path, PurePosixPath


def revisar(nombre_zip):
    with zipfile.ZipFile(nombre_zip) as archivo:
        miembros = archivo.infolist()

    total = sum(m.file_size for m in miembros)
    raros = []
    for miembro in miembros:
        ruta = PurePosixPath(miembro.filename)
        if ruta.is_absolute() or ".." in ruta.parts:
            raros.append(miembro.filename)

    print(f"{nombre_zip}: ocupa {Path(nombre_zip).stat().st_size} bytes")
    print(f"  al extraer {total} bytes, sospechosos {raros}")


revisar("datos/brujula.zip")
revisar("raro.zip")
