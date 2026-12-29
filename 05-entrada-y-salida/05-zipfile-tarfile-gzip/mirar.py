import zipfile

with zipfile.ZipFile("datos/brujula.zip") as archivo:
    for miembro in archivo.infolist():
        print(f"{miembro.file_size:>7} {miembro.compress_size:>6}  {miembro.filename}")
