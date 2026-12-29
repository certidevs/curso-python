import io
import tarfile

with tarfile.open("raro.tar.gz", "w:gz") as archivo:
    miembro = tarfile.TarInfo("../fuera.txt")
    miembro.size = 4
    archivo.addfile(miembro, io.BytesIO(b"hola"))

try:
    with tarfile.open("raro.tar.gz") as archivo:
        archivo.extractall("entrada_tar", filter="data")
except tarfile.OutsideDestinationError as error:
    print("Rechazado:", error.tarinfo.name)
