import tempfile
from pathlib import Path

# Crear un archivo temporal con nombre
with tempfile.NamedTemporaryFile(delete=True) as named_temp:
    print(f"Nombre del archivo temporal: {named_temp.name}")

    # Escribir datos
    named_temp.write(b"Estos datos se pueden acceder por nombre de archivo")
    named_temp.flush()  # Asegurar que los datos se escriban en disco

    # Demostrar que podemos acceder al archivo por su nombre
    with open(named_temp.name, "rb") as f:
        print(f"Leyendo desde otra referencia: {f.read()}")

# El archivo se elimina automáticamente al salir del bloque 'with'
print(f"¿Sigue existiendo? {Path(named_temp.name).exists()}")
