import zipfile

with zipfile.ZipFile("raro.zip", "w", compression=zipfile.ZIP_DEFLATED) as archivo:
    archivo.writestr("../fuera.txt", "hola")
    archivo.writestr("notas.txt", "x" * 10_000_000)
