import tempfile
from pathlib import Path

# Crear un directorio temporal
with tempfile.TemporaryDirectory() as temp_dir:
    print(f"Directorio temporal creado en: {temp_dir}")

    # Crear un archivo dentro del directorio temporal
    archivo_path = Path(temp_dir) / "ejemplo.txt"
    with open(archivo_path, "w", encoding="utf-8") as f:
        f.write("Contenido de prueba")

    # Listar el contenido del directorio
    print(f"Contenido del directorio: {[p.name for p in Path(temp_dir).iterdir()]}")

    # Leer el archivo creado
    with open(archivo_path, "r", encoding="utf-8") as f:
        print(f"Contenido del archivo: {f.read()}")

# Al salir del bloque 'with', el directorio y todo su contenido se eliminan
print("¿El directorio sigue existiendo?", Path(temp_dir).exists())
